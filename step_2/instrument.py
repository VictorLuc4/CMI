"""Étape 2 — instrumentation de d1-omni-600M, recopiée de l'étape 1 et réduite au nécessaire.

Le code vient de `step_1/instrument.py`, validé à l'étape 1 (non-intrusion, cohérence, gradients).
Il est dupliqué ici, comme le veulent les règles du projet. Trois changements seulement :
- la fin de `forward` (de la sortie du tronc aux logits) devient une fonction à part, `decide`, pour
  pouvoir l'appliquer à l'état du flux résiduel de n'importe quelle couche (lecture de la métrique
  à travers les couches, `attribution.py`) ;
- chaque point d'observation indique selon quel axe ses valeurs sont rangées (positions de la
  séquence, marqueurs, ou aucun) et s'il forme une coupe complète du calcul ;
- des recalculs de l'étape 1, on ne garde que la sortie par tête de l'attention de la tête de décision.
La capture sur disque de l'étape 1 n'est pas reprise : l'étape 2 recalcule tout à la demande.

Hypothèse de travail, comme à l'étape 1 : une seule séquence de texte par passe forward, sans image
ni audio.
"""

# importlib : importer par son nom un module Python chargé dynamiquement (le code fourni avec le modèle).
import importlib

# math : racine carrée pour le facteur d'échelle de l'attention.
import math

# platform et sys : décrire l'environnement d'exécution (système, version de Python).
import platform
import sys

# torch : calcul tensoriel, autograd et hooks.
import torch

# F : opérations fonctionnelles de PyTorch (couche linéaire appliquée à des poids donnés).
import torch.nn.functional as F

# transformers : chargement du modèle depuis le Hub Hugging Face.
import transformers
from transformers import AutoModel

# Identifiant du modèle sur le Hub Hugging Face.
MODEL_ID = "LiquidAI/d1-omni-600M"

# Révision exacte (commit) du dépôt du modèle : mêmes poids et même code à chaque exécution.
REVISION = "02b55d7076f15129e59ab3f94783f32c4b088674"

# Précision du calcul : float32, la précision d'entraînement du modèle.
DTYPE = torch.float32

# Device de référence : MPS (GPU Apple Silicon) s'il est disponible, sinon CPU. L'étape 1 a montré
# que la lecture n'est identique au bit près que sur MPS (step_1/README.md).
REFERENCE_DEVICE = "mps" if torch.backends.mps.is_available() else "cpu"


# --------------------------------------------------------------------------- chargement


def load_model(device: str):
    """Charge le modèle à la révision épinglée, sur `device`, en mode évaluation."""
    # trust_remote_code=True : l'architecture d1 est fournie par le dépôt du modèle, pas par transformers.
    model = AutoModel.from_pretrained(MODEL_ID, revision=REVISION, trust_remote_code=True, dtype=DTYPE)
    # Copie des poids sur le device, puis mode évaluation (pas de dropout, sortie déterministe).
    return model.to(device).eval()


def model_code(model, name: str):
    """Renvoie le module Python `name` (ex. "prompt") fourni avec le modèle."""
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

    Mêmes arguments que `D1OmniModel.probabilities_batch` pour une entrée texte, sans image ni audio.
    """
    # Le module `prompt.py` du modèle : format des questions et sérialisation.
    prompt = model_code(model, "prompt")
    # Validation et normalisation de la question (type, instructions, critères).
    q = prompt.as_question(question)
    # Comme dans `probabilities_batch` : un contexte absent devient une chaîne vide.
    state = "" if state is None else state
    # Texte seul : toute la longueur de contexte disponible ; pas de libellés imposés ; pas d'audio.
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

    Copie fidèle de l'assemblage de `D1OmniModel._forward` pour une seule séquence texte, reprise
    de l'étape 1. Le tronc (`model.encoder`) et la tête (`model.head`) sont appelés tels quels.
    """
    # Device sur lequel se trouvent les poids.
    device = model.device
    # Longueur de la séquence.
    length = len(ids)
    # Embedding des tokens : (L,) ids -> (L, 1024) vecteurs.
    text = model.encoder.embed_tokens(torch.tensor(ids, device=device))
    # Mise en lot d'une seule séquence : (L, 1024) -> (1, L, 1024), comme dans `_forward`.
    h = torch.nn.utils.rnn.pad_sequence([text], batch_first=True)
    # Masque des positions réelles (True partout : une seule séquence, donc aucun padding).
    total = torch.tensor([length], device=device)
    pad = torch.arange(h.shape[1], device=device)[None] < total[:, None]
    # Tronc : 16 couches, puis la normalisation finale `embedding_norm`, avec une longueur de
    # préfixe média nulle. Sortie (1, L, 1024).
    h = model.encoder(h, pad, torch.tensor([0], device=device))
    # De la sortie du tronc à la décision.
    return decide(model, h, markers, q)


