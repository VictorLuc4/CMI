"""Étape 5 — justifications en français, une par paire (tâche 5.1).

Chaque phrase est un squelette. Les nombres sont lus dans les fichiers de l'étape 4.
Le script ne charge pas le modèle, et il n'appelle aucun modèle de langue.

Lancement, depuis la racine : `uv run step_5/explain.py`.
"""

# json : lecture des mesures et écriture des justifications.
import json

# Path : fichiers.
from pathlib import Path

# Les textes des paires, et les formulations autorisées.
import claims as cl
from cases import SELECTION, TEST

# Mesures enregistrées par l'étape 4. On lit ces fichiers. On n'importe pas son code.
STEP4 = Path(__file__).parent.parent / "step_4" / "outputs"
OUTPUT = Path(__file__).parent / "outputs"

# Identifiants des phrases, dans l'ordre de lecture.
REQUIRED = [
    "comparaison", "principe", "score", "tokens", "necessite", "part",
    "suffisance", "specificite", "limite",
]


def fr_num(value: float) -> str:
    """Un score, avec une décimale et le signe, virgule française."""
    return f"{value:+.1f}".replace(".", ",")


def fr_pct(value: float) -> str:
    """Une part de l'écart, en pourcent, une décimale, avec le signe."""
    return f"{100 * value:+.1f}".replace(".", ",") + " %"


def fr_part(value: float) -> str:
    """Une part du modèle, entre 0 et 1, sans signe."""
    return f"{100 * value:.1f}".replace(".", ",") + " %"


def fr_p(value: float) -> str:
    """Une p-valeur, trois décimales, sans signe."""
    return f"{value:.3f}".replace(".", ",")


def visible(token: str) -> str:
    """Le morceau tel qu'un lecteur le voit. Le préfixe Ġ du découpage marque une espace."""
    if token.startswith("Ġ"):
        return token[1:]
    return token


def show_state(state) -> str:
    """Le contexte, phrase ou JSON, en une ligne."""
    if isinstance(state, str):
        return state
    return json.dumps(state, ensure_ascii=False)


def sentence(name: str, text: str, sources: list[dict]) -> dict:
    """Une phrase et les mesures qui la portent."""
    return {"id": name, "text": text, "sources": sources}


def load() -> dict:
    """Les trois familles de mesures. L'absence d'un fichier d'arêtes est une donnée, pas une erreur."""
    circuit = json.loads((STEP4 / "circuit.json").read_text())
    verify = json.loads((STEP4 / "verify_report.json").read_text())
    metrics = {}
    for row in verify["pairs"]["selection"] + verify["pairs"]["test"]:
        metrics[row["id"]] = row
    edges = {}
    for path in (STEP4 / "edges").glob("*.json"):
        if path.name == "index.json":
            continue
        row = json.loads(path.read_text())
        edges[row["pair"]] = row
    return {"circuit": circuit, "metrics": metrics, "edges": edges}


def direct_ranking(edge_row: dict, h3: list[str]) -> list[tuple[str, float, float]]:
    """Les unités de H3, de la plus forte écriture directe N vers la décision à la plus faible.

    Un récepteur autre que la décision est une erreur de lecture, pas une arête à ignorer.
    """
    ranked = []
    for unit in h3:
        key = f"{unit}{cl.ARROW}{cl.DECISION}"
        effect = edge_row["edges"][key]
        ranked.append((unit, effect["N"], effect["D"]))
    # N d'abord. À N égal, D départage, puis le nom, pour un ordre stable.
    ranked.sort(key=lambda item: (-item[1], -item[2], item[0]))
    return ranked


def named(unit: str) -> str:
    """Le nom technique, précédé de sa périphrase quand elle existe."""
    if unit in cl.GLOSS:
        return f"{cl.GLOSS[unit]} ({unit})"
    return unit


