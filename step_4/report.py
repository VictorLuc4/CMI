"""Étape 4 — graphe, prédictions et critères (tâche 4.4).

Lit les sorties de verify.py, circuit.py et edges.py. Échoue si l'une manque.
Les arêtes attendues sont celles de `hypotheses.EDGE_PAIRS`.
Écrit :
- `outputs/graph.json`, le graphe de chaque paire, exploitable par une machine ;
- `outputs/graph.md`, la lecture humaine : circuit, comparaison à H3, médianes des arêtes ;
- `outputs/graphs/<id>.md`, le graphe d'une paire ;
- `outputs/validation.md` et `outputs/validation.json`, les prédictions et les critères.

Lancement, depuis la racine : `uv run step_4/report.py`.
"""

# json : lecture et écriture. math : effets finis. sys : code de sortie.
import json
import math
import sys

# statistics.median : même convention que circuit.py.
from statistics import median

# Path : fichiers de l'étape.
from pathlib import Path

# Les jeux, pour connaître les paires attendues, et les données fixées, pour les prédictions.
import hypotheses as hy
from cases import SELECTION, TEST

# Dossiers de sortie.
OUTPUT = Path(__file__).parent / "outputs"
EDGES = OUTPUT / "edges"
GRAPHS = OUTPUT / "graphs"

# Séparateur des noms d'arêtes, le même que dans paths.py. On ne l'importe pas : ce script ne
# recharge pas le modèle, il ne lit que les fichiers déjà écrits.
ARROW = " -> "


def ids_of(set_name: str) -> list[str]:
    """Identifiants des paires d'un jeu, dans l'ordre des données."""
    pairs = SELECTION if set_name == "selection" else TEST
    return [p["id"] for p in pairs]


def load() -> tuple[dict, list[str]]:
    """Charge les trois résultats. La liste donne ce qui manque, sans rien inventer."""
    missing = []
    found = {}
    for name in ("verify_report.json", "circuit.json"):
        path = OUTPUT / name
        if path.exists():
            found[name] = json.loads(path.read_text())
        else:
            missing.append(name)
    index = EDGES / "index.json"
    if index.exists():
        found["index.json"] = json.loads(index.read_text())
    else:
        missing.append("edges/index.json")
    found["edges"] = {}
    # Le circuit est lu pour les 35 paires. Les arêtes, seulement pour EDGE_PAIRS.
    for pair_id in hy.EDGE_PAIRS:
        path = EDGES / f"{pair_id}.json"
        if path.exists():
            found["edges"][pair_id] = json.loads(path.read_text())
        else:
            missing.append(f"edges/{pair_id}.json")
    return found, missing


def pct(x) -> str:
    """Une part de Δm en pourcentage, ou un tiret si la valeur manque."""
    return "—" if x is None else f"{100 * x:+.1f} %"


def table(header: list[str], rows: list[list[str]]) -> list[str]:
    """Un tableau Markdown."""
    lines = ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    for row in rows:
        lines.append("| " + " | ".join(row) + " |")
    return lines


def med(values: list[float]):
    """Médiane, ou None si la liste est vide."""
    return median(values) if values else None


def pair_ids(data: dict, set_name: str) -> list[str]:
    """Paires d'un jeu présentes dans les mesures du circuit."""
    return [i for i in ids_of(set_name) if i in data]


def summary(records: dict, set_name: str) -> dict:
    """Médianes d'un ensemble sur un jeu, et les taux calculés sur les seules paires à inversion."""
    ids = pair_ids(records, set_name)
    flips = [i for i in ids if records[i]["flip"]]
    p_values = [records[i]["p_value"] for i in ids if records[i]["p_value"] is not None]
    return {
        "pairs": len(ids),
        "flips": len(flips),
        "N": med([records[i]["N"] for i in ids]),
        "S": med([records[i]["S"] for i in ids]),
        "reproduction": (sum(records[i]["reproduces"] for i in flips) / len(flips)) if flips else None,
        "inversion": (sum(records[i]["inverts"] for i in flips) / len(flips)) if flips else None,
        "p_median": med(p_values),
        "p_significant": sum(1 for p in p_values if p <= 0.05),
        "p_count": len(p_values),
        "coverage": med([records[i]["coverage"] for i in ids]),
    }


def measured_ids(found: dict, set_name: str) -> list[str]:
    """Paires d'un jeu pour lesquelles un fichier d'arêtes a été chargé."""
    return [i for i in ids_of(set_name) if i in found["edges"]]


