"""Étape 1 — instrumentation de d1-omni-600M : observer le calcul sans le modifier.

Ce fichier regroupe tout ce dont les scripts de l'étape ont besoin :
- charger le modèle et accéder au code qu'il fournit (`prompt.py`, `encoder.py`) ;
- `forward` : un point d'entrée différentiable, copie fidèle de l'assemblage de `D1OmniModel._forward` ;
- `observation_points` : la liste de tous les points lus dans le calcul, générée à partir du modèle ;
- `run` : une passe forward avec, au choix, lecture de tous les points et calcul des gradients ;
- `recompute` : les grandeurs que le modèle ne matérialise jamais (patterns d'attention) ;
- `annotate` : le rôle de chaque position de la séquence (contexte, question, option, marqueur) ;
- `save_capture` et `load_capture` : écrire une capture sur disque et la relire sans le modèle.

Hypothèse de travail de toute l'étape : une seule séquence de texte par passe forward, sans image
ni audio. Le masque d'attention du tronc est alors entièrement nul (aucun padding, aucun préfixe média).
"""

# importlib : importer par son nom un module Python chargé dynamiquement (le code fourni avec le modèle).
import importlib

# json : écrire et relire les métadonnées d'une capture dans un format lisible.
import json

# math : racine carrée pour le facteur d'échelle de l'attention.
import math

# platform et sys : décrire l'environnement d'exécution (système, version de Python).
import platform
import sys

# Path : manipuler les chemins de fichiers.
from pathlib import Path

# torch : calcul tensoriel, autograd et hooks.
import torch

# F : opérations fonctionnelles de PyTorch (couche linéaire appliquée à des poids donnés).
import torch.nn.functional as F

# transformers : chargement du modèle depuis le Hub Hugging Face.
import transformers
from transformers import AutoModel

# safetensors : format de fichier pour tenseurs, simple, sûr et relisable sans le modèle.
from safetensors.torch import load_file, save_file

# Identifiant du modèle sur le Hub Hugging Face.
MODEL_ID = "LiquidAI/d1-omni-600M"

# Révision exacte (commit) du dépôt du modèle : mêmes poids et même code à chaque exécution.
REVISION = "02b55d7076f15129e59ab3f94783f32c4b088674"

# Précision du calcul : float32, la précision d'entraînement du modèle.
DTYPE = torch.float32

# Device de référence de l'étape : MPS (GPU Apple Silicon) s'il est disponible, sinon CPU.
# Sur CPU, la tête de décision change de chemin de calcul dès qu'un hook y est attaché
# (voir README.md), d'où le choix de MPS comme référence.
REFERENCE_DEVICE = "mps" if torch.backends.mps.is_available() else "cpu"


# --------------------------------------------------------------------------- chargement


def load_model(device: str):
    """Charge le modèle à la révision épinglée, sur `device`, en mode évaluation."""
    # trust_remote_code=True : l'architecture d1 est fournie par le dépôt du modèle, pas par transformers.
    model = AutoModel.from_pretrained(MODEL_ID, revision=REVISION, trust_remote_code=True, dtype=DTYPE)
    # Copie des poids sur le device, puis mode évaluation (pas de dropout, sortie déterministe).
    return model.to(device).eval()


def model_code(model, name: str):
    """Renvoie le module Python `name` (ex. "prompt", "encoder") fourni avec le modèle.

    transformers charge le code distant comme un paquet Python ; `modeling_d1` y côtoie
    `prompt`, `encoder`, etc. On réutilise ce code tel quel plutôt que de le recopier.
    """
    # Nom du paquet qui contient modeling_d1, par exemple "transformers_modules.LiquidAI...".
    package = type(model).__module__.rsplit(".", 1)[0]
    # Import du module frère demandé.
    return importlib.import_module(f"{package}.{name}")


def environment(device: str) -> dict:
    """Décrit l'environnement d'exécution, pour qu'un résultat puisse être resitué et rejoué."""
    return {
        # Système d'exploitation et processeur.
        "platform": platform.platform(),
        "machine": platform.machine(),
        # Versions de Python et des bibliothèques qui font le calcul.
        "python": sys.version.split()[0],
        "torch": torch.__version__,
        "transformers": transformers.__version__,
        # Modèle, révision, device et précision.
        "model": MODEL_ID,
        "revision": REVISION,
        "device": device,
        "dtype": str(DTYPE),
    }


