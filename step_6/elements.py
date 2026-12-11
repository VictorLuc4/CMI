"""Étape 6 — les décisions à expliquer, leurs éléments, et les deux façons d'en retirer un.

Ce module est partagé par les scripts de l'étape 6 (verify.py, weights.py), pas entre steps.

Un **élément** est un groupe de jetons de l'entrée dont on mesure le poids sur la décision :
- un mot du contexte ou de la question ;
- une phrase du contexte ;
- la question entière ;
- le contexte entier.
Les éléments sont calculés à partir de la structure de la séquence (segments, préfixe d'espace
`Ġ`, ponctuation), jamais à partir du contenu d'un exemple.

Deux références pour « enlever » un élément :
- le **retrait** : ses jetons disparaissent de la séquence, qui raccourcit ; les marqueurs sont
  recalculés ;
- le **masquage** : ses jetons sont remplacés par le jeton de remplissage `<|pad|>` ; la séquence
  garde sa longueur et ses positions.
"""

# torch : seulement pour désactiver le gradient pendant les passes forward.
import torch

# Les cas (données) et l'instrumentation de l'étape.
import cases
import instrument as ins

# Seuil sous lequel un effet, en unités de score, n'est pas interprété (repris de l'étape 1).
EFFECT_FLOOR = 1e-4

# Signes qui terminent une phrase quand ils apparaissent dans un jeton fait de ponctuation.
SENTENCE_END = set(".!?")

# Préfixe par lequel le tokenizer marque une espace devant un jeton (ex. "Ġsky" pour " sky").
SPACE = "Ġ"


# --------------------------------------------------------------------------- décisions


def decisions() -> list[dict]:
    """Toutes les décisions à expliquer, chacune comme une question seule.

    - Chaque côté de chaque paire (SELECTION puis TEST) donne une décision, d'id "<paire>_a" ou
      "<paire>_b". On garde le nom de la paire et du côté, qui ne servent qu'à la prédiction P1.
    - Chaque cas de QUESTIONS donne une décision, avec son indice de phrase décisive (P2).
    """
    out = []
    for group, pairs in (("selection", cases.SELECTION), ("test", cases.TEST)):
        for pair in pairs:
            for side in ("a", "b"):
                out.append({
                    "id": f"{pair['id']}_{side}",
                    "source": f"paire_{group}",
                    "pair": pair["id"],
                    "side": side,
                    "state": pair[side]["state"],
                    "question": pair[side]["question"],
                    "decisive": None,
                })
    for case in cases.QUESTIONS:
        out.append({
            "id": case["id"],
            "source": "question",
            "pair": None,
            "side": None,
            "state": case["state"],
            "question": case["question"],
            "decisive": case["decisive"],
        })
    return out


# --------------------------------------------------------------------------- éléments


def is_punct(body: str) -> bool:
    """Vrai si le texte d'un jeton (sans son préfixe d'espace) n'est fait que de ponctuation.

    Un texte vide (jeton fait seulement d'une espace) n'est pas de la ponctuation.
    """
    return body != "" and not any(c.isalnum() for c in body)


