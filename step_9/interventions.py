"""Étape 9 — interventions sur la paire générée d'une décision, recopiées de l'étape 4.

À l'étape 4, une paire était faite de deux textes jumeaux écrits à la main. Ici, la paire est
**générée** à partir d'une décision seule :
- a = x, l'entrée réelle de la décision ;
- b = x', la même séquence où les jetons de la phrase citée par l'étape 8 sont remplacés par le
  jeton de remplissage `<|pad|>` (le masquage de l'étape 6).
Les deux séquences ont la même longueur, les mêmes marqueurs et la même structure : elles sont
alignées, et les positions se correspondent une à une. Δm = m(x) − m(x') est le poids par masquage
de la phrase citée.

Une **intervention** remplace, pendant le calcul sur une entrée, la valeur d'un point du calcul par
la valeur que ce point a prise, aux mêmes positions, pendant le calcul sur l'autre entrée.

Ce fichier fournit :
- la paire générée, ses rôles de position (dont `citée`) et son alignement ;
- l'enregistrement des valeurs sources (une passe ordinaire sur chaque entrée) ;
- l'intervention elle-même, décrite par une liste de (point, positions, colonnes) ;
- les deux effets : débruitage D (on calcule sur b, on remplace par a) et bruitage N (on calcule
  sur a, on remplace par b), en part de Δm = m(a) - m(b) ;
- l'univers des 216 unités « composant × rôle » et les mesures d'un ensemble d'unités.
Tout le reste est recopié de l'étape 4 sans changement.
"""

# random : tirage reproductible des ensembles aléatoires (spécificité).
import random

# torch : calcul tensoriel.
import torch

# Le découpage et le masquage, et l'instrumentation de l'étape.
import elements as el
import instrument

# Rôles des positions, dans l'ordre d'affichage. Ils forment une partition : chaque position a
# exactement un rôle. `citée` : les jetons de la phrase citée, seules positions qui diffèrent
# entre x et x' ; `contexte` : les jetons des autres phrases du contexte.
ROLES = ["citée", "contexte", "question", "options", "marqueurs", "délimiteurs"]

# Pseudo-rôle « toutes les positions » : le composant pris en entier.
ALL = "toutes"


# --------------------------------------------------------------------------- paire générée


def question_of(text: str) -> dict:
    """La question oui/non au format de l'API : type "noul" et texte de la question."""
    return {"type": "noul", "instructions": text}


def alignment(annotations_a: list[dict], annotations_b: list[dict], markers_a: list, markers_b: list) -> dict:
    """Les deux entrées sont-elles comparables position par position ? Positions modifiées.

    Repris de l'étape 2. Conditions : même longueur, mêmes positions de marqueurs, même structure à
    chaque position (segment, option, token spécial ou non), et au moins une position modifiée,
    jamais spéciale. Pour une paire générée par masquage, elles tiennent par construction ; on les
    contrôle quand même, comme une donnée.
    """
    same_length = len(annotations_a) == len(annotations_b)
    same_markers = markers_a == markers_b
    # Structure identique position par position (n'a de sens que si les longueurs sont égales).
    same_structure = same_length and all(
        (x["segment"], x["option"], x["is_special"]) == (y["segment"], y["option"], y["is_special"])
        for x, y in zip(annotations_a, annotations_b))
    # Positions où le token diffère.
    changed = [x["position"] for x, y in zip(annotations_a, annotations_b) if x["token_id"] != y["token_id"]]
    # Aucune position modifiée ne doit porter un token spécial (délimiteur, marqueur).
    changed_special = any(annotations_a[p]["is_special"] or annotations_b[p]["is_special"] for p in changed)
    ok = same_length and same_markers and same_structure and bool(changed) and not changed_special
    return {"ok": ok, "same_length": same_length, "same_markers": same_markers,
            "same_structure": same_structure, "changed": changed, "changed_special": changed_special}


def role(row: dict, changed: list[int]) -> str:
    """Rôle d'une position, d'après la structure de la séquence (jamais d'après son contenu)."""
    # Un jeton de la phrase citée (seules positions modifiées entre x et x') prime sur le reste.
    if row["position"] in changed:
        return "citée"
    # Marqueur <mask> d'une option : c'est là que la tête lit la décision.
    if row["is_marker"]:
        return "marqueurs"
    # Autres tokens spéciaux : début de séquence et délimiteurs de segments.
    if row["is_special"]:
        return "délimiteurs"
    # Tokens ordinaires, selon le segment qui les contient.
    return {"state": "contexte", "question": "question", "option": "options"}[row["segment"]]