def comparaison(pair: dict) -> dict:
    """Les deux textes, tels qu'ils sont écrits dans les données."""
    state_a = show_state(pair["a"]["state"])
    state_b = show_state(pair["b"]["state"])
    question_a = pair["a"]["question"]
    question_b = pair["b"]["question"]
    if state_a == state_b:
        text = (
            f"On compare deux questions sur le même contexte « {state_a} ». "
            f"La première demande : « {question_a} ». La seconde : « {question_b} »."
        )
    elif question_a == question_b:
        text = (
            f"On compare deux contextes qui posent la même question : « {question_a} ». "
            f"Le premier : « {state_a} ». Le second : « {state_b} »."
        )
    else:
        text = (
            f"On compare deux textes. Le premier : « {state_a} », question « {question_a} ». "
            f"Le second : « {state_b} », question « {question_b} »."
        )
    return sentence("comparaison", text, [
        {"kind": "cases", "pair": pair["id"], "side": "a", "field": "state", "value": pair["a"]["state"]},
        {"kind": "cases", "pair": pair["id"], "side": "b", "field": "state", "value": pair["b"]["state"]},
        {"kind": "cases", "pair": pair["id"], "side": "a", "field": "question", "value": question_a},
        {"kind": "cases", "pair": pair["id"], "side": "b", "field": "question", "value": question_b},
    ])


def score_sentence(pair_id: str, metrics: dict) -> dict:
    """Le score des deux textes et ce que leur signe veut dire."""
    metric_a = metrics["metric_a"]
    metric_b = metrics["metric_b"]
    delta = metrics["delta"]
    if metric_a > 0 and metric_b > 0:
        sign = "Les deux scores sont positifs : le modèle penche vers oui dans les deux textes."
    elif metric_a < 0 and metric_b < 0:
        sign = "Les deux scores sont négatifs : le modèle penche vers non dans les deux textes."
    else:
        sign = "Les deux scores ne penchent pas du même côté."
    text = (
        f"Sur le premier texte, le score vaut {fr_num(metric_a)}. "
        f"Sur le second, il vaut {fr_num(metric_b)}. "
        f"L'écart, premier moins second, vaut {fr_num(delta)}. {sign}"
    )
    return sentence("score", text, [
        {"kind": "metric", "pair": pair_id, "field": "metric_a", "value": metric_a, "format": "num"},
        {"kind": "metric", "pair": pair_id, "field": "metric_b", "value": metric_b, "format": "num"},
        {"kind": "metric", "pair": pair_id, "field": "delta", "value": delta, "format": "num"},
    ])


def tokens_sentence(pair_id: str, changed: list[dict]) -> dict:
    """Les morceaux qui diffèrent, avec le rôle enregistré."""
    if not changed:
        raise ValueError(f"la paire {pair_id} n'a aucun token modifié")
    parts = []
    sources = []
    for token in changed:
        shown_a = visible(token["a"])
        shown_b = visible(token["b"])
        role = cl.ROLES[token["role"]]
        parts.append(f"« {shown_a} » contre « {shown_b} » ({role})")
        sources.append({"kind": "changed", "pair": pair_id, "position": token["position"],
                        "field": "a", "value": token["a"], "shown": shown_a})
        sources.append({"kind": "changed", "pair": pair_id, "position": token["position"],
                        "field": "b", "value": token["b"], "shown": shown_b})
        sources.append({"kind": "changed", "pair": pair_id, "position": token["position"],
                        "field": "role", "value": token["role"]})
    text = (
        "Les deux entrées diffèrent par les morceaux relevés par la mesure : "
        + " ; ".join(parts)
        + ". Ce sont les endroits d'où la différence entre les deux textes entre dans le calcul."
    )
    return sentence("tokens", text, sources)


def necessity_sentence(pair_id: str, record: dict, size: int) -> dict:
    """Remplacer les écritures de l'ensemble par celles de l'autre texte."""
    same = "a" if record["inverts"] else "n'a pas"
    text = (
        f"Si, pendant le calcul du premier texte, on remplace ce qu'écrivent les {size} composants testés "
        f"par ce qu'ils écrivent sur le second, le score devient {fr_num(record['m_without'])}. "
        f"L'écart perd {fr_pct(record['N'])}. "
        f"Ce score {same} le signe du second texte."
    )
    return sentence("necessite", text, [
        {"kind": "circuit", "pair": pair_id, "field": "m_without", "value": record["m_without"], "format": "num"},
        {"kind": "circuit", "pair": pair_id, "field": "N", "value": record["N"], "format": "pct"},
        {"kind": "circuit", "pair": pair_id, "field": "inverts", "value": record["inverts"]},
        {"kind": "size", "which": "circuit", "value": size},
    ])


