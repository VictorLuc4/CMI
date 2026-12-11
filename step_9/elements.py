"""Étape 9 — découpage d'une entrée en mots et en phrases, et masquage d'une phrase.

Recopié de `step_8/elements.py`, réduit à ce dont l'étape 9 a besoin : retrouver les positions de
chaque phrase du contexte, et construire la séquence où la phrase citée est masquée.
Les éléments sont calculés à partir de la structure de la séquence (segments, préfixe d'espace
`Ġ`, ponctuation), jamais à partir du contenu d'un exemple. Les règles sont celles de l'étape 6.
"""

# Signes qui terminent une phrase quand ils apparaissent dans un jeton fait de ponctuation.
SENTENCE_END = set(".!?")

# Préfixe par lequel le tokenizer marque une espace devant un jeton (ex. "Ġsky" pour " sky").
SPACE = "Ġ"


def is_punct(body: str) -> bool:
    """Vrai si le texte d'un jeton (sans son préfixe d'espace) n'est fait que de ponctuation.

    Un texte vide (jeton fait seulement d'une espace) n'est pas de la ponctuation.
    """
    return body != "" and not any(c.isalnum() for c in body)


def words(model, rows: list[dict]) -> list[dict]:
    """Découpe le contexte et la question en mots, à partir des jetons (règle de l'étape 6).

    Dans chaque segment ("state" puis "question"), sur les jetons non spéciaux :
    - le premier jeton du segment commence un mot ;
    - un jeton qui suit un jeton fait seulement d'une espace (`Ġ`) reste dans le même mot ;
    - sinon, un jeton commence un mot s'il porte le préfixe d'espace, s'il n'est que ponctuation,
      ou si le jeton précédent n'était que ponctuation.
    Chaque mot : segment, positions (dans la séquence), texte lisible.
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


def sentences(model, rows: list[dict]) -> list[dict]:
    """Découpe le contexte en phrases : une phrase se termine sur un mot de ponctuation qui
    contient `.`, `!` ou `?`. Chaque phrase : son indice (à partir de 0), ses positions, son texte.
    """
    out, current = [], []
    for w in words(model, rows):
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


def masked(model, ids: list[int], positions) -> list[int]:
    """La séquence où les jetons aux positions données deviennent `<|pad|>` (référence « masquage »).

    La séquence garde sa longueur : chaque position garde son indice, et les marqueurs ne bougent pas.
    """
    replace = set(positions)
    pad_id = model.tokenizer.pad_token_id
    return [pad_id if p in replace else token_id for p, token_id in enumerate(ids)]