@torch.no_grad()
def record(model, encoded: tuple) -> tuple[float, dict]:
    """Passe ordinaire sur une entrée : métrique et copie de la valeur de chaque point nommé.

    Ces valeurs servent de **sources** : pour intervenir sur l'autre entrée, on y recopie ces valeurs.
    """
    values = {}

    # Lecture : on garde une copie de la valeur et on la laisse passer telle quelle.
    def at(name, value):
        # Un point doit être vu une seule fois par passe ; sinon son nom serait ambigu.
        if name in values:
            raise RuntimeError(f"le point {name} a été vu deux fois dans la même passe forward")
        values[name] = value.clone()
        return value

    out = instrument.forward(model, *encoded, at=at)
    return out["metric"].item(), values


def prepare(model, entry: dict) -> dict:
    """Tout ce qu'il faut pour intervenir sur la paire générée d'une décision.

    `entry` : {"state", "question", "positions"}, où `positions` sont les positions de la phrase
    citée dans la séquence de x. Renvoie les entrées, les rôles, les valeurs sources et Δm.
    Une paire non alignée est une erreur : on s'arrête plutôt que de continuer.
    """
    # Sérialisation de x : ids, positions des marqueurs, question normalisée.
    ids, markers, q = instrument.encode(model, entry["state"], question_of(entry["question"]))
    # x' : la phrase citée masquée. Même longueur, donc mêmes marqueurs.
    ids_b = el.masked(model, ids, entry["positions"])
    encoded = {"a": (ids, markers, q), "b": (ids_b, markers, q)}
    # Annotation des deux séquences (annotate contrôle que chaque marqueur porte bien <mask>).
    annotations = {s: instrument.annotate(model, *encoded[s]) for s in ("a", "b")}
    aligned = alignment(annotations["a"], annotations["b"], markers, markers)
    if not aligned["ok"]:
        raise ValueError(f"la paire générée n'est pas alignée : {aligned}")
    # Les positions modifiées doivent être exactement celles de la phrase citée.
    if aligned["changed"] != sorted(entry["positions"]):
        raise ValueError("les positions modifiées ne sont pas celles de la phrase citée")
    # Rôle de chaque position (même structure pour a et b, puisque la paire est alignée).
    roles = [role(row, aligned["changed"]) for row in annotations["a"]]
    # Positions de chaque rôle, et toutes les positions.
    positions = {r: [p for p, x in enumerate(roles) if x == r] for r in ROLES}
    positions[ALL] = list(range(len(roles)))
    # Passes ordinaires sur a et sur b : métriques et valeurs sources.
    metric, values = {}, {}
    for s in ("a", "b"):
        metric[s], values[s] = record(model, encoded[s])
    return {"entry": entry, "encoded": encoded, "annotations": annotations, "alignment": aligned,
            "roles": roles, "positions": positions, "metric": metric, "values": values,
            "delta": metric["a"] - metric["b"], "flip": (metric["a"] > 0) != (metric["b"] > 0)}


# --------------------------------------------------------------------------- intervention


def masks_of(values: dict, spec: list) -> dict:
    """Masques booléens d'une intervention, un par point, de la forme du point sans le lot : (n, D).

    `spec` est une liste de (point, positions, colonnes). `colonnes` vaut None (toutes les
    dimensions) ou (début, fin) : le bloc d'une tête dans `trunk.{i}.attn.z`. Plusieurs éléments
    sur le même point s'ajoutent (union des masques).
    """
    masks = {}
    for point, positions, columns in spec:
        # Masque vide à la première rencontre du point.
        if point not in masks:
            masks[point] = torch.zeros(values[point].shape[1:], dtype=torch.bool, device=values[point].device)
        # Bloc de colonnes concerné (toutes par défaut).
        start, end = columns if columns is not None else (0, values[point].shape[-1])
        # Les positions × colonnes remplacées passent à True.
        if positions:
            masks[point][positions, start:end] = True
    return masks


def same_bits(x: torch.Tensor, y: torch.Tensor) -> bool:
    """Deux tenseurs float32 sont-ils identiques au bit près ? (0.0 et -0.0 sont distingués.)"""
    return torch.equal(x.view(torch.int32), y.view(torch.int32))


def unchanged(masks: dict, source: dict, current: dict) -> bool:
    """Le remplacement laisse-t-il chaque valeur identique au bit près ?

    Si oui pour tous les points, l'intervention ne change rien : le premier point remplacé reçoit sa
    propre valeur, donc tout ce qui suit est inchangé, et ainsi de suite. C'est le raccourci exact.
    """
    return all(same_bits(source[n][0][m], current[n][0][m]) for n, m in masks.items())