def share_sentence(pair_id: str, record: dict, size: int) -> dict:
    """La part du modèle couverte, et ce qu'elle ne permet pas de dire."""
    text = (
        f"Ces {size} composants couvrent {fr_part(record['coverage'])} des cases du modèle sur ce texte. "
        f"{cl.NOT_SMALL}"
    )
    return sentence("part", text, [
        {"kind": "circuit", "pair": pair_id, "field": "coverage", "value": record["coverage"], "format": "part"},
        {"kind": "size", "which": "circuit", "value": size},
    ])


def sufficiency_sentence(pair_id: str, record: dict, h3_record: dict, target: float, h3_size: int) -> dict:
    """Ne garder que l'ensemble, et comparer à l'ensemble plus petit sur la même paire."""
    share = record["S"]
    band = cl.band_of(share, target)
    extra = ""
    if share > 1:
        extra = " " + cl.OVERSHOOT
    text = (
        f"Si on ne garde que leurs écritures et qu'on remplace tout le reste par les écritures du second texte, "
        f"le score devient {fr_num(record['m_only'])}. Il reste {fr_pct(share)} de l'écart. "
        f"{cl.BANDS[band]}{extra} "
        f"L'ensemble plus petit de {h3_size} composants, mesuré à part sur la même paire, "
        f"en garde {fr_pct(h3_record['S'])}."
    )
    return sentence("suffisance", text, [
        {"kind": "circuit", "pair": pair_id, "field": "m_only", "value": record["m_only"], "format": "num"},
        {"kind": "circuit", "pair": pair_id, "field": "S", "value": share, "format": "pct"},
        {"kind": "h3", "pair": pair_id, "field": "S", "value": h3_record["S"], "format": "pct"},
        {"kind": "target", "value": target},
        {"kind": "size", "which": "H3", "value": h3_size},
        {"kind": "band", "value": band},
    ])


def specificity_sentence(pair_id: str, h3_record: dict, circuit_size: int, h3_size: int, defined: bool) -> dict:
    """La comparaison au hasard. Indéfinie pour le grand ensemble, citée pour le petit."""
    if defined:
        raise ValueError("la spécificité du circuit est définie : la phrase prévue ne s'applique plus")
    # p = (1 + k) / 101, donc k est le nombre d'ensembles tirés au moins aussi forts.
    p_value = h3_record["p_value"]
    count = p_value * 101 - 1
    if abs(count - round(count)) > 1e-9:
        raise ValueError(f"p-valeur de {pair_id} qui ne retombe pas sur un nombre d'ensembles : {p_value}")
    count = int(round(count))
    if count == 0:
        drawn = "Aucun des 100 groupes tirés au hasard ne fait au moins aussi bien"
    else:
        drawn = f"Sur 100 groupes tirés au hasard, {count} font au moins aussi bien"
    rare = "C'est plus rare que 5 groupes sur 100." if p_value <= 0.05 else "Ce n'est pas plus rare que 5 groupes sur 100."
    if defined:
        opening = (
            f"La comparaison de ces {circuit_size} composants à d'autres groupes de même taille a été faite."
        )
    else:
        opening = (
            f"On n'a pas comparé ces {circuit_size} composants à d'autres groupes de même taille : "
            f"il n'en reste pas assez en dehors."
        )
    text = (
        f"{opening} Pour les {h3_size} composants, la comparaison a été faite. "
        f"{drawn} (p = {fr_p(p_value)}). {rare}"
    )
    return sentence("specificite", text, [
        {"kind": "h3", "pair": pair_id, "field": "p_value", "value": p_value, "format": "p"},
        {"kind": "specificity_defined", "value": defined},
        {"kind": "random_count", "pair": pair_id, "value": count},
    ])