# --------------------------------------------------------------------------- sérialisation


def encode(model, state, question: dict):
    """Transforme (contexte, question) en ids de tokens, avec la position de chaque marqueur.

    On appelle la fonction `encode` du modèle avec exactement les arguments qu'utilise
    `D1OmniModel.probabilities_batch` pour une entrée texte, sans image ni audio.
    """
    # Le module `prompt.py` du modèle : format des questions et sérialisation.
    prompt = model_code(model, "prompt")
    # Validation et normalisation de la question (type, instructions, critères).
    q = prompt.as_question(question)
    # Comme dans `probabilities_batch` : un contexte absent devient une chaîne vide.
    state = "" if state is None else state
    # Texte seul : toute la longueur de contexte est disponible ; pas de libellés oui/non
    # imposés (None) ; pas de format audio (False).
    ids, markers = prompt.encode(model.tokenizer, state, q, model.config.max_length, None, False)
    # ids : liste de L entiers ; markers : position de chaque marqueur <mask>, une par option.
    return ids, markers, q


def option_labels(q) -> list[str]:
    """Nom de chaque option, dans l'ordre où le modèle les lit (et où il produit ses logits)."""
    # Une question oui/non est lue dans l'ordre [false, true] (voir `render_options` dans prompt.py).
    if q.type == "noul":
        return ["false", "true"]
    # Une question à choix : les noms des options, dans l'ordre du dictionnaire de critères.
    if q.type == "choice":
        return list(q.criteria)
    # Une note : les niveaux 0, 1, 2, ..., du plus bas au plus haut.
    return [str(i) for i in range(len(q.criteria))]


def annotate(model, ids: list[int], markers: list[int], q) -> list[dict]:
    """Rôle de chaque position, déduit de la structure de la séquence (jamais de son contenu).

    La séquence suit le format de `prompt.py` :
        <bos> <state> contexte <q> question (<opt> <mask> texte </opt>)+ <decide>
    On la parcourt une fois ; chaque délimiteur ouvre un nouveau segment.
    """
    # Délimiteurs et marqueur définis par le code du modèle.
    prompt = model_code(model, "prompt")
    # Conversion des délimiteurs (tokens spéciaux) en ids.
    delim = {name: model.tokenizer.convert_tokens_to_ids(token) for name, token in prompt.DELIM.items()}
    # Id du marqueur <mask>.
    marker_id = model.tokenizer.convert_tokens_to_ids(prompt.MARKER)
    # Ensemble des ids spéciaux : délimiteurs, marqueur et début de séquence.
    special = set(delim.values()) | {marker_id, model.tokenizer.bos_token_id}
    # Contrôle : chaque position de marqueur annoncée porte bien le token <mask>.
    if any(ids[m] != marker_id for m in markers):
        raise ValueError("une position de marqueur ne porte pas le token <mask>")
    # Texte de chaque token (ex. "Ġsky"), pour l'affichage.
    tokens = model.tokenizer.convert_ids_to_tokens(ids)
    # Noms des options, dans l'ordre de lecture du modèle.
    labels = option_labels(q)
    # État du parcours : segment courant, option courante, nombre d'options rencontrées.
    segment, option, seen = "bos", None, 0
    # Une ligne par position.
    rows = []
    for position, (token_id, token) in enumerate(zip(ids, tokens)):
        # Un délimiteur ouvre un nouveau segment.
        if token_id == delim["state"]:
            segment, option = "state", None
        elif token_id == delim["q"]:
            segment, option = "question", None
        elif token_id == delim["opt"]:
            segment, option, seen = "option", labels[seen], seen + 1
        elif token_id == delim["decide"]:
            segment, option = "decide", None
        # Ligne de la position : identité du token, segment, option éventuelle, rôle spécial.
        rows.append({
            "position": position,
            "token_id": token_id,
            "token": token,
            "segment": segment,
            "option": option,
            "is_special": token_id in special,
            "is_marker": position in markers,
        })
    return rows


# --------------------------------------------------------------------------- point d'entrée différentiable