def decide(model, h: torch.Tensor, markers: list[int], q) -> dict:
    """De la sortie normalisée du tronc (1, L, 1024) aux logits, probabilités et métrique.

    C'est la fin de `forward`, isolée pour pouvoir l'appliquer à l'état du flux résiduel d'une
    couche intermédiaire, après la normalisation finale (lecture de la métrique à travers les couches).
    """
    # Code du modèle pour la sérialisation (types de question, clés de température).
    prompt = model_code(model, "prompt")
    # Device sur lequel se trouvent les poids.
    device = model.device
    # Longueur de la séquence et nombre d'options.
    length, k = h.shape[1], len(markers)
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
    """Le scalaire qui détermine entièrement la décision oui/non : z_true - z_false."""
    # Le palier 1 ne couvre que les questions oui/non.
    if q.type != "noul":
        raise NotImplementedError("la métrique de décision n'est définie que pour les questions noul")
    # Ordre du modèle : z[0] = false, z[1] = true.
    return z[1] - z[0]


# --------------------------------------------------------------------------- points d'observation


def observation_points(model) -> list[dict]:
    """Tous les points lus dans le calcul, générés à partir de la structure du modèle chargé.

    Mêmes points qu'à l'étape 1 (voir step_1/outputs/catalogue.md). Chaque point est un dictionnaire :
    - "name" : nom stable du point (ex. "trunk.2.attn.q") ;
    - "module" : le module PyTorch auquel le hook est attaché ;
    - "when" : "input" (on lit l'entrée du module) ou "output" (on lit sa sortie) ;
    - "axis" : comment ses valeurs sont rangées :
        "position" : une ligne par position de la séquence, (L, ...) ou (1, L, ...) ;
        "marker" : une ligne par marqueur d'option, (1, k, ...) ;
        "none" : aucun axe de position, (1, 1024) ;
    - "cut" : True si le point est une coupe complète, c'est-à-dire un état par lequel passe tout
      le calcul qui mène à la décision (tout le reste du calcul ne dépend que de lui) ;
    - "batch" : True si la première dimension est la dimension de lot (taille 1). Seule la sortie
      de la table d'embedding, (L, 1024), n'en a pas.
    """
    # Liste construite au fil du parcours du modèle.
    points = []

    # Ajout d'un point ; par défaut, rangé par position, avec dimension de lot, pas une coupe complète.
    def add(name, module, when, axis="position", cut=False, batch=True):
        points.append({"name": name, "module": module, "when": when, "axis": axis, "cut": cut, "batch": batch})

    # ---- Tronc
    encoder = model.encoder
    # Sortie de la table d'embedding : (L, 1024), sans dimension de lot. Coupe complète : tout le
    # calcul en part.
    add("embed", encoder.embed_tokens, "output", cut=True, batch=False)
    for i, layer in enumerate(encoder.layers):
        # Préfixe des noms de cette couche.
        p = f"trunk.{i}"
        # Le mixer : attention ou convolution courte, selon le type de la couche.
        mixer = layer.self_attn if layer.is_attention_layer else layer.conv
        # Flux résiduel en entrée de la couche : la boucle du tronc ne transmet que lui d'une couche
        # à l'autre, c'est donc une coupe complète.
        add(f"{p}.resid_pre", layer.operator_norm, "input", cut=True)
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
        # Flux résiduel après le mixer, lu à l'entrée de `ffn_norm` : coupe complète.
        add(f"{p}.resid_mid", layer.ffn_norm, "input", cut=True)
        # Activations internes du MLP, juste avant sa projection de sortie : (1, L, 4608).
        add(f"{p}.mlp.hidden", layer.feed_forward.w2, "input")
        # Ce que le MLP écrit dans le flux résiduel : (1, L, 1024).
        add(f"{p}.mlp_out", layer.feed_forward, "output")
    # Flux résiduel en sortie de la dernière couche, puis après la normalisation finale.
    add("trunk.final_pre", encoder.embedding_norm, "input", cut=True)
    add("trunk.final", encoder.embedding_norm, "output", cut=True)

    # ---- Tête de décision
    head = model.head
    # Embedding du type de question, ajouté à toutes les positions : (1, 1024), sans axe de position.
    add("head.type_emb", head.type_emb, "output", axis="none")
    for j, layer in enumerate(head.head.layers):
        # Préfixe des noms de cette couche.
        p = f"head.{j}"
        # Flux en entrée de la couche : coupe complète.
        add(f"{p}.resid_pre", layer, "input", cut=True)
        # Entrée normalisée de l'attention (sortie de `norm1`).
        add(f"{p}.attn_in", layer.norm1, "output")
        # Ce que l'attention écrit dans le flux (premier élément de la sortie de `MultiheadAttention`).
        add(f"{p}.attn_out", layer.self_attn, "output")
        # Flux après l'attention, lu à l'entrée de `norm2` : coupe complète.
        add(f"{p}.resid_mid", layer.norm2, "input", cut=True)
        # Activations internes du MLP après ReLU : (1, L, 4096).
        add(f"{p}.mlp.hidden", layer.linear2, "input")
        # Ce que le MLP écrit dans le flux.
        add(f"{p}.mlp_out", layer.linear2, "output")
        # Flux en sortie de la couche : coupe complète.
        add(f"{p}.resid_post", layer, "output", cut=True)
    # États extraits aux positions des marqueurs, entrée du scorer : (1, k, 1024). Coupe complète :
    # le scorer ne lit que ces états.
    add("head.markers", head.scorer, "input", axis="marker", cut=True)
    # Couche cachée du scorer, après GELU : (1, k, 1024). Coupe complète.
    add("head.scorer.hidden", head.scorer[3], "input", axis="marker", cut=True)
    # Sortie du scorer, un logit par option : (1, k, 1). Coupe complète.
    add("head.logits", head.scorer, "output", axis="marker", cut=True)
    return points


