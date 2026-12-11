"""Étape 3 — synthèse de la validation causale (tâche 3.6 du plan).

Lit, sans recharger le modèle, tous les résultats bruts de l'étape :
- `outputs/verify_report.json` (verify.py) ;
- `outputs/effects/<id>.json` (effects.py) ;
- `outputs/conductance/<id>.json` (conductance.py) ;
- `outputs/circuits.json` (circuits.py).
S'il en manque un, le script s'arrête avec le code de sortie 1, en listant ce qui manque.

Il produit :
- les prédictions P1 à P4 de l'étape 2, confirmées ou réfutées, sur chaque jeu ;
- le traçage du flux résiduel par rôle et la localisation contrefactuelle, comparée à la
  localisation attributionnelle (conductance) ;
- la comparaison entre attribution et intervention (accord des signes, corrélation de rang) ;
- les classements des composants, des unités et des têtes ;
- les mesures des ensembles H2 et H3 ;
- l'état des critères de sortie de l'étape.

Écrit `outputs/validation.md` (lisible) et `outputs/validation.json` (pour l'étape 4).

Lancement, depuis la racine du projet, après les quatre autres scripts : `uv run step_3/report.py`
"""

# json : lecture des résultats, écriture de la synthèse.
import json

# math : racine carrée (corrélation), test de finitude ; sys : code de sortie.
import math
import sys

# Path : chemins des fichiers ; median : médiane d'une liste.
from pathlib import Path
from statistics import median

# Les jeux de paires et les hypothèses (données), et les rôles de position.
import hypotheses as hy
from cases import SELECTION, TEST
from interventions import ALL, ROLES

# Dossiers d'entrée et de sortie.
OUTPUT = Path(__file__).parent / "outputs"
SETS = {"selection": SELECTION, "test": TEST}

# Nombre de lignes des classements.
TOP = 20


# --------------------------------------------------------------------------- lecture


def load() -> tuple[dict, list[str]]:
    """Lit tous les résultats bruts. Renvoie (données, liste de ce qui manque)."""
    missing, data = [], {"effects": {}, "conductance": {}}
    for name in ("verify_report.json", "circuits.json"):
        path = OUTPUT / name
        if path.exists():
            data[name.split(".")[0]] = json.loads(path.read_text())
        else:
            missing.append(str(path))
    for kind in ("effects", "conductance"):
        for pairs in SETS.values():
            for p in pairs:
                path = OUTPUT / kind / f"{p['id']}.json"
                if path.exists():
                    data[kind][p["id"]] = json.loads(path.read_text())
                else:
                    missing.append(str(path))
    return data, missing


def complete_effects(e: dict, reference: dict) -> bool:
    """Un fichier d'effets contient-il toutes les mesures attendues, chacune finie ?

    `reference` est le fichier d'effets de la première paire : mêmes unités et mêmes coupes partout.
    """
    length = len(e["roles"])
    units_ok = set(e["units"]) == set(reference["units"]) and all(
        math.isfinite(v["D"]) and math.isfinite(v["N"]) for v in e["units"].values())
    cells_ok = set(e["cells"]) == set(reference["cells"]) and all(
        len(c["D"]) == length and len(c["N"]) == length and all(map(math.isfinite, c["D"] + c["N"]))
        for c in e["cells"].values())
    roles_ok = all(set(r) == set(ROLES) for r in e["cut_roles"].values())
    return units_ok and cells_ok and roles_ok


# --------------------------------------------------------------------------- outils


def ranks(values: list[float]) -> list[float]:
    """Rang de chaque valeur (0 pour la plus petite) ; les ex aequo reçoivent leur rang moyen. (Étape 2.)"""
    order = sorted(range(len(values)), key=values.__getitem__)
    out, i = [0.0] * len(values), 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and values[order[j + 1]] == values[order[i]]:
            j += 1
        for k in range(i, j + 1):
            out[order[k]] = (i + j) / 2
        i = j + 1
    return out


