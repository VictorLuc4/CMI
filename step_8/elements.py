"""Étape 8 — les décisions à expliquer, leurs éléments, et les façons de modifier un élément.

Recopié de `step_7/elements.py`, avec deux changements :
- une décision est construite à partir d'un dossier de phrases étiquetées (jeu version 2) : son
  contexte est la suite de ses phrases, et elle garde l'étiquette et le rôle de chaque phrase ;
- un réservoir de **phrases** (`sentence_pool`) s'ajoute au réservoir de mots, pour remplacer une
  phrase entière dans la mesure de prédiction de l'explication par phrase.
Comme à l'étape 7, ce module n'importe pas `cases.py` : les groupes sont passés en argument, pour
que replay.py puisse tout recalculer à partir du seul manifeste.

Ce module est partagé par les scripts de l'étape 8, pas entre steps.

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

# L'instrumentation de l'étape.
import instrument as ins

# Seuil sous lequel un effet, en unités de score, n'est pas interprété (repris de l'étape 1).
EFFECT_FLOOR = 1e-4

# Signes qui terminent une phrase quand ils apparaissent dans un jeton fait de ponctuation.
SENTENCE_END = set(".!?")

# Préfixe par lequel le tokenizer marque une espace devant un jeton (ex. "Ġsky" pour " sky").
SPACE = "Ġ"


# --------------------------------------------------------------------------- décisions


def decisions(groups: list[dict]) -> list[dict]:
    """Toutes les décisions à expliquer, chacune comme une question seule.

    Chaque paraphrase de chaque groupe donne une décision, d'id "<groupe>_<n>" (n = 1, 2, 3).
    Le contexte est la suite des phrases du dossier, séparées par une espace. On garde le groupe,
    le domaine, la réponse attendue, et pour chaque phrase son fait et son rôle : ils ne servent
    qu'au rapport (stabilité, prédictions), jamais au calcul d'un poids.
    """
    out = []
    for group in groups:
        for n, variant in enumerate(group["variants"], start=1):
            out.append({
                "id": f"{group['id']}_{n}",
                "group": group["id"],
                "domain": group["domain"],
                "expected": group["expected"],
                "state": " ".join(text for _, text in variant["sentences"]),
                "question": variant["question"],
                "sentence_texts": [text for _, text in variant["sentences"]],
                "facts": [fact for fact, _ in variant["sentences"]],
                "roles": [group["facts"][fact] for fact, _ in variant["sentences"]],
            })
    return out


def sentence_pool(decision_list: list[dict]) -> list[list[str]]:
    """Réservoir de phrases de remplacement : chaque phrase du jeu, avec son groupe, sans doublon.

    Pour remplacer une phrase d'une décision, on ne tire que des phrases d'**autres** groupes :
    elles parlent d'autre chose, et tiennent lieu d'une phrase « sans rapport ».
    Format : liste de [groupe, phrase], triée.
    """
    return [list(x) for x in sorted({(d["group"], text) for d in decision_list for text in d["sentence_texts"]})]


def pool(model, decision_list: list[dict]) -> list[str]:
    """Réservoir de mots de remplacement : les mots faits de lettres ou de chiffres (au moins un
    caractère alphanumérique) qui apparaissent dans les entrées, sans doublon, triés.

    Il est tiré des données du jeu, pas d'une liste écrite à la main.
    """
    found = set()
    for d in decision_list:
        ids, markers, _ = ins.encode(model, d["state"], ins.question_of(d["question"]))
        for w in words(model, ins.annotate(model, ids, markers)):
            if any(c.isalnum() for c in w["text"]):
                found.add(w["text"])
    return sorted(found)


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


def substituted(model, ids: list[int], positions: list[int], word: str) -> list[int]:
    """La séquence où les jetons d'un mot ou d'une phrase (positions contiguës) sont remplacés par
    ceux d'un autre texte (`word` peut être une phrase entière).

    Le mot de remplacement est tokenisé seul, précédé d'une espace si le premier jeton du mot
    d'origine en portait une (préfixe `Ġ`) : « Ġgreen » devient « Ġred », « The » devient « red ».
    Le mot de remplacement garde sa casse d'origine.
    Le nombre de jetons peut changer ; les marqueurs sont recalculés par `score`.
    """
    first = model.tokenizer.convert_ids_to_tokens([ids[positions[0]]])[0]
    text = (" " + word) if first.startswith(SPACE) else word
    new = model.tokenizer.encode(text, add_special_tokens=False)
    return ids[:positions[0]] + new + ids[positions[-1] + 1:]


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