def words(model, rows: list[dict]) -> list[dict]:
    """Découpe le contexte et la question en mots, à partir des jetons.

    Règles, appliquées dans chaque segment ("state" puis "question"), sur les jetons non spéciaux :
    - le premier jeton du segment commence un mot ;
    - un jeton qui suit un jeton fait seulement d'une espace (`Ġ`) reste dans le même mot ;
    - sinon, un jeton commence un mot s'il porte le préfixe d'espace, s'il n'est que ponctuation,
      ou si le jeton précédent n'était que ponctuation.
    Exemple : "The", "Ġsky", "Ġis", "Ġblue", "." donne 5 mots ; "Ġbank", "rupt" donne 1 mot.
    Chaque mot : segment, positions (dans la séquence d'origine), texte lisible.
    """
    out = []
    for segment in ("state", "question"):
        # Jetons du segment, sans les délimiteurs.
        seg = [r for r in rows if r["segment"] == segment and not r["is_special"]]
        previous = None
        for r in seg:
            # Texte du jeton sans son préfixe d'espace.
            body = r["token"].lstrip(SPACE)
            if previous is None:
                start = True
            elif previous["token"].lstrip(SPACE) == "":
                start = False
            else:
                start = (r["token"].startswith(SPACE) or is_punct(body)
                         or is_punct(previous["token"].lstrip(SPACE)))
            if start:
                out.append({"segment": segment, "positions": [r["position"]]})
            else:
                out[-1]["positions"].append(r["position"])
            previous = r
    # Texte lisible de chaque mot, reconstitué par le tokenizer (l'espace de tête est retirée).
    tokens = {r["position"]: r["token"] for r in rows}
    for w in out:
        w["text"] = model.tokenizer.convert_tokens_to_string([tokens[p] for p in w["positions"]]).strip()
    return out


def sentences(model, rows: list[dict], word_list: list[dict]) -> list[dict]:
    """Découpe le contexte en phrases : une phrase se termine sur un mot de ponctuation qui
    contient `.`, `!` ou `?`. Un contexte sans ces signes (ex. un objet JSON) forme une phrase.

    Chaque phrase : son indice (à partir de 0), ses positions, son texte lisible.
    """
    out, current = [], []
    for w in word_list:
        if w["segment"] != "state":
            continue
        current.extend(w["positions"])
        # Fin de phrase : un mot fait de ponctuation qui contient un signe de fin.
        if is_punct(w["text"]) and SENTENCE_END & set(w["text"]):
            out.append(current)
            current = []
    # Ce qui reste après la dernière fin de phrase forme une dernière phrase.
    if current:
        out.append(current)
    tokens = {r["position"]: r["token"] for r in rows}
    return [{"index": i, "positions": positions,
             "text": model.tokenizer.convert_tokens_to_string([tokens[p] for p in positions]).strip()}
            for i, positions in enumerate(out)]


def segment_positions(rows: list[dict], segment: str) -> list[int]:
    """Positions des jetons non spéciaux d'un segment ("state" ou "question")."""
    return [r["position"] for r in rows if r["segment"] == segment and not r["is_special"]]


# --------------------------------------------------------------------------- modifications


def removed(ids: list[int], positions) -> list[int]:
    """La séquence sans les jetons aux positions données (référence « retrait »)."""
    drop = set(positions)
    return [token_id for p, token_id in enumerate(ids) if p not in drop]


def masked(model, ids: list[int], positions) -> list[int]:
    """La séquence où les jetons aux positions données deviennent `<|pad|>` (référence « masquage »)."""
    replace = set(positions)
    pad_id = model.tokenizer.pad_token_id
    return [pad_id if p in replace else token_id for p, token_id in enumerate(ids)]


def score(model, ids: list[int], q) -> dict:
    """Score m = z_true - z_false et probabilités [P(oui), P(non)] d'une séquence de jetons.

    Les marqueurs sont retrouvés dans la séquence elle-même, pour suivre un éventuel retrait.
    """
    with torch.no_grad():
        out = ins.forward(model, ids, ins.markers_of(model, ids), q)
    return {"metric": float(out["metric"]), "probs": out["probs"]}


def status(w_removal: float, w_mask: float) -> str:
    """Statut d'un poids mesuré par les deux références.

    - "etabli" : les deux poids dépassent le seuil et ont le même signe ;
    - "nul" : aucun des deux ne dépasse le seuil ;
    - "incertain" : tous les autres cas (signes opposés, ou un seul poids au-dessus du seuil).
    """
    big_r, big_m = abs(w_removal) > EFFECT_FLOOR, abs(w_mask) > EFFECT_FLOOR
    if big_r and big_m and (w_removal > 0) == (w_mask > 0):
        return "etabli"
    if not big_r and not big_m:
        return "nul"
    return "incertain"
