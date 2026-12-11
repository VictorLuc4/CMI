"""Étape 9 — instrumentation de d1-omni-600M pour les interventions, recopiée de l'étape 4.

Recopié de `step_4/instrument.py` sans changement de calcul, comme le veulent les règles du projet :
une step n'importe rien d'une autre. La boucle du tronc est recopiée, avec un appel `at(nom, valeur)`
à chaque point nommé : c'est par là qu'une intervention lit ou remplace une valeur.

Pourquoi recopier la boucle ? Dans `Trunk.forward` (fichier `encoder.py` du modèle), le flux
résiduel est une variable locale `h`, mise à jour par `h = h + x`. Un hook PyTorch s'attache à un
module, pas à une variable : il peut lire `h` à l'entrée d'un module, mais pas remplacer exactement
la valeur qui circule d'une couche à l'autre. En recopiant la boucle, on place à chaque point
nommé un appel `at(nom, valeur)` qui peut lire la valeur ou la remplacer.

Les points qui sont à l'intérieur d'un module (sortie des têtes d'attention du tronc, points de la
tête de décision) restent accessibles par des hooks, qui appellent le même `at`.

Hypothèse de travail, comme aux étapes 1 à 8 : une seule séquence de texte par passe forward,
sans image ni audio.
"""

# importlib : importer par son nom un module Python chargé dynamiquement (le code fourni avec le modèle).
import importlib

# platform et sys : décrire l'environnement d'exécution (système, version de Python).
import platform
import sys

# torch : calcul tensoriel, autograd et hooks.
import torch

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
    """Renvoie le module Python `name` (ex. "prompt", "encoder") fourni avec le modèle."""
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


# --------------------------------------------------------------------------- points nommés


def cut_points(model) -> list[str]:
    """Coupes complètes du calcul, dans l'ordre : chacune est un état par lequel passe tout le calcul.

    Remplacer une coupe complète en entier par sa valeur dans l'autre entrée doit donc redonner
    exactement la métrique de l'autre entrée (contrôle de verify.py), sauf pour les points en
    lecture seule (voir `read_only_points`).
    - `trunk.{i}.resid_pre` : flux résiduel à l'entrée de la couche i (pour i = 0, c'est l'embedding) ;
    - `trunk.{i}.resid_mid` : flux résiduel après le mixer de la couche i, avant son MLP ;
    - `trunk.final_pre`, `trunk.final` : sortie de la dernière couche, avant et après la normalisation ;
    - `head.{j}.resid_pre`, `.resid_mid`, `.resid_post` : flux de la couche j de la tête de décision ;
    - `head.markers` : états extraits aux marqueurs, seule entrée du scorer, (1, k, 1024).
    Toutes sont rangées par position, de forme (1, L, 1024), sauf `head.markers`, rangée par marqueur.
    """
    names = []
    for i in range(len(model.encoder.layers)):
        names += [f"trunk.{i}.resid_pre", f"trunk.{i}.resid_mid"]
    names += ["trunk.final_pre", "trunk.final"]
    for j in range(len(model.head.head.layers)):
        names += [f"head.{j}.resid_pre", f"head.{j}.resid_mid", f"head.{j}.resid_post"]
    return names + ["head.markers"]


def read_only_points(model) -> list[str]:
    """Points que l'on peut lire, mais pas remplacer : `head.{j}.resid_mid`.

    Ce point est lu à l'entrée de `norm2`, par un pre-hook. Dans la couche de PyTorch
    (`TransformerEncoderLayer`, normalisation en premier), le flux après l'attention sert deux fois :
        x = x + ff(norm2(x)).
    Le pre-hook ne remplace que l'entrée de `norm2`, pas le `x` de l'addition résiduelle. Le lire
    est exact ; le remplacer ne remplacerait pas le flux (constaté par verify.py). Aucune
    intervention de l'étape n'en a besoin : `interventions.run` refuse de le remplacer.
    """
    return [f"head.{j}.resid_mid" for j in range(len(model.head.head.layers))]


def traced_cuts(model) -> list[str]:
    """Les 17 coupes du traçage du flux résiduel : entrée de chaque couche du tronc, puis sa sortie.

    `trunk.0.resid_pre` est l'embedding des tokens ; `trunk.final_pre` est la sortie de la dernière
    couche, avant la normalisation finale.
    """
    return [f"trunk.{i}.resid_pre" for i in range(len(model.encoder.layers))] + ["trunk.final_pre"]