@torch.no_grad()
def run(model, encoded: tuple, masks: dict, source: dict) -> float:
    """Passe sur `encoded` où chaque point de `masks` reçoit `source` là où son masque est vrai."""
    # Un point en lecture seule ne peut pas être remplacé exactement par un hook : on refuse.
    forbidden = set(masks) & set(instrument.read_only_points(model))
    if forbidden:
        raise ValueError(f"points en lecture seule, non remplaçables : {sorted(forbidden)}")

    # torch.where choisit, élément par élément, la valeur source (masque vrai) ou la valeur courante :
    # c'est une sélection, sans aucun calcul, donc exacte.
    def at(name, value):
        if name in masks:
            return torch.where(masks[name], source[name], value)
        return value

    return instrument.forward(model, *encoded, at=at)["metric"].item()


def patched(model, prep: dict, spec: list, target: str) -> tuple[float, bool]:
    """Métrique de `target` ("a" ou "b") quand les unités de `spec` reçoivent la valeur de l'autre entrée.

    Renvoie (métrique, raccourci pris). Avec le raccourci, la métrique est celle de la passe ordinaire.
    """
    source = "b" if target == "a" else "a"
    masks = masks_of(prep["values"][target], spec)
    if unchanged(masks, prep["values"][source], prep["values"][target]):
        return prep["metric"][target], True
    return run(model, prep["encoded"][target], masks, prep["values"][source]), False


def effect(model, prep: dict, spec: list) -> dict:
    """Débruitage D et bruitage N d'une même unité, en part de Δm.

    - D = (m(b ← a sur U) - m(b)) / Δm : part de Δm que U suffit à restaurer dans b ;
    - N = (m(a) - m(a ← b sur U)) / Δm : part de Δm perdue quand U prend sa valeur de b dans a.
    """
    m_b_from_a, skip_b = patched(model, prep, spec, "b")
    m_a_from_b, skip_a = patched(model, prep, spec, "a")
    delta = prep["delta"]
    return {"D": (m_b_from_a - prep["metric"]["b"]) / delta,
            "N": (prep["metric"]["a"] - m_a_from_b) / delta,
            "skipped": int(skip_b) + int(skip_a)}


# --------------------------------------------------------------------------- unités et ensembles


def unit_spec(item: dict, positions: list[int]) -> list:
    """Intervention sur un composant (ou une tête) aux positions données."""
    return [(item["point"], positions, item.get("columns"))]


def universe(model, prep: dict) -> dict:
    """Les 216 unités « composant × rôle » (36 composants × 6 rôles), avec leur intervention.

    Ensemble, elles couvrent chaque composant à chaque position, une seule fois.
    """
    return {f"{c['name']}@{r}": unit_spec(c, prep["positions"][r])
            for c in instrument.components(model) for r in ROLES}


def set_spec(units: dict, names: list[str]) -> list:
    """Intervention sur un ensemble d'unités : la réunion de leurs interventions."""
    return [element for name in names for element in units[name]]


def coverage(units: dict, names: list[str], length: int, n_components: int) -> float:
    """Part du modèle : cases (composant, position) couvertes par l'ensemble, sur n_components × L."""
    return sum(len(positions) for name in names for _, positions, _ in units[name]) / (n_components * length)


def set_measures(model, prep: dict, units: dict, names: list[str]) -> dict:
    """Nécessité et suffisance d'un ensemble H, calculées sur a.

    - nécessité N(H) : toutes les unités de H prennent leur valeur de b ;
    - suffisance S(H) = (m(a ← b sur le complément de H) - m(b)) / Δm : toutes les unités hors de H
      prennent leur valeur de b ; seules H et l'entrée voient encore la différence.
    """
    members = set(names)
    rest = [n for n in units if n not in members]
    m_without, _ = patched(model, prep, set_spec(units, names), "a")
    m_only, _ = patched(model, prep, set_spec(units, rest), "a")
    m_a, m_b, delta = prep["metric"]["a"], prep["metric"]["b"], prep["delta"]
    return {
        "N": (m_a - m_without) / delta,
        "S": (m_only - m_b) / delta,
        "m_without": m_without,
        "m_only": m_only,
        # H seul conserve-t-il la décision de a ? (signe de la métrique)
        "reproduces": (m_only > 0) == (m_a > 0),
        # Neutraliser H donne-t-il la décision de b ?
        "inverts": (m_without > 0) == (m_b > 0),
    }


def necessity(model, prep: dict, units: dict, names: list[str]) -> float:
    """Nécessité N(H) seule (pour les ensembles aléatoires de la spécificité)."""
    m_without, _ = patched(model, prep, set_spec(units, names), "a")
    return (prep["metric"]["a"] - m_without) / prep["delta"]


def random_sets(names: list[str], excluded: list[str], size: int, count: int, seed: int) -> list[list[str]]:
    """`count` ensembles de `size` unités tirées sans remise hors de `excluded`, avec la graine `seed`.

    Le tirage ne dépend que de la liste des noms et de la graine : il est le même pour toutes les paires.
    """
    rng = random.Random(seed)
    pool = [n for n in names if n not in set(excluded)]
    return [rng.sample(pool, size) for _ in range(count)]