def spearman(x: list[float], y: list[float]) -> float | None:
    """Corrélation de rang de Spearman. None si l'une des listes est constante (corrélation indéfinie)."""
    rx, ry = ranks(x), ranks(y)
    mx, my = sum(rx) / len(rx), sum(ry) / len(ry)
    vx, vy = sum((a - mx) ** 2 for a in rx), sum((b - my) ** 2 for b in ry)
    if vx == 0 or vy == 0:
        return None
    return sum((a - mx) * (b - my) for a, b in zip(rx, ry)) / math.sqrt(vx * vy)


def med(values) -> float | None:
    """Médiane d'une liste, en ignorant les valeurs absentes (None) ; None si rien ne reste."""
    values = [v for v in values if v is not None]
    return median(values) if values else None


def pct(x: float | None) -> str:
    """Une part de Δm en pourcentage arrondi, ou un tiret si absente."""
    return "—" if x is None else f"{100 * x:+.0f} %"


def num(x: float | None, digits: int = 2) -> str:
    """Un nombre arrondi, ou un tiret si absent."""
    return "—" if x is None else f"{x:+.{digits}f}"


def table(header: list[str], rows: list[list[str]]) -> list[str]:
    """Tableau Markdown."""
    return ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)] + ["| " + " | ".join(r) + " |" for r in rows]


def short(cut: str | None) -> str:
    """Nom court d'une coupe du flux résiduel."""
    if cut is None:
        return "—"
    return cut.replace("trunk.final_pre", "sortie du tronc").replace(".resid_pre", " (entrée)")


def cut_index(cut: str | None, cuts: list[str]) -> int | None:
    """Rang d'une coupe dans l'ordre du calcul (0 = embedding), ou None."""
    return None if cut is None else cuts.index(cut)


# --------------------------------------------------------------------------- prédictions


def concerned(pred: dict, effects: list[dict]) -> list[dict]:
    """Paires concernées par une prédiction : toutes, ou celles dont le contexte change."""
    return [e for e in effects if pred["pairs"] == "toutes" or e["pair"]["changes"] == pred["pairs"]]


def evaluate(pred: dict, effects: list[dict]) -> dict:
    """Évalue une prédiction (hypotheses.PREDICTIONS) sur un jeu d'effets. Renvoie valeurs et verdict."""
    chosen = concerned(pred, effects)
    if pred["kind"] == "greater":
        values = {cut: {pred["role"]: median(e["cut_roles"][cut][pred["role"]]["D"] for e in chosen),
                        pred["than"]: median(e["cut_roles"][cut][pred["than"]]["D"] for e in chosen)}
                  for cut in pred["cuts"]}
        holds = all(v[pred["role"]] > v[pred["than"]] for v in values.values())
    elif pred["kind"] == "at_least":
        values = {cut: median(e["cut_roles"][cut][pred["role"]]["D"] for e in chosen) for cut in pred["cuts"]}
        holds = all(v >= pred["threshold"] for v in values.values())
    elif pred["kind"] == "top_head":
        # Têtes du composant, d'après les noms d'unités présents (ex. "trunk.10.attn.h6@marqueurs").
        prefix, suffix = f"{pred['component']}.h", f"@{pred['role']}"
        names = [n for n in chosen[0]["units"] if n.startswith(prefix) and n.endswith(suffix)]
        values = {n: median(e["units"][n]["D"] for e in chosen) for n in names}
        best = max(values, key=values.get)
        holds = best == f"{prefix}{pred['head']}{suffix}"
        values = {"meilleure": best, "médianes": values}
    else:
        raise ValueError(f"type de prédiction inconnu : {pred['kind']}")
    return {"pairs": len(chosen), "values": values, "holds": holds}


# --------------------------------------------------------------------------- localisation


def first_cut(values: dict[str, float], cuts: list[str], test) -> str | None:
    """Première coupe, dans l'ordre du calcul, dont la valeur satisfait `test`."""
    return next((c for c in cuts if test(values[c])), None)


