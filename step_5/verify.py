"""Étape 5 — contrôle des justifications (tâche 5.2).

Relit les mesures de l'étape 4 et les textes produits par explain.py.
Échoue si un nombre cité n'est pas celui du fichier, si une phrase obligatoire manque,
ou si une tête de l'attention 10 est nommée.

Lancement, depuis la racine : `uv run step_5/verify.py`.
"""

# json : lecture. math : pas utilisé, l'égalité des nombres est exacte. sys : code de sortie.
import json
import sys

# Path : fichiers du code, pour vérifier qu'aucun ne charge un modèle.
from pathlib import Path

# Les textes, les formulations, et le classement relu ici plutôt que repris d'explain.py.
import claims as cl
from cases import SELECTION, TEST

# Même emplacement que explain.py. On ne l'importe pas : le contrôle relit les fichiers.
STEP4 = Path(__file__).parent.parent / "step_4" / "outputs"
OUTPUT = Path(__file__).parent / "outputs"
CODE = Path(__file__).parent

# Phrases dont le texte est fixé, et celles qui portent les mesures.
FIXED = {"principe": cl.PRINCIPLE, "limite": cl.LIMIT, "non_mesure": cl.NOT_MEASURED}
ALWAYS = ["comparaison", "principe", "score", "tokens", "necessite", "part", "suffisance", "specificite", "limite"]


def fr_num(value: float) -> str:
    """Même écriture qu'explain.py : une décimale, signe, virgule."""
    return f"{value:+.1f}".replace(".", ",")


def fr_pct(value: float) -> str:
    """Même écriture qu'explain.py : part signée, une décimale."""
    return f"{100 * value:+.1f}".replace(".", ",") + " %"


def fr_part(value: float) -> str:
    """Même écriture qu'explain.py : part du modèle, sans signe."""
    return f"{100 * value:.1f}".replace(".", ",") + " %"


def fr_p(value: float) -> str:
    """Même écriture qu'explain.py : p-valeur, trois décimales."""
    return f"{value:.3f}".replace(".", ",")


def visible(token: str) -> str:
    """Même règle d'affichage : le préfixe Ġ devient absent, le reste est le mot."""
    if token.startswith("Ġ"):
        return token[1:]
    return token


def show_state(state) -> str:
    """Même affichage du contexte."""
    if isinstance(state, str):
        return state
    return json.dumps(state, ensure_ascii=False)


def formatted(source: dict) -> str | None:
    """Le morceau de texte qui doit apparaître dans la phrase, ou None si la source n'est pas un nombre."""
    if source.get("format") == "num":
        return fr_num(source["value"])
    if source.get("format") == "pct":
        return fr_pct(source["value"])
    if source.get("format") == "part":
        return fr_part(source["value"])
    if source.get("format") == "p":
        return fr_p(source["value"])
    return None


def ranking(edge_row: dict, h3: list[str]) -> list[tuple[str, float, float]]:
    """Le même ordre que explain.py : N, puis D, puis le nom. Recalculé, pas relu dans la justification."""
    ranked = []
    for unit in h3:
        if ".h" in unit:
            raise ValueError(f"H3 contient une tête, ce que les phrases n'ont pas le droit de nommer : {unit}")
        effect = edge_row["edges"][f"{unit}{cl.ARROW}{cl.DECISION}"]
        ranked.append((unit, effect["N"], effect["D"]))
    ranked.sort(key=lambda item: (-item[1], -item[2], item[0]))
    return ranked


def pairs_of(cases: list[dict]) -> dict:
    """Les paires par identifiant."""
    return {pair["id"]: pair for pair in cases}