def writing_sentence(pair_id: str, ranked: list[tuple[str, float, float]], h3_size: int) -> dict:
    """L'écriture directe la plus forte, et la suivante, recalculées sur cette paire."""
    first, second = ranked[0], ranked[1]
    tie = first[1] == second[1]
    if tie:
        head = f"deux composants sont à égalité pour l'écriture directe la plus forte : {named(first[0])} et {named(second[0])}."
    else:
        head = f"l'écriture directe la plus forte est {named(first[0])}."
    text = (
        f"On a aussi mesuré ce qu'un composant écrit seul, en figeant tout le calcul après lui. "
        f"Parmi les {h3_size} composants de l'ensemble plus petit, {head} "
        f"Remplacer cette écriture par celle de l'autre texte retire {fr_pct(first[1])} de l'écart. "
        f"L'écrire dans l'autre texte en restaure {fr_pct(first[2])}. "
        f"Le suivant est {named(second[0])} : il en retire {fr_pct(second[1])}."
    )
    return sentence("ecriture", text, [
        {"kind": "direct", "pair": pair_id, "rank": 1, "unit": first[0], "field": "N", "value": first[1], "format": "pct"},
        {"kind": "direct", "pair": pair_id, "rank": 1, "unit": first[0], "field": "D", "value": first[2], "format": "pct"},
        {"kind": "direct", "pair": pair_id, "rank": 2, "unit": second[0], "field": "N", "value": second[1], "format": "pct"},
        {"kind": "edge", "pair": pair_id, "unit": first[0]},
        {"kind": "edge", "pair": pair_id, "unit": second[0]},
    ])


def justify(pair: dict, set_name: str, data: dict) -> dict:
    """La justification d'une paire. Les phrases suivent toujours le même ordre."""
    circuit = data["circuit"]
    pair_id = pair["id"]
    record = circuit["pairs"][pair_id]
    h3_record = circuit["H3_pairs"][pair_id]
    size = len(circuit["circuit"])
    h3_size = len(circuit["H3"])
    target = circuit["target"]
    sentences = [
        comparaison(pair),
        sentence("principe", cl.PRINCIPLE, [{"kind": "definition", "name": "principle"}]),
        score_sentence(pair_id, data["metrics"][pair_id]),
        tokens_sentence(pair_id, record["changed"]),
        necessity_sentence(pair_id, record, size),
        share_sentence(pair_id, record, size),
        sufficiency_sentence(pair_id, record, h3_record, target, h3_size),
        specificity_sentence(pair_id, h3_record, size, h3_size, circuit["specificity_defined"]),
    ]
    if pair_id in data["edges"]:
        ranked = direct_ranking(data["edges"][pair_id], circuit["H3"])
        sentences.append(writing_sentence(pair_id, ranked, h3_size))
    else:
        sentences.append(sentence("non_mesure", cl.NOT_MEASURED, [{"kind": "edges_absent", "pair": pair_id}]))
    sentences.append(sentence("limite", cl.LIMIT, [{"kind": "definition", "name": "limit"}]))
    return {"pair": pair_id, "set": set_name, "sentences": sentences}


def render(item: dict) -> str:
    """La lecture d'une paire : le titre, puis les phrases."""
    lines = [f"# {item['pair']}", "", f"Jeu : {item['set']}.", ""]
    for row in item["sentences"]:
        lines.append(row["text"])
        lines.append("")
    return "\n".join(lines)


def winners_across(data: dict) -> dict:
    """Le composant en tête de l'écriture directe, sur chaque paire où les arêtes existent."""
    found = {}
    for pair_id, edge_row in data["edges"].items():
        ranked = direct_ranking(edge_row, data["circuit"]["H3"])
        found[pair_id] = ranked[0][0]
    names = set(found.values())
    return {"pairs": found, "same": len(names) == 1, "name": names.pop() if len(names) == 1 else None}


def main() -> None:
    data = load()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    items = []
    for set_name, pairs in (("selection", SELECTION), ("test", TEST)):
        for pair in pairs:
            item = justify(pair, set_name, data)
            items.append(item)
            (OUTPUT / f"{pair['id']}.md").write_text(render(item))
    across = winners_across(data)
    payload = {"explanations": items, "direct_winners": across}
    (OUTPUT / "explanations.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2))
    lines = ["# Justifications", ""]
    if across["same"]:
        lines.append(
            f"Sur les {len(across['pairs'])} paires où l'écriture directe a été mesurée, "
            f"la plus forte est chaque fois {across['name']}."
        )
    else:
        lines.append(
            "L'écriture directe la plus forte n'est pas le même composant sur toutes les paires mesurées."
        )
    lines.append("")
    for item in items:
        lines.append(render(item))
    (OUTPUT / "explanations.md").write_text("\n".join(lines))
    print(f"{len(items)} justifications. Résultats : {OUTPUT}")


if __name__ == "__main__":
    main()