def forward(model, ids: list[int], markers: list[int], q) -> dict:
    """Une passe forward qui garde le graphe d'autograd, jusqu'aux logits.

    Copie fidèle de l'assemblage de `D1OmniModel._forward` pour une seule séquence texte : mêmes
    opérations, dans le même ordre. Le tronc (`model.encoder`) et la tête (`model.head`) sont
    appelés tels quels. Seule différence : on ne convertit pas en liste Python (`.tolist()`),
    ce qui couperait le graphe et empêcherait tout gradient.
    """
    # Code du modèle pour la sérialisation (types de question, clés de température).
    prompt = model_code(model, "prompt")
    # Device sur lequel se trouvent les poids.
    device = model.device
    # Longueur de la séquence et nombre d'options.
    length, k = len(ids), len(markers)
    # Embedding des tokens : (L,) ids -> (L, 1024) vecteurs.
    text = model.encoder.embed_tokens(torch.tensor(ids, device=device))
    # Mise en lot d'une seule séquence : (L, 1024) -> (1, L, 1024), comme dans `_forward`.
    h = torch.nn.utils.rnn.pad_sequence([text], batch_first=True)
    # Masque des positions réelles (True partout : une seule séquence, donc aucun padding).
    total = torch.tensor([length], device=device)
    pad = torch.arange(h.shape[1], device=device)[None] < total[:, None]
    # Tronc : 16 couches, avec une longueur de préfixe média nulle. Sortie (1, L, 1024).
    h = model.encoder(h, pad, torch.tensor([0], device=device))
    # Extraction des positions texte (ici toutes), comme dans `_forward` : (1, L, 1024).
    text = torch.nn.utils.rnn.pad_sequence([h[0, 0:length]], batch_first=True)
    # Masque des positions texte réelles (True partout).
    text_pad = torch.arange(text.shape[1], device=device)[None] < torch.tensor([length], device=device)[:, None]
    # Positions des marqueurs, une par option : (1, k).
    marker_pos = torch.zeros(1, k, dtype=torch.long, device=device)
    marker_mask = torch.zeros(1, k, dtype=torch.bool, device=device)
    marker_pos[0, :k] = torch.tensor(markers, device=device)
    marker_mask[0, :k] = True
    # Type de question (choice=0, score=1, noul=2), qui sélectionne un embedding dans la tête.
    qtype = torch.tensor([prompt.QTYPES[q.type]], device=device)
    # Tête de décision : un logit par marqueur. (1, k) -> (k,).
    logits = model.head(text, text_pad, marker_pos, marker_mask, qtype)[0]
    # On ne garde que les logits des options réelles.
    z = logits[: q.options]
    # Température de calibration, choisie comme dans `_forward` (par type et nombre d'options).
    temperatures = model.config.temperatures
    temperature = temperatures.get(prompt.temperature_key(q), temperatures.get(q.type, 1.0))
    # Probabilités dans l'ordre du modèle (pour un noul : [false, true]).
    p = (z / temperature).softmax(-1)
    # Probabilités dans l'ordre de l'API publique : un noul est renvoyé comme [yes, no].
    probs = p.tolist()[::-1] if q.type == "noul" else p.tolist()
    # Métrique de décision : voir `decision_metric`.
    return {"logits": z, "probs": probs, "metric": decision_metric(z, q), "temperature": temperature}


def decision_metric(z: torch.Tensor, q) -> torch.Tensor:
    """Le scalaire qui détermine entièrement la décision oui/non : z_true - z_false.

    Avec deux options, P(yes) = sigmoïde((z_true - z_false) / T). Ce scalaire est la cible
    de tous les gradients de l'étape.
    """
    # L'étape 1 ne couvre que le palier 1 (questions oui/non).
    if q.type != "noul":
        raise NotImplementedError("la métrique de décision n'est définie que pour les questions noul")
    # Ordre du modèle : z[0] = false, z[1] = true.
    return z[1] - z[0]


# --------------------------------------------------------------------------- points d'observation