def components(model) -> list[dict]:
    """Les composants qui écrivent dans le flux résiduel, chacun avec le point où il écrit.

    - tronc : le mixer de chaque couche (`trunk.{i}.attn` ou `trunk.{i}.conv`), qui écrit
      `trunk.{i}.mixer_out`, et son MLP (`trunk.{i}.mlp`), qui écrit `trunk.{i}.mlp_out` ;
    - tête de décision : l'attention (`head.{j}.attn`, point `head.{j}.attn_out`) et le MLP
      (`head.{j}.mlp`, point `head.{j}.mlp_out`) de chaque couche.
    Soit 2 × 16 + 2 × 2 = 36 composants. Tous ces points ont la forme (1, L, 1024).
    """
    out = []
    for i, layer in enumerate(model.encoder.layers):
        # Le type du mixer se lit sur la couche chargée, pas dans une liste écrite à la main.
        kind = "attn" if layer.is_attention_layer else "conv"
        out.append({"name": f"trunk.{i}.{kind}", "point": f"trunk.{i}.mixer_out"})
        out.append({"name": f"trunk.{i}.mlp", "point": f"trunk.{i}.mlp_out"})
    for j in range(len(model.head.head.layers)):
        out.append({"name": f"head.{j}.attn", "point": f"head.{j}.attn_out"})
        out.append({"name": f"head.{j}.mlp", "point": f"head.{j}.mlp_out"})
    return out


def heads(model) -> list[dict]:
    """Les têtes des attentions du tronc, chacune avec son point et son bloc de colonnes.

    Le point `trunk.{i}.attn.z`, de forme (1, L, 16 × 64), est l'entrée de la projection de sortie :
    les sorties des 16 têtes mises bout à bout. La tête h occupe les colonnes [64 h, 64 (h + 1)).
    La projection de sortie étant linéaire et sans biais, remplacer ce bloc revient à remplacer
    exactement ce que la tête écrit dans le flux résiduel.
    """
    out = []
    for i, layer in enumerate(model.encoder.layers):
        if not layer.is_attention_layer:
            continue
        # Nombre de têtes et dimension par tête, lus sur le module.
        n, size = layer.self_attn.heads, layer.self_attn.head_dim
        for h in range(n):
            out.append({"name": f"trunk.{i}.attn.h{h}", "point": f"trunk.{i}.attn.z",
                        "columns": (h * size, (h + 1) * size)})
    return out


# --------------------------------------------------------------------------- passe forward


def keep(name: str, value: torch.Tensor) -> torch.Tensor:
    """Fonction `at` neutre : laisse passer chaque valeur sans la regarder."""
    return value


def trunk(model, h: torch.Tensor, pad: torch.Tensor, prefix: torch.Tensor, at) -> torch.Tensor:
    """Copie fidèle de `Trunk.forward` (encoder.py du modèle), avec un appel `at` à chaque point nommé.

    `h` : embeddings (1, L, 1024) ; `pad` : (1, L), True sur les positions réelles ; `prefix` : (1,),
    longueur du préfixe média (0 pour du texte). Chaque `at(nom, valeur)` renvoie la valeur à
    utiliser pour la suite du calcul : la même (lecture) ou une autre (intervention).
    Chaque opération est faite dans le même ordre que l'original, pour garder les mêmes arrondis.
    """
    encoder = model.encoder
    # Constante de masquage du code du modèle (-1e9), lue dans son module plutôt que recopiée.
    NEG = model_code(model, "encoder").NEG
    # Dimensions et indices de position : (1, L).
    batch, length, _ = h.shape
    t = torch.arange(length, device=h.device)[None]
    # Préfixe média : ses positions ne lisent pas le texte. Sans média (prefix = 0), tout est faux.
    media_query = t < prefix[:, None]
    text_key = t >= prefix[:, None]
    # Valeur de masquage représentable dans la précision du calcul.
    neg = max(NEG, torch.finfo(h.dtype).min)
    # Masque additif de l'attention (1, 1, L, L) : 0 là où une position peut lire, `neg` ailleurs.
    # Aucun masque causal : chaque position lit toutes les autres (tronc bidirectionnel).
    mask = torch.zeros(batch, 1, length, length, device=h.device, dtype=h.dtype)
    mask = mask + ((~pad).float() * neg).to(h.dtype)[:, None, None, :]
    mask = mask.masked_fill((media_query[:, :, None] & text_key[:, None, :])[:, None], neg)
    # Masque de la convolution : la dernière position du préfixe ne lit pas à sa droite.
    keep_right = (t != prefix[:, None] - 1).to(h.dtype)
    padf = pad.to(h.dtype)
    # Rotations RoPE (cosinus, sinus), une par position.
    cos, sin = encoder.rope(length, h)
    for i, layer in enumerate(encoder.layers):
        # Flux résiduel à l'entrée de la couche i : (1, L, 1024).
        h = at(f"trunk.{i}.resid_pre", h)
        # Normalisation, puis le mixer : attention (couches 2, 5, 8, ...) ou convolution courte.
        x = layer.operator_norm(h)
        if layer.is_attention_layer:
            x = layer.self_attn(x, cos, sin, mask)
        else:
            x = layer.conv(x, padf, keep_right)
        # Ce que le mixer écrit dans le flux : (1, L, 1024).
        x = at(f"trunk.{i}.mixer_out", x)
        # Connexion résiduelle : le flux accumule ce qu'écrit le mixer.
        h = at(f"trunk.{i}.resid_mid", h + x)
        # Ce que le MLP écrit dans le flux, calculé sur le flux normalisé : (1, L, 1024).
        x = at(f"trunk.{i}.mlp_out", layer.feed_forward(layer.ffn_norm(h)))
        # Connexion résiduelle du MLP.
        h = h + x
    # Sortie de la dernière couche, avant puis après la normalisation finale.
    h = at("trunk.final_pre", h)
    return at("trunk.final", encoder.embedding_norm(h))