def localization(e: dict, c: dict, cuts: list[str]) -> dict:
    """Repères contrefactuels (D) et attributionnels (conductance) d'une paire.

    - « quitte » : première coupe où les tokens modifiés seuls portent moins de la moitié de Δm ;
    - « atteint » : première coupe où les marqueurs seuls en portent au moins la moitié.
    """
    out = {}
    for label, source, get in (("intervention", e, lambda cut, r: e["cut_roles"][cut][r]["D"]),
                               ("conductance", c, lambda cut, r: c["cut_roles"][cut][r])):
        changed = {cut: get(cut, "modifiés") for cut in cuts}
        markers = {cut: get(cut, "marqueurs") for cut in cuts}
        out[label] = {"leaves": first_cut(changed, cuts, lambda v: v < hy.HALF),
                      "reaches": first_cut(markers, cuts, lambda v: v >= hy.HALF)}
    return out


# --------------------------------------------------------------------------- attribution contre intervention


def compare(cond: list[float], effect: list[float], delta: float) -> dict:
    """Accord des signes et corrélation de rang entre conductance et effet d'intervention.

    L'accord des signes ne porte que sur les éléments dont les deux valeurs, ramenées en unités de
    métrique (× |Δm|), atteignent le seuil de signification de l'étape 1 : en dessous, le signe
    n'est pas interprétable.
    """
    significant = [i for i in range(len(cond))
                   if abs(cond[i] * delta) >= hy.SIGNIFICANCE and abs(effect[i] * delta) >= hy.SIGNIFICANCE]
    agree = sum(1 for i in significant if (cond[i] > 0) == (effect[i] > 0))
    return {"sign_agreement": agree / len(significant) if significant else None,
            "n_significant": len(significant), "spearman": spearman(cond, effect)}


def top_recall(cond: list[float], effect: list[float], k: int) -> float:
    """Parmi les k éléments de plus grand |effet|, part de ceux qui sont aussi dans les k de plus grande |conductance|."""
    top_effect = set(sorted(range(len(effect)), key=lambda i: -abs(effect[i]))[:k])
    top_cond = set(sorted(range(len(cond)), key=lambda i: -abs(cond[i]))[:k])
    return len(top_effect & top_cond) / k


def groups(e: dict) -> dict[str, list[str]]:
    """Familles d'unités comparées, d'après les noms présents dans les effets."""
    names = list(e["units"])
    heads = [n for n in names if ".attn.h" in n]
    layers = [n for n in names if n not in heads]
    return {
        "unités composant × rôle (216)": [n for n in layers if not n.endswith(f"@{ALL}")],
        "composants entiers (36)": [n for n in layers if n.endswith(f"@{ALL}")],
        "têtes × rôle (576)": [n for n in heads if not n.endswith(f"@{ALL}")],
        "têtes entières (96)": [n for n in heads if n.endswith(f"@{ALL}")],
    }


def attribution_vs_intervention(e: dict, c: dict) -> dict:
    """Comparaisons d'une paire, pour chaque famille d'unités et pour les cases du flux résiduel."""
    delta = e["delta"]
    out = {}
    for family, names in groups(e).items():
        cond = [c["units"][n] for n in names]
        out[family] = {}
        for kind in ("N", "D"):
            effect = [e["units"][n][kind] for n in names]
            out[family][kind] = {**compare(cond, effect, delta), "top10_recall": top_recall(cond, effect, 10)}
    cond = [v for cut in e["cells"] for v in c["cells"][cut]]
    out["cases du flux résiduel"] = {}
    for kind in ("N", "D"):
        effect = [v for cut in e["cells"] for v in e["cells"][cut][kind]]
        out["cases du flux résiduel"][kind] = {**compare(cond, effect, delta), "top10_recall": top_recall(cond, effect, 10)}
    return out


# --------------------------------------------------------------------------- ensembles