def observation_points(model) -> list[dict]:
    """Tous les points lus dans le calcul, générés à partir de la structure du modèle chargé.

    Chaque point est un dictionnaire :
    - "name" : nom stable du point (ex. "trunk.2.attn.q") ;
    - "module" : le module PyTorch auquel le hook est attaché ;
    - "when" : "input" (on lit l'entrée du module) ou "output" (on lit sa sortie) ;
    - "perturb" : (module, when) où appliquer une perturbation qui équivaut à perturber ce point.
      Sert uniquement à vérifier les gradients par différences finies (verify.py). Pour la plupart
      des points, c'est le point lui-même. Les états du flux résiduel ne sont la sortie d'aucun
      module : on les perturbe via le module dont la sortie y est ajoutée, et qui n'a pas d'autre
      consommateur.
    """
    # Liste construite au fil du parcours du modèle.
    points = []

    # Ajout d'un point ; par défaut, on le perturbe là où on le lit.
    def add(name, module, when, perturb=None):
        points.append({"name": name, "module": module, "when": when, "perturb": perturb or (module, when)})

    # ---- Tronc
    encoder = model.encoder
    # Sortie de la table d'embedding : (L, 1024), sans dimension de lot.
    add("embed", encoder.embed_tokens, "output")
    # Les couches, dans l'ordre du calcul.
    for i, layer in enumerate(encoder.layers):
        # Préfixe des noms de cette couche.
        p = f"trunk.{i}"
        # Le mixer : attention ou convolution courte, selon le type de la couche.
        mixer = layer.self_attn if layer.is_attention_layer else layer.conv
        # Le flux résiduel en entrée de la couche est produit par la couche précédente
        # (sortie de son MLP ajoutée au flux) ou, pour la couche 0, par l'embedding.
        upstream = (encoder.embed_tokens, "output") if i == 0 else (encoder.layers[i - 1].feed_forward, "output")
        # Flux résiduel en entrée de la couche, lu à l'entrée de la normalisation `operator_norm`.
        add(f"{p}.resid_pre", layer.operator_norm, "input", perturb=upstream)
        if layer.is_attention_layer:
            # Requêtes et clés après normalisation, avant RoPE : (1, L, têtes, 64).
            add(f"{p}.attn.q", mixer.q_layernorm, "output")
            add(f"{p}.attn.k", mixer.k_layernorm, "output")
            # Valeurs, sortie de la projection : (1, L, 8 × 64).
            add(f"{p}.attn.v", mixer.v_proj, "output")
            # Sortie des 16 têtes concaténées, juste avant la projection de sortie : (1, L, 16 × 64).
            add(f"{p}.attn.z", mixer.out_proj, "input")
        else:
            # Les trois signaux B, C et x de la convolution courte, concaténés : (1, L, 3 × 1024).
            add(f"{p}.conv.bcx", mixer.in_proj, "output")
            # C · conv(B · x), juste avant la projection de sortie : (1, L, 1024).
            add(f"{p}.conv.out_pre", mixer.out_proj, "input")
        # Ce que le mixer écrit dans le flux résiduel : (1, L, 1024).
        add(f"{p}.mixer_out", mixer, "output")
        # Flux résiduel après le mixer, lu à l'entrée de `ffn_norm`.
        add(f"{p}.resid_mid", layer.ffn_norm, "input", perturb=(mixer, "output"))
        # Activations internes du MLP, juste avant sa projection de sortie : (1, L, 4608).
        add(f"{p}.mlp.hidden", layer.feed_forward.w2, "input")
        # Ce que le MLP écrit dans le flux résiduel : (1, L, 1024).
        add(f"{p}.mlp_out", layer.feed_forward, "output")
    # Flux résiduel en sortie de la dernière couche, puis après la normalisation finale.
    add("trunk.final_pre", encoder.embedding_norm, "input", perturb=(encoder.layers[-1].feed_forward, "output"))
    add("trunk.final", encoder.embedding_norm, "output")

    # ---- Tête de décision
    head = model.head
    # Embedding du type de question, ajouté à toutes les positions : (1, 1024).
    add("head.type_emb", head.type_emb, "output")
    # Les couches transformer de la tête.
    for j, layer in enumerate(head.head.layers):
        # Préfixe des noms de cette couche.
        p = f"head.{j}"
        # Flux en entrée de la couche (lu à l'entrée de la couche elle-même, qui en est le seul consommateur).
        add(f"{p}.resid_pre", layer, "input")
        # Entrée normalisée de l'attention (sortie de `norm1`).
        add(f"{p}.attn_in", layer.norm1, "output")
        # Ce que l'attention écrit dans le flux (premier élément de la sortie de `MultiheadAttention`).
        add(f"{p}.attn_out", layer.self_attn, "output")
        # Flux après l'attention, lu à l'entrée de `norm2`.
        add(f"{p}.resid_mid", layer.norm2, "input", perturb=(layer.self_attn, "output"))
        # Activations internes du MLP après ReLU : (1, L, 4096).
        add(f"{p}.mlp.hidden", layer.linear2, "input")
        # Ce que le MLP écrit dans le flux.
        add(f"{p}.mlp_out", layer.linear2, "output")
        # Flux en sortie de la couche.
        add(f"{p}.resid_post", layer, "output")
    # États extraits aux positions des marqueurs, entrée du scorer : (1, k, 1024).
    add("head.markers", head.scorer, "input")
    # Couche cachée du scorer, après GELU : (1, k, 1024).
    add("head.scorer.hidden", head.scorer[3], "input")
    # Sortie du scorer, un logit par option : (1, k, 1).
    add("head.logits", head.scorer, "output")
    return points