def attach(model, at) -> list:
    """Hooks qui appellent `at` aux points situés à l'intérieur d'un module. Renvoie les poignées.

    Un hook qui renvoie une valeur remplace l'entrée (pre-hook) ou la sortie (hook) du module.
    """
    handles = []
    # Tronc : entrée de la projection de sortie de chaque attention, (1, L, 16 × 64).
    for i, layer in enumerate(model.encoder.layers):
        if layer.is_attention_layer:
            def z_hook(module, args, name=f"trunk.{i}.attn.z"):
                return (at(name, args[0]),)
            handles.append(layer.self_attn.out_proj.register_forward_pre_hook(z_hook))
    # Tête de décision : flux en entrée, après l'attention et en sortie de chaque couche, et ce
    # qu'écrivent l'attention et le MLP.
    for j, layer in enumerate(model.head.head.layers):
        p = f"head.{j}"
        # Entrée de la couche : premier argument positionnel (le masque est passé par mot-clé).
        def pre_hook(module, args, name=f"{p}.resid_pre"):
            return (at(name, args[0]),)
        # Sortie de `MultiheadAttention` : un tuple (sortie, poids) ; seule la sortie est concernée.
        def attn_hook(module, args, output, name=f"{p}.attn_out"):
            return (at(name, output[0]), output[1])
        # Entrée de `norm2` : le flux après l'attention (lecture seule, voir `read_only_points`).
        def mid_hook(module, args, name=f"{p}.resid_mid"):
            return (at(name, args[0]),)
        # Sortie de `linear2` : ce que le MLP écrit dans le flux (le dropout vaut l'identité en évaluation).
        def mlp_hook(module, args, output, name=f"{p}.mlp_out"):
            return at(name, output)
        # Sortie de la couche.
        def post_hook(module, args, output, name=f"{p}.resid_post"):
            return at(name, output)
        handles.append(layer.register_forward_pre_hook(pre_hook))
        handles.append(layer.self_attn.register_forward_hook(attn_hook))
        handles.append(layer.norm2.register_forward_pre_hook(mid_hook))
        handles.append(layer.linear2.register_forward_hook(mlp_hook))
        handles.append(layer.register_forward_hook(post_hook))
    # États aux marqueurs, entrée du scorer : (1, k, 1024).
    def markers_hook(module, args):
        return (at("head.markers", args[0]),)
    handles.append(model.head.scorer.register_forward_pre_hook(markers_hook))
    return handles


def forward(model, ids: list[int], markers: list[int], q, at=None) -> dict:
    """Une passe forward complète, de l'embedding aux logits, par la boucle recopiée.

    Sans `at`, aucun hook n'est attaché : c'est le calcul du modèle, qui doit redonner l'API au bit
    près. Avec `at`, chaque point nommé passe par `at(nom, valeur)`. Le mode gradient est celui de
    l'appelant (`torch.no_grad()` pour les interventions, gradient activé pour la conductance).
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
    # Hooks des points internes aux modules, seulement si une fonction `at` est donnée.
    handles = attach(model, at) if at is not None else []
    try:
        # Tronc recopié, avec une longueur de préfixe média nulle. Sortie (1, L, 1024).
        h = trunk(model, h, pad, torch.tensor([0], device=device), at or keep)
        # De la sortie du tronc à la décision.
        return decide(model, h, markers, q)
    finally:
        # Le modèle redevient strictement tel qu'il a été chargé, même si la passe échoue.
        for handle in handles:
            handle.remove()


def decide(model, h: torch.Tensor, markers: list[int], q) -> dict:
    """De la sortie normalisée du tronc (1, L, 1024) aux logits, probabilités et métrique.

    Repris de l'étape 2 : c'est l'assemblage de `D1OmniModel._forward` après le tronc.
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


def api_probabilities(model, state, question: dict) -> list:
    """Probabilités renvoyées par l'API publique du modèle, sans aucun hook."""
    # L'API publique : sérialise, passe forward sans gradient, renvoie [P(yes), P(no)] pour un noul.
    return model.probabilities(state, [question])[0]