def set_summary(per_pair: dict, ids: list[str]) -> dict:
    """Résumé des mesures d'un ensemble sur un jeu de paires."""
    rows = [per_pair[i] for i in ids]
    flips = [r for r in rows if r["flip"]]
    return {
        "pairs": len(rows), "flips": len(flips),
        "median_N": median(r["N"] for r in rows), "median_S": median(r["S"] for r in rows),
        "reproduction_rate": sum(r["reproduces"] for r in flips) / len(flips) if flips else None,
        "inversion_rate": sum(r["inverts"] for r in flips) / len(flips) if flips else None,
        "median_p": median(r["p_value"] for r in rows),
        "p_at_most_0.05": sum(1 for r in rows if r["p_value"] <= 0.05),
        "above_all_random": sum(1 for r in rows if r["p_value"] == 1 / (len(r["random_N"]) + 1)),
        "median_random_N": median(median(r["random_N"]) for r in rows),
        "median_coverage": median(r["coverage"] for r in rows),
    }


# --------------------------------------------------------------------------- rapport


def main() -> int:
    data, missing = load()
    if missing:
        print("Résultats manquants :")
        for m in missing:
            print(f"  {m}")
        return 1
    verify, circuits = data["verify_report"], data["circuits"]
    effects, conductance = data["effects"], data["conductance"]
    ids = {s: [p["id"] for p in pairs] for s, pairs in SETS.items()}
    reference = effects[ids["selection"][0]]
    cuts = list(reference["cells"])
    lines = ["# Étape 3 — validation causale : synthèse", "",
             "Produit par `step_3/report.py` à partir des sorties de `verify.py`, `effects.py`, "
             "`conductance.py` et `circuits.py`. Toutes les parts sont en pourcentage de Δm = m(a) − m(b). "
             "D : débruitage (on calcule sur b et on restaure la valeur de a). "
             "N : bruitage (on calcule sur a et on impose la valeur de b). "
             "Les synthèses sont des médianes sur les paires du jeu.", ""]

    # ---- Jeux de paires.
    lines += ["## Jeux de paires", ""]
    rows = []
    for s in SETS:
        for r in verify["pairs"][s]:
            rows.append([s, r["id"], r["format"], r["changes"], str(r["length"]), num(r["metric_a"]),
                         num(r["metric_b"]), num(r["delta"]), "oui" if r["flip"] else "non"])
    lines += table(["jeu", "paire", "format", "change", "L", "m(a)", "m(b)", "Δm", "inversion"], rows) + [""]

    # ---- Prédictions.
    predictions = {}
    lines += ["## Prédictions de l'étape 2", ""]
    for pred in hy.PREDICTIONS:
        predictions[pred["id"]] = {s: evaluate(pred, [effects[i] for i in ids[s]]) for s in SETS}
        lines += [f"**{pred['id']}.** {pred['text']}", ""]
        rows = []
        for s in SETS:
            res = predictions[pred["id"]][s]
            v = res["values"]
            if pred["kind"] == "greater":
                detail = " ; ".join(f"{short(cut)} : {pred['role']} {pct(x[pred['role']])}, {pred['than']} {pct(x[pred['than']])}"
                                    for cut, x in v.items())
            elif pred["kind"] == "at_least":
                detail = " ; ".join(f"{short(cut)} : {pct(x)}" for cut, x in v.items())
            else:
                ordered = sorted(v["médianes"].items(), key=lambda kv: -kv[1])[:3]
                detail = "trois premières : " + ", ".join(f"{n.split('@')[0]} {pct(x)}" for n, x in ordered)
            rows.append([s, str(res["pairs"]), detail, "confirmée" if res["holds"] else "réfutée"])
        lines += table(["jeu", "paires", "médianes", "verdict"], rows) + [""]

    # ---- Traçage du flux résiduel.
    lines += ["## Traçage du flux résiduel", "",
              "Part de Δm restaurée (D) ou perdue (N) quand on remplace le flux résiduel, à une coupe, aux "
              "seules positions d'un rôle. Médiane sur les paires du jeu.", ""]
    tracing = {}
    for s in SETS:
        tracing[s] = {}
        for kind in ("D", "N"):
            tracing[s][kind] = {cut: {r: median(effects[i]["cut_roles"][cut][r][kind] for i in ids[s]) for r in ROLES}
                                for cut in cuts}
            lines += [f"### {kind}, jeu {s}", ""]
            lines += table(["coupe"] + ROLES, [[short(cut)] + [pct(tracing[s][kind][cut][r]) for r in ROLES]
                                               for cut in cuts]) + [""]

    # ---- Localisation contrefactuelle.
    lines += ["## Localisation contrefactuelle", "",
              "« Quitte » : première coupe où restaurer les seuls tokens modifiés restaure moins de 50 % de Δm "
              "(intervention) ou où ils portent moins de 50 % de la conductance (attribution). « Atteint » : "
              "première coupe où les seuls marqueurs en restaurent (ou en portent) au moins 50 %. La différence "
              "de divergence part donc des tokens modifiés dans la couche qui précède « quitte », et arrive aux "
              "marqueurs dans la couche qui précède « atteint ». Écart : rang de la coupe d'intervention moins "
              "rang de la coupe d'attribution.", ""]
    loc = {}
    rows = []
    for s in SETS:
        for i in ids[s]:
            loc[i] = localization(effects[i], conductance[i], cuts)
            li, lc = loc[i]["intervention"], loc[i]["conductance"]
            gaps = {k: (None if li[k] is None or lc[k] is None else cut_index(li[k], cuts) - cut_index(lc[k], cuts))
                    for k in ("leaves", "reaches")}
            loc[i]["gaps"] = gaps
            rows.append([s, i, short(li["leaves"]), short(lc["leaves"]), str(gaps["leaves"]),
                         short(li["reaches"]), short(lc["reaches"]), str(gaps["reaches"])])
    lines += table(["jeu", "paire", "quitte (interv.)", "quitte (attrib.)", "écart",
                    "atteint (interv.)", "atteint (attrib.)", "écart"], rows) + [""]
    loc_summary = {}
    for s in SETS:
        loc_summary[s] = {}
        for k in ("leaves", "reaches"):
            gaps = [loc[i]["gaps"][k] for i in ids[s]]
            known = [g for g in gaps if g is not None]
            loc_summary[s][k] = {"same_cut": sum(1 for g in known if g == 0), "known": len(known),
                                 "median_gap": med(known),
                                 "intervention": [loc[i]["intervention"][k] for i in ids[s]],
                                 "conductance": [loc[i]["conductance"][k] for i in ids[s]]}
        lines.append(f"- Jeu {s} : « quitte » à la même coupe dans {loc_summary[s]['leaves']['same_cut']} paires sur "
                     f"{loc_summary[s]['leaves']['known']} (écart médian {loc_summary[s]['leaves']['median_gap']}) ; "
                     f"« atteint » à la même coupe dans {loc_summary[s]['reaches']['same_cut']} sur "
                     f"{loc_summary[s]['reaches']['known']} (écart médian {loc_summary[s]['reaches']['median_gap']}).")
    lines.append("")

    # ---- Classements.
    lines += ["## Classements", "", "### Composants entiers", "",
              "Effets du composant remplacé à toutes ses positions, et sa conductance (C). Médianes."]
    lines.append("")
    comp_names = groups(reference)["composants entiers (36)"]
    rows = []
    for n in comp_names:
        row = [n.split("@")[0]]
        for s in SETS:
            row += [pct(median(effects[i]["units"][n]["N"] for i in ids[s])),
                    pct(median(effects[i]["units"][n]["D"] for i in ids[s])),
                    pct(median(conductance[i]["units"][n] for i in ids[s]))]
        rows.append(row)
    lines += table(["composant", "N sél.", "D sél.", "C sél.", "N test", "D test", "C test"], rows) + [""]

    lines += [f"### Unités composant × rôle : les {TOP} premières du classement de H3", "",
              "Classement fait sur le jeu de sélection (N médian décroissant, puis D médian)."]
    lines.append("")
    rows = []
    for rank, r in enumerate(circuits["ranking"][:TOP], start=1):
        n = r["unit"]
        rows.append([str(rank), n, pct(r["median_N"]), pct(r["median_D"]),
                     pct(median(effects[i]["units"][n]["N"] for i in ids["test"])),
                     pct(median(effects[i]["units"][n]["D"] for i in ids["test"])),
                     pct(median(conductance[i]["units"][n] for i in ids["selection"]))])
    lines += table(["rang", "unité", "N sél.", "D sél.", "N test", "D test", "C sél."], rows) + [""]

    lines += [f"### Têtes entières : les {TOP} premières par N médian sur la sélection", ""]
    head_names = groups(reference)["têtes entières (96)"]
    head_rank = sorted(head_names, key=lambda n: -median(effects[i]["units"][n]["N"] for i in ids["selection"]))
    rows = []
    for n in head_rank[:TOP]:
        row = [n.split("@")[0]]
        for s in SETS:
            row += [pct(median(effects[i]["units"][n]["N"] for i in ids[s])),
                    pct(median(effects[i]["units"][n]["D"] for i in ids[s]))]
        row.append(pct(median(effects[i]["units"][n.replace(f"@{ALL}", "@marqueurs")]["D"] for i in ids["selection"])))
        rows.append(row)
    lines += table(["tête", "N sél.", "D sél.", "N test", "D test", "D aux marqueurs sél."], rows) + [""]

    # ---- Attribution contre intervention.
    lines += ["## Attribution contre intervention", "",
              "Pour chaque paire, on compare la conductance (part de Δm) à l'effet N ou D des mêmes objets : accord "
              "des signes (sur les éléments dont les deux valeurs dépassent 1e-4 en unités de métrique), corrélation "
              "de rang de Spearman, et rappel des 10 premiers (part des 10 plus grands |effets| qui sont aussi parmi "
              "les 10 plus grandes |conductances|). Médianes sur les paires.", ""]
    comparisons = {i: attribution_vs_intervention(effects[i], conductance[i]) for s in SETS for i in ids[s]}
    comp_summary = {}
    rows = []
    for family in comparisons[ids["selection"][0]]:
        for kind in ("N", "D"):
            for s in SETS:
                values = [comparisons[i][family][kind] for i in ids[s]]
                summary = {key: med(v[key] for v in values) for key in ("sign_agreement", "spearman", "top10_recall")}
                comp_summary.setdefault(family, {}).setdefault(kind, {})[s] = summary
                rows.append([family, kind, s, pct(summary["sign_agreement"]).lstrip("+"),
                             num(summary["spearman"]), pct(summary["top10_recall"]).lstrip("+")])
    lines += table(["objets", "effet", "jeu", "accord des signes", "Spearman", "rappel des 10 premiers"], rows) + [""]

    # ---- Ensembles H2 et H3.
    lines += ["## Ensembles H2 et H3", ""]
    h3_size = circuits["H3_rule"]["size"]
    lines += [f"H3 compte {h3_size} unités : le plus court début du classement dont la suffisance médiane sur la "
              f"sélection atteint {pct(circuits['H3_rule']['target']).lstrip('+')}.", ""]
    set_results = {}
    rows = []
    for label in ("H2", "H3"):
        per_pair = circuits["hypotheses"][label]["pairs"]
        set_results[label] = {s: set_summary(per_pair, ids[s]) for s in SETS}
        for s in SETS:
            x = set_results[label][s]
            rows.append([label, str(len(circuits["hypotheses"][label]["units"])), s, pct(x["median_N"]),
                         pct(x["median_S"]), f"{x['reproduction_rate']:.0%}" if x["reproduction_rate"] is not None else "—",
                         f"{x['inversion_rate']:.0%}" if x["inversion_rate"] is not None else "—",
                         f"{x['median_p']:.3f}", f"{x['p_at_most_0.05']}/{x['pairs']}",
                         pct(x["median_random_N"]), f"{x['median_coverage']:.1%}"])
    lines += table(["ensemble", "unités", "jeu", "N", "S", "reproduction", "inversion", "p médiane",
                    "p ≤ 0,05", "N aléatoire", "part du modèle"], rows) + [""]
    lines += ["Reproduction et inversion : sur les paires à inversion. « N aléatoire » : médiane, sur les paires, de "
              "la médiane des nécessités des 100 ensembles aléatoires de même taille.", ""]
    for label in ("H2", "H3"):
        lines += [f"### {label}, paire par paire", ""]
        per_pair = circuits["hypotheses"][label]["pairs"]
        rows = [[per_pair[i]["set"], i, "oui" if per_pair[i]["flip"] else "non", pct(per_pair[i]["N"]),
                 pct(per_pair[i]["S"]), "oui" if per_pair[i]["reproduces"] else "non",
                 "oui" if per_pair[i]["inverts"] else "non", f"{per_pair[i]['p_value']:.3f}",
                 f"{per_pair[i]['coverage']:.1%}"] for s in SETS for i in ids[s]]
        lines += table(["jeu", "paire", "inversion", "N", "S", "reproduit", "inverse", "p", "part"], rows) + [""]
    lines += ["### Unités de H3", ""]
    lines += [", ".join(f"`{n}`" for n in circuits["hypotheses"]["H3"]["units"]), ""]
    lines += ["### Courbes N(k) et S(k)", "", "Médianes sur les paires, pour les k premières unités du classement.", ""]
    ks = sorted({k for k in (1, 2, 4, 8, 16, 32, 64, 128, len(circuits["ranking"]), h3_size)})
    rows = [[str(k)] + [pct(circuits["median_curves"][s][key][k - 1]) for s in SETS for key in ("N", "S")] for k in ks]
    lines += table(["k", "N sél.", "S sél.", "N test", "S test"], rows) + [""]

    # ---- Critères de sortie.
    vc = verify["criteria"]
    all_ids = ids["selection"] + ids["test"]
    criteria = {
        "1. jeu de test (taille, inversions, JSON, question seule)":
            vc["jeu de test : ≥ 12 paires alignées, ≥ 8 inversions, ≥ 1 JSON, ≥ 1 question seule"],
        "2. boucle recopiée = API au bit près": vc["boucle recopiée = API au bit près (sans hook et avec lecture)"],
        "3. interventions exactes (identité, coupes complètes, univers)":
            vc["intervention par la valeur courante exacte, pour chaque point"]
            and vc["intervention sur chaque coupe complète exacte, dans les deux directions"]
            and vc["intervention sur l'univers entier exacte, dans les deux directions"],
        "4. D et N mesurés partout": all(complete_effects(effects[i], reference) for i in all_ids),
        "5. conductance complète à 1 % et comparée": all(conductance[i]["complete"] for i in all_ids)
            and all(i in comparisons for i in all_ids),
        "6. H2 et H3 mesurés sur les deux jeux": all(i in circuits["hypotheses"][h]["pairs"]
                                                     for h in ("H2", "H3") for i in all_ids),
        "7. prédictions et localisation évaluées": all(p in predictions for p in ("P1", "P2", "P3", "P4"))
            and all(i in loc for i in all_ids),
    }
    lines += ["## Critères de sortie", ""]
    lines += [f"- [{'x' if ok else ' '}] {name}" for name, ok in criteria.items()]
    lines += ["- Critère 8 (chaque script passe de bout en bout) : ce rapport n'est écrit que si tous les résultats "
              "existent ; voir `step_3/README.md` pour les exécutions.", ""]

    (OUTPUT / "validation.md").write_text("\n".join(lines))
    (OUTPUT / "validation.json").write_text(json.dumps({
        "predictions": predictions, "tracing": tracing, "localization": loc, "localization_summary": loc_summary,
        "attribution_vs_intervention": comp_summary, "sets": set_results,
        "H3": {"size": h3_size, "units": circuits["hypotheses"]["H3"]["units"]},
        "H2": {"units": circuits["hypotheses"]["H2"]["units"]}, "criteria": criteria,
    }, indent=2, ensure_ascii=False))
    for name, ok in criteria.items():
        print(f"[{'OK' if ok else 'ÉCHEC'}] {name}")
    for p, res in predictions.items():
        print(f"{p} : " + ", ".join(f"{s} {'confirmée' if r['holds'] else 'réfutée'}" for s, r in res.items()))
    print(f"Synthèse : {OUTPUT / 'validation.md'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