def check_source(source: dict, pair: dict, data: dict, text: str, failures: list[str]) -> None:
    """Une citation. Le nombre du fichier, son écriture dans la phrase, et l'interdiction des têtes."""
    pair_id = pair["id"]
    kind = source["kind"]
    if kind == "cases":
        expected = pair[source["side"]][source["field"]]
        if source["value"] != expected:
            failures.append(f"{pair_id} : {source['field']} cité {source['value']}, données {expected}")
        shown = show_state(expected) if source["field"] == "state" else expected
        if shown not in text:
            failures.append(f"{pair_id} : « {shown} » absent de la comparaison")
        return
    if kind == "metric":
        expected = data["metrics"][pair_id][source["field"]]
    elif kind == "circuit":
        expected = data["circuit"]["pairs"][pair_id][source["field"]]
    elif kind == "h3":
        expected = data["circuit"]["H3_pairs"][pair_id][source["field"]]
    elif kind == "changed":
        found = [token for token in data["circuit"]["pairs"][pair_id]["changed"]
                 if token["position"] == source["position"]]
        if len(found) != 1:
            failures.append(f"{pair_id} : token modifié introuvable en position {source['position']}")
            return
        expected = found[0][source["field"]]
        if source["value"] != expected:
            failures.append(f"{pair_id} : token {source['field']} cité {source['value']}, mesure {expected}")
        if source["field"] in ("a", "b"):
            if source.get("shown") != visible(expected) or visible(expected) not in text:
                failures.append(f"{pair_id} : le mot affiché pour {expected} n'est pas dans la phrase")
        if source["field"] == "role" and cl.ROLES[expected] not in text:
            failures.append(f"{pair_id} : le rôle {expected} n'est pas traduit dans la phrase")
        return
    elif kind == "size":
        expected = len(data["circuit"]["circuit"] if source["which"] == "circuit" else data["circuit"]["H3"])
        if source["value"] != expected or f"{expected} composants" not in text:
            failures.append(f"{pair_id} : taille {source['which']} citée {source['value']}, mesure {expected}")
        return
    elif kind == "target":
        expected = data["circuit"]["target"]
        if source["value"] != expected:
            failures.append(f"{pair_id} : seuil cité {source['value']}, mesure {expected}")
        return
    elif kind == "band":
        expected = cl.band_of(data["circuit"]["pairs"][pair_id]["S"], data["circuit"]["target"])
        if source["value"] != expected or cl.BANDS[expected] not in text:
            failures.append(f"{pair_id} : formulation {source['value']}, attendue {expected}")
        share = data["circuit"]["pairs"][pair_id]["S"]
        if share > 1 and cl.OVERSHOOT not in text:
            failures.append(f"{pair_id} : la part dépasse 1 et la phrase ne le dit pas")
        if share <= 1 and cl.OVERSHOOT in text:
            failures.append(f"{pair_id} : la phrase dit que la part dépasse 1, elle vaut {share}")
        return
    elif kind == "specificity_defined":
        if source["value"] != data["circuit"]["specificity_defined"]:
            failures.append(f"{pair_id} : spécificité citée {source['value']}")
        if data["circuit"]["specificity_defined"]:
            if "a été faite" not in text:
                failures.append(f"{pair_id} : la spécificité est définie et la phrase ne le dit pas")
        elif "il n'en reste pas assez en dehors" not in text:
            failures.append(f"{pair_id} : la spécificité est indéfinie et la phrase ne le dit pas")
        return
    elif kind == "random_count":
        p_value = data["circuit"]["H3_pairs"][pair_id]["p_value"]
        expected = int(round(p_value * 101 - 1))
        told = "Aucun des 100 groupes" if expected == 0 else f"{expected} font"
        if source["value"] != expected or told not in text:
            failures.append(f"{pair_id} : {source['value']} groupes cités, calcul {expected}")
        return
    elif kind == "direct":
        ranked = ranking(data["edges"][pair_id], data["circuit"]["H3"])
        unit, effect_n, effect_d = ranked[source["rank"] - 1]
        expected = effect_n if source["field"] == "N" else effect_d
        if source["unit"] != unit or source["value"] != expected:
            failures.append(
                f"{pair_id} : écriture directe rang {source['rank']} citée {source['unit']} {source['value']}, "
                f"calcul {unit} {expected}")
        if ".h" in source["unit"] or cl.FORBIDDEN_FRAGMENT in text:
            failures.append(f"{pair_id} : une tête est nommée")
        return
    elif kind == "edge":
        unit = source["unit"]
        key = f"{unit}{cl.ARROW}{cl.DECISION}"
        if ".h" in unit or unit not in data["circuit"]["H3"] or key not in data["edges"][pair_id]["edges"]:
            failures.append(f"{pair_id} : arête non autorisée {key}")
        return
    elif kind == "edges_absent":
        path = STEP4 / "edges" / f"{pair_id}.json"
        if path.exists():
            failures.append(f"{pair_id} : la phrase dit le trajet non mesuré, le fichier existe")
        return
    elif kind == "definition":
        return
    else:
        failures.append(f"{pair_id} : citation de type inconnu {kind}")
        return
    if source["value"] != expected:
        failures.append(f"{pair_id} : {kind}.{source['field']} cité {source['value']}, mesure {expected}")
    shown = formatted(source)
    if shown is not None and shown not in text:
        failures.append(f"{pair_id} : « {shown} » absent de la phrase")


def check_pair(item: dict, pair: dict, data: dict, failures: list[str]) -> None:
    """Le squelette d'une paire, puis chacune de ses citations."""
    pair_id = pair["id"]
    by_id = {row["id"]: row for row in item["sentences"]}
    for name in ALWAYS:
        if name not in by_id:
            failures.append(f"{pair_id} : phrase {name} absente")
    has_edge = pair_id in data["edges"]
    if has_edge and "ecriture" not in by_id:
        failures.append(f"{pair_id} : écriture directe absente alors que les arêtes sont mesurées")
    if not has_edge and "non_mesure" not in by_id:
        failures.append(f"{pair_id} : la phrase « non mesuré » manque")
    if has_edge and "non_mesure" in by_id:
        failures.append(f"{pair_id} : la phrase « non mesuré » est présente alors que les arêtes existent")
    record = data["circuit"]["pairs"][pair_id]
    necessity = by_id.get("necessite", {}).get("text", "")
    if record["inverts"] and "a le signe du second texte" not in necessity:
        failures.append(f"{pair_id} : l'inversion n'est pas dite")
    if not record["inverts"] and "n'a pas le signe du second texte" not in necessity:
        failures.append(f"{pair_id} : l'absence d'inversion n'est pas dite")
    for row in item["sentences"]:
        if cl.FORBIDDEN_FRAGMENT in row["text"]:
            failures.append(f"{pair_id} : {cl.FORBIDDEN_FRAGMENT} apparaît dans {row['id']}")
        if row["id"] in FIXED and row["text"] != FIXED[row["id"]]:
            failures.append(f"{pair_id} : la phrase {row['id']} a été modifiée")
        if cl.NOT_SMALL not in by_id.get("part", {}).get("text", ""):
            failures.append(f"{pair_id} : la phrase ne dit pas que l'ensemble n'est pas un petit mécanisme")
        for source in row["sources"]:
            check_source(source, pair, data, row["text"], failures)