# Grandeurs que le modèle ne matérialise jamais et que `recompute` reconstruit,
# avec, pour le catalogue, les points lus dont elles dépendent.
RECOMPUTED = {
    "trunk.{i}.attn.pattern": "trunk.{i}.attn.q, trunk.{i}.attn.k (+ RoPE du modèle)",
    "head.{j}.attn.pattern": "head.{j}.attn_in (+ poids in_proj de MultiheadAttention)",
    "head.{j}.attn.z": "head.{j}.attn.pattern, head.{j}.attn_in (+ poids in_proj)",
}


def module_names(model) -> dict:
    """Nom complet de chaque module dans le modèle (ex. "encoder.layers.2.self_attn")."""
    return {module: name for name, module in model.named_modules()}


# --------------------------------------------------------------------------- lecture (hooks)


def _reader(name: str, store: dict):
    """Fabrique un hook qui range la valeur lue dans `store[name]`, sans la modifier."""

    def read(value):
        # MultiheadAttention renvoie un tuple (sortie, poids) : seule la sortie nous intéresse.
        value = value[0] if isinstance(value, tuple) else value
        # Un point doit être lu une seule fois par passe forward ; sinon le nom serait ambigu.
        if name in store:
            raise RuntimeError(f"le point {name} a été lu deux fois dans la même passe forward")
        # On garde le tenseur lui-même (pas une copie) : en mode gradient, il reste relié au graphe
        # d'autograd, ce qui permet ensuite de calculer le gradient par rapport à lui.
        store[name] = value

    # Hook "input" : appelé avant le module, avec ses arguments positionnels ; renvoie None, donc
    # les arguments ne sont pas modifiés.
    def pre_hook(module, args):
        read(args[0])

    # Hook "output" : appelé après le module, avec sa sortie ; renvoie None, donc la sortie
    # n'est pas modifiée.
    def post_hook(module, args, output):
        read(output)

    return pre_hook, post_hook


def attach_readers(model, store: dict) -> list:
    """Attache un hook de lecture à chaque point d'observation. Renvoie les poignées à retirer."""
    handles = []
    for point in observation_points(model):
        # Les deux variantes de hook pour ce point.
        pre_hook, post_hook = _reader(point["name"], store)
        # On attache celle qui correspond au moment de lecture.
        if point["when"] == "input":
            handles.append(point["module"].register_forward_pre_hook(pre_hook))
        else:
            handles.append(point["module"].register_forward_hook(post_hook))
    return handles


def detach_all(handles: list) -> None:
    """Retire tous les hooks : le modèle redevient strictement tel qu'il a été chargé."""
    for handle in handles:
        handle.remove()


# --------------------------------------------------------------------------- exécution