def edge_rows(found: dict) -> list[dict]:
    """Une ligne par arête : médianes de D et de N sur les paires mesurées, et le bruit."""
    keys = found["index.json"]["edges"]
    # Les médianes de chaque jeu ne portent que sur les paires de EDGE_PAIRS de ce jeu.
    groups = {name: measured_ids(found, name) for name in ("selection", "test")}
    rows = []
    for key in keys:
        def values(ids, effect):
            return [found["edges"][i]["edges"][key][effect] for i in ids]

        def metric_shift(ids, effect):
            # Écart de métrique, pas la part de Δm : le seuil de 1e-4 est dans cette unité.
            return [abs(found["edges"][i]["edges"][key][effect] * found["edges"][i]["delta"]) for i in ids]

        row = {"edge": key}
        for name, ids in groups.items():
            row[f"D_{name}"] = med(values(ids, "D")) if ids else None
            row[f"N_{name}"] = med(values(ids, "N")) if ids else None
        # Le bruit se juge sur la sélection mesurée. Sans aucune paire, on ne le déclare pas.
        selection = groups["selection"]
        row["noise"] = bool(selection) and (
            med(metric_shift(selection, "D")) <= hy.SIGNIFICANCE
            and med(metric_shift(selection, "N")) <= hy.SIGNIFICANCE)
        rows.append(row)
    # Les plus fortes en débruitage d'abord. Le nom départage, pour un ordre stable.
    return sorted(rows, key=lambda r: (-abs(r["D_selection"] or 0), r["edge"]))


def concerned(pred: dict, edges: dict) -> list[str]:
    """Paires concernées par une prédiction, parmi celles dont les arêtes sont mesurées.

    P4 ne passe pas ici : elle lit le circuit, qui couvre les 16 paires de sélection.
    """
    measured = [i for i in ids_of("selection") + ids_of("test") if i in edges]
    if pred["pairs"] == "selection":
        return [i for i in measured if i in ids_of("selection")]
    if pred["pairs"] == "contexte":
        return [i for i in measured if edges[i]["changes"] == "contexte"]
    return measured


def evaluate(pred: dict, found: dict) -> dict:
    """Verdict d'une prédiction. Un ex aequo en tête ne compte pas comme une victoire unique."""
    edges = found["edges"]
    circuit = found["circuit.json"]
    ids = concerned(pred, edges)
    if pred["kind"] == "top_sender":
        pool = circuit["H3"]
        scores = {name: med([edges[i]["edges"][f"{name}{ARROW}{pred['receiver']}"][pred["effect"]] for i in ids])
                  for name in pool}
        best = max(scores, key=scores.get)
        holds = scores[pred["sender"]] > max(v for n, v in scores.items() if n != pred["sender"])
        return {"pairs": len(ids), "holds": holds, "best": best, "scores": scores}
    if pred["kind"] == "greater_edge":
        left = f"{pred['edge'][0]}{ARROW}{pred['edge'][1]}"
        right = f"{pred['than'][0]}{ARROW}{pred['than'][1]}"
        a = med([edges[i]["edges"][left][pred["effect"]] for i in ids])
        b = med([edges[i]["edges"][right][pred["effect"]] for i in ids])
        return {"pairs": len(ids), "holds": a > b, "values": {left: a, right: b}}
    if pred["kind"] == "top_head":
        prefix = f"{pred['component']}.h"
        suffix = f"@{pred['role']}{ARROW}{pred['receiver']}"
        # Les têtes présentes dans le fichier, pas une liste de 16 écrite ici.
        names = [k for k in edges[ids[0]]["edges"] if k.startswith(prefix) and k.endswith(suffix)]
        scores = {name: med([edges[i]["edges"][name][pred["effect"]] for i in ids]) for name in names}
        best = max(scores, key=scores.get)
        expected = f"{prefix}{pred['head']}{suffix}"
        holds = expected in scores and scores[expected] > max(v for n, v in scores.items() if n != expected)
        return {"pairs": len(ids), "holds": holds, "best": best, "expected": expected, "scores": scores}
    if pred["kind"] == "smaller_circuit":
        selection = ids_of("selection")
        med_s = med([circuit["pairs"][i]["S"] for i in selection])
        holds = len(circuit["circuit"]) < len(circuit["H3"]) and med_s >= hy.SUFFICIENCY_TARGET
        return {"pairs": len(selection), "holds": holds, "units": len(circuit["circuit"]),
                "H3_units": len(circuit["H3"]), "median_S": med_s}
    raise ValueError(f"type de prédiction inconnu : {pred['kind']}")


