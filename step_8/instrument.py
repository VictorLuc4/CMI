"""Étape 8 — instrumentation de d1-omni-600M pour modifier une entrée jeton par jeton.

Recopié de `step_7/instrument.py`, comme le veulent les règles du projet : une step n'importe
rien d'une autre. On garde la boucle du tronc recopiée, sans aucun point nommé :
l'étape 8 n'intervient pas à l'intérieur du modèle, elle modifie la séquence de jetons d'entrée
(retirer des jetons, les remplacer par le jeton de remplissage, ou par les jetons d'un autre mot)
et relit le score.

Pourquoi ne pas appeler l'API publique sur un texte modifié ? Parce que l'API tokenise elle-même
le texte : retirer un mot du texte peut changer la façon dont les mots voisins sont découpés. En
travaillant directement sur la liste des jetons, on retire exactement les jetons de l'élément,
et rien d'autre. La boucle recopiée redonne l'API au bit près sur la séquence non modifiée
(contrôle de verify.py).

Hypothèse de travail, comme aux étapes 1 à 4 : une seule séquence de texte par passe forward,
sans image ni audio.
"""

# importlib : importer par son nom un module Python chargé dynamiquement (le code fourni avec le modèle).
import importlib

# platform et sys : décrire l'environnement d'exécution (système, version de Python).
import platform
import sys

# torch : calcul tensoriel.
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


def question_of(text: str) -> dict:
    """La question oui/non au format de l'API : type "noul" et texte de la question."""
    return {"type": "noul", "instructions": text}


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


def marker_id(model) -> int:
    """Id du jeton marqueur <mask>, défini par le code du modèle."""
    return model.tokenizer.convert_tokens_to_ids(model_code(model, "prompt").MARKER)


def markers_of(model, ids: list[int]) -> list[int]:
    """Positions des marqueurs dans une séquence, recalculées après un retrait de jetons.

    Retirer des jetons du contexte décale vers la gauche tout ce qui suit, donc les marqueurs.
    On les retrouve par leur id, dans l'ordre de la séquence (option false, puis option true).
    """
    mark = marker_id(model)
    return [position for position, token_id in enumerate(ids) if token_id == mark]


def annotate(model, ids: list[int], markers: list[int]) -> list[dict]:
    """Rôle de chaque position, déduit de la structure de la séquence (jamais de son contenu).

    La séquence suit le format de `prompt.py` :
        <bos> <state> contexte <q> question (<opt> <mask> texte </opt>)+ <decide>
    On la parcourt une fois ; chaque délimiteur ouvre un nouveau segment.
    """
    # Délimiteurs et marqueur définis par le code du modèle.
    prompt = model_code(model, "prompt")
    # Conversion des délimiteurs (tokens spéciaux) en ids.
    delim = {name: model.tokenizer.convert_tokens_to_ids(token) for name, token in prompt.DELIM.items()}
    # Ensemble des ids spéciaux : délimiteurs, marqueur et début de séquence.
    special = set(delim.values()) | {marker_id(model), model.tokenizer.bos_token_id}
    # Contrôle : chaque position de marqueur annoncée porte bien le token <mask>.
    if any(ids[m] != marker_id(model) for m in markers):
        raise ValueError("une position de marqueur ne porte pas le token <mask>")
    # Texte de chaque token (ex. "Ġsky"), pour le découpage en mots et l'affichage.
    tokens = model.tokenizer.convert_ids_to_tokens(ids)
    # Segment courant, mis à jour à chaque délimiteur.
    segment = "bos"
    rows = []
    for position, (token_id, token) in enumerate(zip(ids, tokens)):
        # Un délimiteur ouvre un nouveau segment.
        if token_id == delim["state"]:
            segment = "state"
        elif token_id == delim["q"]:
            segment = "question"
        elif token_id == delim["opt"]:
            segment = "option"
        elif token_id == delim["decide"]:
            segment = "decide"
        # Ligne de la position : identité du token, segment, rôle spécial.
        rows.append({
            "position": position,
            "token_id": token_id,
            "token": token,
            "segment": segment,
            "is_special": token_id in special,
        })
    return rows


# --------------------------------------------------------------------------- passe forward


def trunk(model, h: torch.Tensor, pad: torch.Tensor, prefix: torch.Tensor) -> torch.Tensor:
    """Copie fidèle de `Trunk.forward` (encoder.py du modèle), sans point d'intervention.

    `h` : embeddings (1, L, 1024) ; `pad` : (1, L), True sur les positions réelles ; `prefix` : (1,),
    longueur du préfixe média (0 pour du texte). Chaque opération est faite dans le même ordre que
    l'original, pour garder les mêmes arrondis.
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
    for layer in encoder.layers:
        # Normalisation, puis le mixer : attention (couches 2, 5, 8, ...) ou convolution courte.
        x = layer.operator_norm(h)
        if layer.is_attention_layer:
            x = layer.self_attn(x, cos, sin, mask)
        else:
            x = layer.conv(x, padf, keep_right)
        # Connexion résiduelle : le flux accumule ce qu'écrit le mixer.
        h = h + x
        # Le MLP, calculé sur le flux normalisé, écrit à son tour dans le flux.
        h = h + layer.feed_forward(layer.ffn_norm(h))
    # Normalisation finale de la sortie du tronc.
    return encoder.embedding_norm(h)


def forward(model, ids: list[int], markers: list[int], q) -> dict:
    """Une passe forward complète, de l'embedding aux logits, par la boucle recopiée.

    Elle doit redonner l'API au bit près sur une séquence produite par `encode` (verify.py).
    L'appelant se place en `torch.no_grad()` : aucun gradient n'est utilisé dans l'étape.
    """
    # Device sur lequel se trouvent les poids.
    device = model.device
    # Longueur de la séquence.
    length = len(ids)
    # Embedding des tokens : (L,) ids -> (L, 1024) vecteurs.
    text = model.encoder.embed_tokens(torch.tensor(ids, device=device))
    # Mise en lot d'une seule séquence : (L, 1024) -> (1, L, 1024), comme dans `_forward`.
    h = torch.nn.utils.rnn.pad_sequence([text], batch_first=True)
    # Masque des positions réelles (True partout : une seule séquence, donc aucune position ignorée).
    total = torch.tensor([length], device=device)
    pad = torch.arange(h.shape[1], device=device)[None] < total[:, None]
    # Tronc recopié, avec une longueur de préfixe média nulle. Sortie (1, L, 1024).
    h = trunk(model, h, pad, torch.tensor([0], device=device))
    # De la sortie du tronc à la décision.
    return decide(model, h, markers, q)


def decide(model, h: torch.Tensor, markers: list[int], q) -> dict:
    """De la sortie normalisée du tronc (1, L, 1024) aux logits, probabilités et métrique.

    Repris de l'étape 4 : c'est l'assemblage de `D1OmniModel._forward` après le tronc.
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