# --------------------------------------------------------------------------- lecture (hooks)


def _reader(name: str, store: dict):
    """Fabrique un hook qui range la valeur lue dans `store[name]`, sans la modifier."""

    def read(value):
        # MultiheadAttention renvoie un tuple (sortie, poids) : seule la sortie nous intéresse.
        value = value[0] if isinstance(value, tuple) else value
        # Un point doit être lu une seule fois par passe forward ; sinon le nom serait ambigu.
        if name in store:
            raise RuntimeError(f"le point {name} a été lu deux fois dans la même passe forward")
        # On garde le tenseur lui-même : en mode gradient, il reste relié au graphe d'autograd.
        store[name] = value

    # Hook "input" : appelé avant le module ; renvoie None, donc les arguments ne sont pas modifiés.
    def pre_hook(module, args):
        read(args[0])

    # Hook "output" : appelé après le module ; renvoie None, donc la sortie n'est pas modifiée.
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


@torch.no_grad()
def read_all(model, ids: list[int], markers: list[int], q) -> tuple[dict, dict]:
    """Passe forward sans gradient, avec lecture de tous les points. Renvoie (sorties, activations)."""
    # Valeurs lues par les hooks, indexées par nom de point.
    store = {}
    handles = attach_readers(model, store)
    try:
        # Même chemin de calcul que l'API publique (sans gradient).
        out = forward(model, ids, markers, q)
    finally:
        # Les hooks sont retirés même si la passe échoue.
        detach_all(handles)
    return out, store


def api_probabilities(model, state, question: dict) -> list:
    """Probabilités renvoyées par l'API publique du modèle, sans aucun hook."""
    # L'API publique : sérialise, passe forward sans gradient, renvoie [P(yes), P(no)] pour un noul.
    return model.probabilities(state, [question])[0]


# --------------------------------------------------------------------------- recalcul


@torch.no_grad()
def head_attention_z(model, j: int, attn_in: torch.Tensor) -> torch.Tensor:
    """Sortie par tête de l'attention de la couche j de la tête de décision, avant projection de sortie.

    `MultiheadAttention` ne l'expose pas. Recalcul repris de l'étape 1, où il reproduit la sortie
    réelle à 5,4e-7 près en relatif. Entrée : `head.{j}.attn_in`, (1, L, 1024). Sortie : (1, L, 1024),
    soit 16 têtes de 64 dimensions mises bout à bout.
    """
    mha = model.head.head.layers[j].self_attn
    # Longueur, nombre de têtes et dimension par tête (16 × 64 = 1024).
    length, heads, head_dim = attn_in.shape[1], mha.num_heads, mha.head_dim
    # Projections requête, clé et valeur, avec les poids de `MultiheadAttention`.
    q, k, v = F.linear(attn_in, mha.in_proj_weight, mha.in_proj_bias).chunk(3, dim=-1)
    # Découpage en têtes : (1, L, 1024) -> (1, 16, L, 64).
    q, k, v = (t.view(1, length, heads, head_dim).transpose(1, 2) for t in (q, k, v))
    # Pattern : softmax des scores mis à l'échelle ; aucun padding, donc aucun masque.
    pattern = ((q @ k.transpose(-1, -2)) / math.sqrt(head_dim)).softmax(-1)
    # Sortie des têtes concaténées : (1, 16, L, 64) -> (1, L, 1024).
    return (pattern @ v).transpose(1, 2).reshape(1, length, heads * head_dim)