def write_graph(found: dict, rows: list[dict]) -> None:
    """`graph.json` pour la machine, `graph.md` et un fichier par paire pour la lecture."""
    circuit = found["circuit.json"]
    GRAPHS.mkdir(parents=True, exist_ok=True)
    endpoints = set()
    for key in found["index.json"]["edges"]:
        sender, receiver = key.split(ARROW, 1)
        endpoints.add(sender)
        endpoints.add(receiver)
    pairs = {}
    for pair_id, edge_file in found["edges"].items():
        record = circuit["pairs"][pair_id]
        pairs[pair_id] = {
            "set": edge_file["set"], "changes": edge_file["changes"], "delta": edge_file["delta"],
            "flip": edge_file["flip"], "changed": record["changed"],
            "N": record["N"], "S": record["S"], "reproduces": record["reproduces"],
            "inverts": record["inverts"], "p_value": record["p_value"], "coverage": record["coverage"],
            "edges": edge_file["edges"],
        }
        lines = [f"# {pair_id}", "",
                 f"Jeu : {edge_file['set']}. Δm = {edge_file['delta']:+.4f}. "
                 f"Inversion : {'oui' if edge_file['flip'] else 'non'}.", "",
                 "Tokens modifiés : " + ", ".join(
                     f"{c['a']} → {c['b']} (position {c['position']})" for c in record["changed"]), "",
                 f"Circuit : N = {pct(record['N'])}, S = {pct(record['S'])}, "
                 f"part du modèle = {100 * record['coverage']:.1f} %.", "",
                 "Arêtes, de la plus forte en débruitage à la plus faible.", ""]
        ordered = sorted(edge_file["edges"], key=lambda k: -abs(edge_file["edges"][k]["D"]))
        body = [[k, pct(edge_file["edges"][k]["D"]), pct(edge_file["edges"][k]["N"])] for k in ordered]
        lines += table(["arête", "D", "N"], body)
        (GRAPHS / f"{pair_id}.md").write_text("\n".join(lines) + "\n")
    graph = {"circuit": circuit["circuit"], "target": circuit["target"], "nodes": sorted(endpoints),
             "pairs": pairs}
    (OUTPUT / "graph.json").write_text(json.dumps(graph, ensure_ascii=False))
    # Lecture d'ensemble.
    lines = ["# Graphe causal", "",
             f"Circuit de {len(circuit['circuit'])} unités, choisi sur la sélection, "
             f"seuil de suffisance {100 * circuit['target']:.0f} %.", "",
             "## Unités du circuit", ""]
    for index, name in enumerate(circuit["circuit"], start=1):
        step = circuit["history"][index]
        lines.append(f"{index}. `{name}` — S {pct(step['median_S'])}, N {pct(step['median_N'])}")
    lines += ["", "## Circuit contre H3", ""]
    header = ["ensemble", "unités", "jeu", "N", "S", "reproduction", "inversion", "p médiane", "p ≤ 0,05", "part"]
    body = []
    for label, records, defined in (
            ("circuit", circuit["pairs"], circuit["specificity_defined"]),
            ("H3", circuit["H3_pairs"], circuit["H3_specificity_defined"])):
        size = len(circuit["circuit"]) if label == "circuit" else len(circuit["H3"])
        for set_name in ("selection", "test"):
            s = summary(records, set_name)
            p_txt = f"{s['p_median']:.3f}" if defined else "indéfinie"
            count = f"{s['p_significant']}/{s['p_count']}" if defined else "—"
            body.append([label, str(size), set_name, pct(s["N"]), pct(s["S"]),
                         pct(s["reproduction"]), pct(s["inversion"]), p_txt, count,
                         pct(s["coverage"])])
    lines += table(header, body)
    measured = ", ".join(f"`{i}`" for i in hy.EDGE_PAIRS)
    lines += ["", "## Arêtes", "",
              f"Médianes sur les paires de `EDGE_PAIRS` : {measured}. "
              "Aucune paire de test n'a d'arête mesurée : la colonne test vaut « — ».",
              "D et N sont des parts de Δm. « bruit » : les deux écarts de métrique "
              f"médians sur la sélection mesurée sont au plus {hy.SIGNIFICANCE:g}, le seuil de l'étape 1. "
              "Ces arêtes restent dans la table.", ""]
    body = [[r["edge"], pct(r["D_selection"]), pct(r["N_selection"]), pct(r["D_test"]), pct(r["N_test"]),
             "oui" if r["noise"] else "non"] for r in rows]
    lines += table(["arête", "D sélection", "N sélection", "D test", "N test", "bruit"], body)
    lines += ["", "Le graphe de chaque paire est dans `graphs/<id>.md` et dans `graph.json`.", ""]
    (OUTPUT / "graph.md").write_text("\n".join(lines) + "\n")