def check_code(failures: list[str]) -> None:
    """Les fichiers qui écrivent la justification ne chargent ni le modèle analysé ni un modèle de langue.

    verify.py n'est pas relu : il contient la liste de ces interdits, et il ne rédige pas les phrases.
    """
    for name in ("explain.py", "claims.py", "cases.py"):
        text = (CODE / name).read_text()
        for banned in ("import torch", "from torch", "import transformers", "openai", "anthropic"):
            if banned in text:
                failures.append(f"{name} contient « {banned} »")


def main() -> int:
    path = OUTPUT / "explanations.json"
    if not path.exists():
        print("explanations.json manque : lancer explain.py d'abord.", file=sys.stderr)
        return 1
    payload = json.loads(path.read_text())
    circuit = json.loads((STEP4 / "circuit.json").read_text())
    verify = json.loads((STEP4 / "verify_report.json").read_text())
    metrics = {row["id"]: row for row in verify["pairs"]["selection"] + verify["pairs"]["test"]}
    edges = {}
    for edge_path in (STEP4 / "edges").glob("*.json"):
        if edge_path.name == "index.json":
            continue
        row = json.loads(edge_path.read_text())
        edges[row["pair"]] = row
    data = {"circuit": circuit, "metrics": metrics, "edges": edges}
    known = pairs_of(SELECTION + TEST)
    found = {item["pair"]: item for item in payload["explanations"]}
    failures = []
    if set(found) != set(known):
        failures.append(f"paires : justificatif {sorted(found)}, données {sorted(known)}")
    for pair in SELECTION + TEST:
        item = found.get(pair["id"])
        if item is None:
            continue
        if item["set"] != ("selection" if pair in SELECTION else "test"):
            failures.append(f"{pair['id']} : jeu {item['set']}")
        check_pair(item, pair, data, failures)
        written = OUTPUT / f"{pair['id']}.md"
        if not written.exists() or item["sentences"][0]["text"] not in written.read_text():
            failures.append(f"{pair['id']} : le fichier markdown ne reprend pas la première phrase")
    # Le résumé ne peut dire « chaque fois » que si le recalcul le confirme.
    winners = {}
    for pair_id, edge_row in edges.items():
        winners[pair_id] = ranking(edge_row, circuit["H3"])[0][0]
    # L'introduction est le texte avant la première paire. Le fichier commence par un titre.
    summary = (OUTPUT / "explanations.md").read_text().split("\n# ")[0]
    same = len(set(winners.values())) == 1
    if same and winners and next(iter(set(winners.values()))) not in summary:
        failures.append("le résumé ne nomme pas le composant en tête sur toutes les paires mesurées")
    if not same and "n'est pas le même composant" not in summary:
        failures.append("le résumé dit un gagnant unique alors que le calcul en trouve plusieurs")
    check_code(failures)
    criteria = {
        "une justification par paire": set(found) == set(known),
        "chaque nombre cité est celui du fichier": not any("cité" in item or "absent" in item for item in failures),
        "le squelette est complet": not any("absente" in item or "manque" in item for item in failures),
        "aucune tête de l'attention 10": not any("tête" in item or cl.FORBIDDEN_FRAGMENT in item for item in failures),
        "aucun modèle n'est chargé": not any("contient" in item for item in failures),
    }
    report = {"failures": failures, "criteria": criteria, "direct_winners": winners}
    (OUTPUT / "validation.json").write_text(json.dumps(report, ensure_ascii=False, indent=2))
    lines = ["# Étape 5 — validation", ""]
    for name, ok in criteria.items():
        lines.append(f"- [{'x' if ok else ' '}] {name}")
    if failures:
        lines += ["", "## Écarts", ""]
        for item in failures:
            lines.append(f"- {item}")
    (OUTPUT / "validation.md").write_text("\n".join(lines) + "\n")
    for item in failures:
        print(item, file=sys.stderr)
    print(f"{len(failures)} écarts. Rapport : {OUTPUT / 'validation.md'}")
    return 1 if failures or not all(criteria.values()) else 0


if __name__ == "__main__":
    sys.exit(main())