def run(model, state, question: dict, capture: bool = False, grad: bool = False) -> dict:
    """Passe(s) forward par le point d'entrée différentiable.

    - capture=True : lit tous les points d'observation et ajoute les grandeurs recalculées ;
    - grad=True : calcule le gradient de la métrique de décision par rapport à chaque point lu.

    Les sorties et les activations rapportées viennent toujours d'une passe SANS gradient, qui est
    identique au bit près à l'API publique. Les gradients demandent une seconde passe, AVEC gradient.
    Sur MPS, PyTorch y prend un autre chemin de calcul, et son résultat diffère de quelques 1e-5
    sur la métrique. Cet écart est mesuré et rapporté (`grad_pass_metric`, `grad_pass_acts`),
    jamais mélangé aux activations de référence.
    """
    # Sérialisation de l'entrée, avec la structure de la séquence.
    ids, markers, q = encode(model, state, question)

    # ---- Passe de référence, sans gradient.
    # Valeurs lues par les hooks, indexées par nom de point.
    store = {}
    # Hooks de lecture, uniquement si on capture.
    handles = attach_readers(model, store) if capture else []
    try:
        # Aucun graphe d'autograd : c'est le même chemin de calcul que l'API publique.
        with torch.no_grad():
            out = forward(model, ids, markers, q)
    finally:
        # Les hooks sont retirés même si la passe échoue.
        detach_all(handles)
    # Résultat de base : entrée sérialisée, logits, probabilités, métrique, activations.
    result = {
        "ids": ids,
        "markers": markers,
        "question": q,
        "probs": out["probs"],
        "logits": out["logits"],
        "metric": out["metric"],
        "temperature": out["temperature"],
        "acts": dict(store),
        "grads": {},
    }
    # Grandeurs recalculées, uniquement si l'on a capturé les points dont elles dépendent.
    if capture:
        result["acts"].update(recompute(model, result["acts"]))

    # ---- Passe avec gradient, uniquement pour les gradients.
    if grad:
        # Tenseurs lus pendant cette passe, encore reliés au graphe d'autograd.
        live = {}
        handles = attach_readers(model, live)
        try:
            # Construction du graphe d'autograd pendant la passe forward.
            with torch.enable_grad():
                out_grad = forward(model, ids, markers, q)
        finally:
            # Retrait des hooks dans tous les cas.
            detach_all(handles)
        # Dérivée de la métrique par rapport à chaque tenseur lu, en une seule rétropropagation.
        names = list(live)
        grads = torch.autograd.grad(out_grad["metric"], [live[n] for n in names], allow_unused=True)
        # allow_unused=True : un point sans lien avec la métrique aurait un gradient None. On le
        # conserve tel quel pour que verify.py le signale, plutôt que de le masquer.
        result["grads"] = {n: (g.detach() if g is not None else None) for n, g in zip(names, grads)}
        # Sorties et activations de la passe avec gradient, pour mesurer son écart avec la passe de
        # référence. Elles ne sont pas sauvegardées par save_capture.
        result["grad_pass_metric"] = out_grad["metric"].detach()
        result["grad_pass_probs"] = out_grad["probs"]
        result["grad_pass_acts"] = {n: t.detach() for n, t in live.items()}
    return result


def api_probabilities(model, state, question: dict, capture: bool = False) -> tuple[list, dict]:
    """Probabilités renvoyées par l'API publique du modèle, avec ou sans hooks de lecture."""
    # Valeurs lues (vide si l'on ne capture pas).
    store = {}
    # Hooks de lecture, uniquement si on capture.
    handles = attach_readers(model, store) if capture else []
    try:
        # L'API publique : sérialise, passe forward, renvoie [P(yes), P(no)] pour un noul.
        probs = model.probabilities(state, [question])[0]
    finally:
        # Retrait des hooks dans tous les cas.
        detach_all(handles)
    # L'API s'exécute sans gradient : les tenseurs lus sont déjà détachés.
    return probs, store


# --------------------------------------------------------------------------- recalculs


def _rotate_half(x: torch.Tensor) -> torch.Tensor:
    """Rotation utilisée par RoPE, identique à `_rotate_half` de encoder.py : (x1, x2) -> (-x2, x1)."""
    x1, x2 = x.chunk(2, dim=-1)
    return torch.cat((-x2, x1), dim=-1)