def write_validation(found: dict, predictions: list[dict], criteria: dict) -> None:
    """La synthèse : prédictions et critères."""
    lines = ["# Étape 4 — validation", "", "## Prédictions", ""]
    for pred, result in zip(hy.PREDICTIONS, predictions):
        lines.append(f"### {pred['id']}")
        lines.append("")
        lines.append(pred["text"])
        lines.append("")
        lines.append(f"Paires : {result['pairs']}. Verdict : {'confirmée' if result['holds'] else 'réfutée'}.")
        lines.append("")
        lines.append("```")
        shown = {k: v for k, v in result.items() if k != "scores"}
        lines.append(json.dumps(shown, ensure_ascii=False, indent=2))
        lines.append("```")
        lines.append("")
    lines += ["## Critères", ""]
    for name, ok in criteria.items():
        lines.append(f"- [{'x' if ok else ' '}] {name}")
    (OUTPUT / "validation.md").write_text("\n".join(lines) + "\n")
    (OUTPUT / "validation.json").write_text(json.dumps(
        {"predictions": predictions, "criteria": criteria}, indent=2, ensure_ascii=False))


def criteria_of(found: dict, rows: list[dict], predictions: list[dict]) -> dict:
    """Les critères de sortie qui se lisent sur les fichiers. L'exactitude vient de verify.py."""
    verify = found["verify_report.json"]["criteria"]
    circuit = found["circuit.json"]
    selection = ids_of("selection")
    med_s = med([circuit["pairs"][i]["S"] for i in selection])
    last = circuit["history"][-1]["median_S"]
    keys = set(found["index.json"]["edges"])
    edges_ok = all(set(f["edges"]) == keys and all(
        math.isfinite(e["D"]) and math.isfinite(e["N"]) for e in f["edges"].values())
        for f in found["edges"].values())
    changed_ok = all(circuit["pairs"][i]["changed"] for i in found["edges"])
    input_ok = all(f"entrée@modifiés{ARROW}décision" in f["edges"] for f in found["edges"].values())
    if circuit["specificity_defined"]:
        specificity_ok = all(circuit["pairs"][i]["p_value"] is not None for i in circuit["pairs"])
    else:
        specificity_ok = all(circuit["pairs"][i]["p_value"] is None for i in circuit["pairs"])
    return {
        "exactitude (verify.py)": all(verify.values()),
        "circuit choisi sur la sélection et suffisance médiane au seuil, ou univers entier":
            circuit["chosen_on"] == "selection" and (
                med_s >= hy.SUFFICIENCY_TARGET or len(circuit["circuit"]) == 216),
        "la suffisance recomputée égale celle de la recherche": med_s == last,
        "spécificité mesurée, ou indéfinie parce que le circuit dépasse la moitié des unités":
            specificity_ok,
        "D et N finis pour chaque arête de la règle, sur chaque paire": edges_ok and len(rows) == len(keys),
        "tokens modifiés calculés, et arête de l'entrée modifiée vers la décision": changed_ok and input_ok,
        "graphe JSON et lecture humaine écrits":
            (OUTPUT / "graph.json").exists() and (OUTPUT / "graph.md").exists(),
        "prédictions P1 à P4 évaluées":
            [p["id"] for p in hy.PREDICTIONS] == [r["id"] for r in predictions] and all(
                "holds" in r for r in predictions),
    }


def main() -> int:
    found, missing = load()
    if missing:
        print("Résultats manquants : " + ", ".join(missing), file=sys.stderr)
        return 1
    # Les prédictions d'abord : si une arête leur manque, l'exception dit laquelle.
    predictions = []
    for pred in hy.PREDICTIONS:
        result = evaluate(pred, found)
        result["id"] = pred["id"]
        predictions.append(result)
        print(f"{pred['id']} : {'confirmée' if result['holds'] else 'réfutée'}")
    rows = edge_rows(found)
    write_graph(found, rows)
    # Le critère « fichiers écrits » se juge après l'écriture.
    criteria = criteria_of(found, rows, predictions)
    write_validation(found, predictions, criteria)
    for name, ok in criteria.items():
        print(f"[{'OK' if ok else 'ÉCHEC'}] {name}")
    return 0 if all(criteria.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