@torch.no_grad()
def recompute(model, acts: dict) -> dict:
    """Reconstruit ce que le modèle ne matérialise jamais : les patterns d'attention.

    Le tronc et la tête calculent l'attention avec un noyau fusionné qui ne renvoie pas les poids
    d'attention. On les recalcule à partir des points lus ; verify.py vérifie que ces recalculs
    reproduisent bien les sorties réelles des couches d'attention.
    """
    # Résultats, indexés par nom de point.
    out = {}
    # ---- Attention du tronc
    for i, layer in enumerate(model.encoder.layers):
        # Seules les couches d'attention ont un pattern.
        if not layer.is_attention_layer:
            continue
        attn = layer.self_attn
        # Requêtes et clés lues : (1, L, têtes, 64) -> (1, têtes, L, 64).
        q = acts[f"trunk.{i}.attn.q"].transpose(1, 2)
        k = acts[f"trunk.{i}.attn.k"].transpose(1, 2)
        # Cosinus et sinus de RoPE, calculés par la méthode du modèle lui-même : (1, 1, L, 64).
        cos, sin = model.encoder.rope(q.shape[2], q)
        # Application de RoPE, comme dans `Attention.forward`.
        q = q * cos + _rotate_half(q) * sin
        k = k * cos + _rotate_half(k) * sin
        # GQA : chaque tête clé est partagée par plusieurs têtes requête ; on la répète.
        k = k.repeat_interleave(attn.heads // attn.kv_heads, dim=1)
        # Scores : produit scalaire requête-clé, mis à l'échelle par 1/sqrt(64) : (1, 16, L, L).
        scores = (q @ k.transpose(-1, -2)) * attn.head_dim**-0.5
        # Pattern : softmax sur les clés. Le masque est nul (une seule séquence texte).
        out[f"trunk.{i}.attn.pattern"] = scores.softmax(-1)
    # ---- Attention de la tête
    for j, layer in enumerate(model.head.head.layers):
        mha = layer.self_attn
        # Entrée normalisée de l'attention : (1, L, 1024).
        x = acts[f"head.{j}.attn_in"]
        # Longueur, nombre de têtes et dimension par tête (16 × 64 = 1024).
        length, heads, head_dim = x.shape[1], mha.num_heads, mha.head_dim
        # Projections requête, clé et valeur, avec les poids de `MultiheadAttention`.
        q, k, v = F.linear(x, mha.in_proj_weight, mha.in_proj_bias).chunk(3, dim=-1)
        # Découpage en têtes : (1, L, 1024) -> (1, 16, L, 64).
        q, k, v = (t.view(1, length, heads, head_dim).transpose(1, 2) for t in (q, k, v))
        # Pattern : softmax des scores mis à l'échelle ; aucun padding, donc aucun masque.
        pattern = ((q @ k.transpose(-1, -2)) / math.sqrt(head_dim)).softmax(-1)
        out[f"head.{j}.attn.pattern"] = pattern
        # Sortie des têtes concaténées, avant projection de sortie : (1, L, 1024).
        out[f"head.{j}.attn.z"] = (pattern @ v).transpose(1, 2).reshape(1, length, heads * head_dim)
    return out


# --------------------------------------------------------------------------- stockage


def save_capture(stem: Path, case: dict, result: dict, annotations: list[dict], env: dict) -> None:
    """Écrit une capture en deux fichiers :
    - `<stem>.safetensors` : tous les tenseurs, sous les clés "act/<point>" et "grad/<point>" ;
    - `<stem>.json` : le contexte (cas, environnement, tokens annotés, probabilités, métrique).
    """
    # Tenseurs ramenés sur CPU et rendus contigus en mémoire, comme l'exige safetensors.
    tensors = {f"act/{n}": t.cpu().contiguous() for n, t in result["acts"].items()}
    tensors.update({f"grad/{n}": g.cpu().contiguous() for n, g in result["grads"].items() if g is not None})
    # Écriture des tenseurs.
    save_file(tensors, f"{stem}.safetensors")
    # Métadonnées lisibles par un humain.
    meta = {
        "case": case,
        "environment": env,
        "ids": result["ids"],
        "markers": result["markers"],
        "annotations": annotations,
        "probs_yes_no": result["probs"],
        "logits_false_true": result["logits"].tolist(),
        "metric": result["metric"].item(),
        "temperature": result["temperature"],
    }
    # Écriture des métadonnées.
    Path(f"{stem}.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False))


def load_capture(stem: Path) -> dict:
    """Relit une capture sans le modèle : seulement safetensors et json."""
    # Tous les tenseurs du fichier.
    tensors = load_file(f"{stem}.safetensors")
    # Séparation activations / gradients d'après le préfixe des clés.
    acts = {k[len("act/"):]: t for k, t in tensors.items() if k.startswith("act/")}
    grads = {k[len("grad/"):]: t for k, t in tensors.items() if k.startswith("grad/")}
    # Métadonnées.
    meta = json.loads(Path(f"{stem}.json").read_text())
    return {"acts": acts, "grads": grads, "meta": meta}
