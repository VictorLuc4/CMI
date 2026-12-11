"""Étape 9, tâche 9.5 — graphes, compléments de justification, comparaison, prédictions, critères.

Lit les sorties de verify.py, measure.py et replay.py, et les justifications de l'étape 8 ; ne
charge aucun modèle.
- **Graphe d'une décision** : la phrase citée, les unités du circuit et la décision. Chaque nœud
  porte le D et le N de l'unité seule ; chaque arête, ceux de l'intervention de chemin.
- **Complément de justification** : la justification par phrase de l'étape 8, telle quelle, suivie
  d'une section « Par où passe l'effet de la phrase citée ». Chaque nombre de cette section est
  retrouvé dans les mesures de la décision.
- **Comparaison** : effets par unité des décisions fiables et non fiables.
- **Prédictions** P1 à P5 et critères de sortie.

Sorties, dans step_9/outputs/ : graphs/<id>.json, graphs/<id>.md, justifications/<id>.md,
report.json, report.md. Le script échoue si un résultat manque ou si un critère n'est pas tenu.
Lancement : uv run step_9/report.py
"""

# json : lire les mesures ; math : finitude ; re : extraire les nombres ; statistics : médianes ;
# itertools.combinations : les paires de circuits (P4).
import json
import math
import re
import statistics
from itertools import combinations
from pathlib import Path

# Seuils et prédictions, et lecture des justifications de l'étape 8. Aucun modèle n'est chargé.
import claims
import source

# Dossiers de l'étape et des sorties.
HERE = Path(__file__).parent
OUT = HERE / "outputs"

# Intitulé de la section ajoutée à la justification de l'étape 8.
SECTION = "Par où passe l'effet de la phrase citée"

# Nom du nœud d'entrée et de la décision dans les arêtes (ceux de paths.py, recopiés comme données).
SOURCE = "entrée@citée"
DECISION = "décision"

# Expression d'un nombre tel que l'écrivent les formateurs ci-dessous (ex. +1,23 ; 97,7 ; 3,2e-04).
NUMBER = re.compile(r"[+-]?\d+(?:,\d+)?(?:e[+-]\d+)?")

# Sortes de composants et rôles de position, en clair.
KIND_FR = {"attn": "l'attention", "conv": "la convolution", "mlp": "le MLP"}
ROLE_FR = {"citée": "sur la phrase citée", "contexte": "sur les autres phrases", "question": "sur la question",
           "options": "sur le texte des options", "marqueurs": "aux marqueurs", "délimiteurs": "aux délimiteurs"}


# --------------------------------------------------------------------------- formatage


def fr_score(x: float) -> str:
    """Un score, signé, à la française : +1,23 ; sous 0,01, en notation scientifique."""
    text = f"{x:+.2f}" if abs(x) >= 0.01 else f"{x:+.1e}"
    return text.replace(".", ",")


def fr_pct(p: float) -> str:
    """Une part en pourcentage, une décimale : 0,977 -> « 97,7 % »."""
    return f"{100 * p:.1f}".replace(".", ",") + " %"


def fr_p(p: float) -> str:
    """Une valeur p, trois décimales."""
    return f"{p:.3f}".replace(".", ",")


def unit_fr(name: str) -> str:
    """Une unité en clair : « trunk.8.attn@marqueurs » -> « l'attention de la couche 8 du tronc, aux marqueurs »."""
    component, role = name.split("@")
    part, layer, kind = component.split(".")
    where = "du tronc" if part == "trunk" else "de la tête de décision"
    return f"{KIND_FR[kind]} de la couche {layer} {where}, {ROLE_FR[role]}"


def layer_of(name: str) -> str:
    """Le numéro de couche écrit dans le nom d'une unité (permis dans le contrôle des nombres)."""
    return name.split("@")[0].split(".")[1]


# --------------------------------------------------------------------------- graphe


def graph_of(r: dict) -> dict:
    """Le graphe d'une décision : nœuds (avec l'effet de l'unité seule) et arêtes (avec leur effet)."""
    nodes = [{"id": SOURCE, "kind": "input", "positions": r["entry"]["positions"]}]
    nodes += [{"id": u, "kind": "component", "D": r["unit_effects"][u]["D"], "N": r["unit_effects"][u]["N"]}
              for u in r["circuit"]]
    nodes.append({"id": DECISION, "kind": "decision", "metric_x": r["metric_x"], "metric_masked": r["metric_masked"]})
    edges = [{"sender": e["sender"], "receiver": e["receiver"], "D": e["D"], "N": e["N"]} for e in r["edges"]]
    return {"id": r["id"], "delta": r["delta"], "nodes": nodes, "edges": edges}


def graph_md(r: dict, g: dict) -> str:
    """Lecture humaine du graphe : unités du circuit, lecteurs de la phrase, écritures directes, arêtes fortes."""
    lines = [f"# Graphe — {r['id']}", "",
             f"Phrase citée : « {r['cited']['text']} »", "",
             f"Δm = m(x) − m(x') = {fr_score(r['metric_x'])} − ({fr_score(r['metric_masked'])}) = {fr_score(r['delta'])}. "
             "Les effets sont en part de Δm.", "",
             f"## Unités du circuit ({len(r['circuit'])}), dans l'ordre de la recherche", ""]
    lines += [f"- `{u}` : seule, D {fr_pct(r['unit_effects'][u]['D'])}, N {fr_pct(r['unit_effects'][u]['N'])}"
              for u in r["circuit"]]
    for title, chosen in (("Arêtes depuis la phrase citée", [e for e in g["edges"] if e["sender"] == SOURCE]),
                          ("Écritures directes vers la décision", [e for e in g["edges"] if e["receiver"] == DECISION]),
                          ("Arêtes entre unités, les dix plus fortes par |N|",
                           sorted([e for e in g["edges"] if e["sender"] != SOURCE and e["receiver"] != DECISION],
                                  key=lambda e: -abs(e["N"]))[:10])):
        lines += ["", f"## {title}", ""]
        lines += [f"- `{e['sender']}` → `{e['receiver']}` : D {fr_pct(e['D'])}, N {fr_pct(e['N'])}"
                  for e in sorted(chosen, key=lambda e: -abs(e["N"]))]
    return "\n".join(lines) + "\n"


# --------------------------------------------------------------------------- justification


def section(r: dict) -> str:
    """La section ajoutée à la justification de l'étape 8, pour une décision qui a un circuit."""
    cm = r["circuit_measures"]
    k = cm["size"]
    readers = sorted([e for e in r["edges"] if e["sender"] == SOURCE], key=lambda e: -e["D"])[:claims.TOP_UNITS]
    writers = sorted([e for e in r["edges"] if e["receiver"] == DECISION], key=lambda e: -e["N"])[:claims.TOP_UNITS]
    lines = [f"## {SECTION}", "",
             f"Masquer la phrase citée (remplacer ses jetons par un jeton vide) fait passer le score de "
             f"{fr_score(r['metric_x'])} à {fr_score(r['metric_masked'])}. C'est cet écart, "
             f"{fr_score(r['delta'])}, que l'on suit à travers le calcul du modèle.", "",
             f"- **Circuit.** Si seules {k} unités du modèle (un composant pris à un rôle de position) voient "
             f"la phrase, on retrouve {fr_pct(cm['S'])} de l'écart (suffisance ; la recherche s'arrête à "
             f"{fr_pct(claims.SUFFICIENCY_TARGET)}). Ces unités couvrent {fr_pct(cm['coverage'])} du calcul.",
             f"- **Nécessité.** Priver ces {k} unités de la phrase efface {fr_pct(cm['N'])} de l'écart.",
             f"- **Réponse.** Le circuit seul {'garde' if cm['reproduces'] else 'ne garde pas'} la réponse "
             f"« {r['answer']} ». Neutraliser le circuit {'donne' if cm['inverts'] else 'ne donne pas'} "
             f"la réponse obtenue sans la phrase."]
    if cm["p_value"] is None:
        lines.append(f"- **Spécificité.** Non mesurable : {cm['specificity_reason']}.")
    else:
        beaten = sum(1 for x in cm["random_N"] if x >= cm["N"])
        count = "aucun n'efface" if beaten == 0 else f"{beaten} {'efface' if beaten == 1 else 'effacent'}"
        lines.append(f"- **Spécificité.** Sur {len(cm['random_N'])} ensembles de {k} unités tirés au hasard hors "
                     f"du circuit, {count} au moins autant : p = {fr_p(cm['p_value'])} "
                     f"(seuil {fr_p(claims.P_VALUE)}).")
    lines += ["", "Les unités qui lisent la phrase citée le plus fortement (part de l'écart restaurée quand "
                  "seul ce chemin voit la phrase) :"]
    lines += [f"- `{e['receiver']}`, {unit_fr(e['receiver'])} : {fr_pct(e['D'])}" for e in readers]
    lines += ["", "Les écritures directes vers la décision les plus fortes (part de l'écart perdue quand seule "
                  "cette écriture est privée de la phrase) :"]
    lines += [f"- `{e['sender']}`, {unit_fr(e['sender'])} : {fr_pct(e['N'])}" for e in writers]
    lines += ["", f"Le graphe complet est dans `step_9/outputs/graphs/{r['id']}.md`. Ces mesures portent sur "
                  "cette décision seule."]
    return "\n".join(lines) + "\n"


def floats_of(value) -> list[float]:
    """Tous les nombres d'une structure de mesures (dictionnaires et listes imbriqués)."""
    if isinstance(value, bool):
        return []
    if isinstance(value, (int, float)):
        return [value]
    if isinstance(value, dict):
        return [x for v in value.values() for x in floats_of(v)]
    if isinstance(value, list):
        return [x for v in value for x in floats_of(v)]
    return []


def allowed_numbers(r: dict) -> set[str]:
    """Écritures permises dans la section : chaque mesure de la décision passée par chaque formateur,
    les comptes qui en découlent, les numéros de couche des unités, et les seuils de claims.py."""
    measures = floats_of({key: r[key] for key in ("metric_x", "metric_masked", "delta", "circuit_measures", "edges")})
    allowed = set()
    for x in measures:
        allowed |= {fr_score(x), fr_pct(x).split()[0], fr_p(x), str(x)}
    cm = r["circuit_measures"]
    allowed |= {str(cm["size"]), str(len(cm["random_N"] or [])),
                str(sum(1 for x in (cm["random_N"] or []) if x >= cm["N"]))}
    # La raison d'une spécificité indéfinie, écrite par measure.py, contient ses propres comptes.
    allowed |= set(NUMBER.findall(cm["specificity_reason"] or ""))
    allowed |= {layer_of(u) for u in r["circuit"]}
    allowed |= {fr_pct(claims.SUFFICIENCY_TARGET).split()[0], fr_p(claims.P_VALUE)}
    # Le chemin du fichier de graphe contient le numéro de l'étape.
    allowed |= {"9"}
    return allowed


def cited_numbers(text: str) -> list[str]:
    """Nombres d'un texte, hors textes de l'entrée cités entre guillemets et hors noms d'unités en code."""
    body = re.sub(r"«[^»]*»", "", text)
    body = re.sub(r"`[^`]*`", "", body)
    return NUMBER.findall(body)


# --------------------------------------------------------------------------- synthèse


def jaccard(x: list[str], y: list[str]) -> float:
    """Indice de Jaccard de deux ensembles d'unités : taille de l'intersection sur taille de la réunion."""
    a, b = set(x), set(y)
    return len(a & b) / len(a | b)


def spearman(x: list[float], y: list[float]) -> float:
    """Corrélation de rang de Spearman (sans ex aequo) : corrélation de Pearson des rangs."""
    rank = lambda v: {i: r for r, i in enumerate(sorted(range(len(v)), key=v.__getitem__))}  # noqa: E731
    rx, ry = rank(x), rank(y)
    a, b = [rx[i] for i in range(len(x))], [ry[i] for i in range(len(y))]
    ma, mb = statistics.mean(a), statistics.mean(b)
    cov = sum((p - ma) * (q - mb) for p, q in zip(a, b))
    return cov / math.sqrt(sum((p - ma) ** 2 for p in a) * sum((q - mb) ** 2 for q in b))


def finite(value) -> bool:
    """Tous les nombres d'une structure sont-ils finis ?"""
    return all(math.isfinite(x) for x in floats_of(value))


def main():
    files = {}
    for name in ("verify.json", "manifest.json", "replay.json"):
        path = OUT / name
        if not path.exists():
            raise SystemExit(f"résultat manquant : {path} (lancer d'abord le script qui le produit)")
        files[name] = json.loads(path.read_text())
    verify, manifest, replay = files["verify.json"], files["manifest.json"], files["replay.json"]
    records = []
    for d in manifest["decisions"]:
        path = OUT / "measures" / f"{d['id']}.json"
        if not path.exists():
            raise SystemExit(f"résultat manquant : {path}")
        records.append(json.loads(path.read_text()))
    reliable = [r for r in records if r["reliable"]]
    with_circuit = [r for r in reliable if r.get("circuit")]

    # Graphes et compléments de justification.
    (OUT / "graphs").mkdir(parents=True, exist_ok=True)
    (OUT / "justifications").mkdir(parents=True, exist_ok=True)
    unknown, missing = {}, []
    for r in with_circuit:
        g = graph_of(r)
        (OUT / "graphs" / f"{r['id']}.json").write_text(json.dumps(g, indent=2, ensure_ascii=False))
        (OUT / "graphs" / f"{r['id']}.md").write_text(graph_md(r, g))
        added = section(r)
        text = source.justification(r["id"]).rstrip("\n") + "\n\n" + added
        (OUT / "justifications" / f"{r['id']}.md").write_text(text)
        bad = [n for n in cited_numbers(added) if n not in allowed_numbers(r)]
        if bad:
            unknown[r["id"]] = bad
        if f"## {SECTION}" not in text:
            missing.append(r["id"])

    # Comparaison des effets par unité : unité de plus grand N, et N de l'unité relais.
    top_by_n = {r["id"]: max(r["unit_effects"], key=lambda u: r["unit_effects"][u]["N"]) for r in records}
    relay_n = {r["id"]: r["unit_effects"][claims.RELAY_UNIT]["N"] for r in records}
    top5 = {}
    for r in records:
        for u in sorted(r["unit_effects"], key=lambda u: -r["unit_effects"][u]["N"])[:5]:
            top5.setdefault(u, {"fiables": 0, "autres": 0})["fiables" if r["reliable"] else "autres"] += 1
    comparison = {
        "top_unit_by_N": top_by_n,
        "top_unit_counts": {u: sum(1 for v in top_by_n.values() if v == u) for u in sorted(set(top_by_n.values()))},
        "relay_N_median": {"fiables": statistics.median(relay_n[r["id"]] for r in records if r["reliable"]),
                           "autres": statistics.median(relay_n[r["id"]] for r in records if not r["reliable"])},
        "top5_frequency": dict(sorted(top5.items(), key=lambda kv: -(kv[1]["fiables"] + kv[1]["autres"]))[:15]),
    }

    # Synthèse des circuits.
    circuits = {r["id"]: r["circuit"] for r in with_circuit}
    cms = {r["id"]: r["circuit_measures"] for r in with_circuit}
    domain = {r["id"]: r["domain"] for r in with_circuit}
    pairs = list(combinations(sorted(circuits), 2))
    intra = [jaccard(circuits[a], circuits[b]) for a, b in pairs if domain[a] == domain[b]]
    inter = [jaccard(circuits[a], circuits[b]) for a, b in pairs if domain[a] != domain[b]]
    defined = [cm for cm in cms.values() if cm["p_value"] is not None]
    summary = {
        "decisions": len(records), "reliable": len(reliable), "with_circuit": len(with_circuit),
        "not_analysed": {r["id"]: r.get("circuit_reason") for r in reliable if not r.get("circuit")},
        "sizes": {i: cm["size"] for i, cm in cms.items()},
        "coverages": {i: cm["coverage"] for i, cm in cms.items()},
        "S": {i: cm["S"] for i, cm in cms.items()}, "N": {i: cm["N"] for i, cm in cms.items()},
        "p_values": {i: cm["p_value"] for i, cm in cms.items()},
        "reproduces": sum(cm["reproduces"] for cm in cms.values()),
        "inverts": sum(cm["inverts"] for cm in cms.values()),
        "median_size": statistics.median(cm["size"] for cm in cms.values()) if cms else None,
        "median_coverage": statistics.median(cm["coverage"] for cm in cms.values()) if cms else None,
        "roles_in_circuits": {i: sorted({u.split("@")[1] for u in c}) for i, c in circuits.items()},
        "relay_in": [i for i, c in circuits.items() if claims.RELAY_UNIT in c],
        "jaccard_intra": statistics.median(intra) if intra else None,
        "jaccard_inter": statistics.median(inter) if inter else None,
        "jaccard_pairs": [len(intra), len(inter)],
        "units_in_all_circuits": sorted(set.intersection(*map(set, circuits.values()))) if circuits else [],
        # Observation descriptive, pas une prédiction : la taille du circuit suit-elle |Δm| ?
        "size_vs_abs_delta_spearman": spearman([cms[r["id"]]["size"] for r in with_circuit],
                                               [abs(r["delta"]) for r in with_circuit]) if len(cms) > 2 else None,
        # Unité qui lit le plus la phrase (plus grand D depuis la phrase) et écriture directe la plus forte.
        "top_reader": {r["id"]: max((e for e in r["edges"] if e["sender"] == SOURCE), key=lambda e: e["D"])["receiver"]
                       for r in with_circuit},
        "top_writer": {r["id"]: max((e for e in r["edges"] if e["receiver"] == DECISION), key=lambda e: e["N"])["sender"]
                       for r in with_circuit},
        "search_seconds": {r["id"]: r["search_s"] for r in with_circuit},
        "edges_seconds": {r["id"]: r["edges_s"] for r in with_circuit},
        "edges_count": {r["id"]: len(r["edges"]) for r in with_circuit},
    }
    preds = {
        "P1": {"value": summary["median_coverage"],
               "confirmed": summary["median_coverage"] is not None
                            and summary["median_coverage"] <= claims.COVERAGE_SMALL},
        "P2": {"value": [sum(all(role in roles for role in claims.REQUIRED_ROLES)
                             for roles in summary["roles_in_circuits"].values()), len(circuits)],
               "confirmed": bool(circuits) and all(all(role in roles for role in claims.REQUIRED_ROLES)
                                                   for roles in summary["roles_in_circuits"].values())},
        "P3": {"value": [len(summary["relay_in"]), len(circuits)],
               "confirmed": bool(circuits) and len(summary["relay_in"]) >= claims.RECURRENCE * len(circuits)},
        "P4": {"value": [summary["jaccard_intra"], summary["jaccard_inter"]],
               "confirmed": intra != [] and inter != [] and summary["jaccard_intra"] > summary["jaccard_inter"]},
        "P5": {"value": [sum(cm["p_value"] <= claims.P_VALUE for cm in defined), len(defined)],
               "confirmed": bool(defined) and sum(cm["p_value"] <= claims.P_VALUE for cm in defined)
                            >= claims.SPECIFIC_SHARE * len(defined)},
    }
    for key, p in preds.items():
        p["statement"] = claims.PREDICTIONS[key]

    # Contrôle du code : un seul chargement de modèle, aucune génération, rejeu sans l'étape 8.
    loads, generates = [], []
    for path in sorted(HERE.glob("*.py")):
        if path.name == "report.py":
            continue
        text = path.read_text()
        loads += [path.name for _ in re.finditer(r"from_pretrained\(", text)]
        generates += [path.name for _ in re.finditer(r"\.generate\(|pipeline\(", text)]
    replay_reads_step8 = [n for n in ("replay.py", "circuit.py", "interventions.py", "paths.py", "instrument.py", "elements.py")
                          if re.search(r"^import source|^from source|STEP8_|step_8/outputs", (HERE / n).read_text(), re.M)]
    code = {"from_pretrained_calls": loads, "generate_calls": generates, "replay_reads_step8": replay_reads_step8,
            "ok": loads == ["instrument.py"] and not generates and not replay_reads_step8}

    vs = verify["summary"]
    checks = ["loop_equals_api", "reading_neutral", "step8_equal", "replay_exact", "identity_exact",
              "direct_exact", "universe_exact"]
    params = {name: getattr(claims, name) for name in
              ("SUFFICIENCY_TARGET", "RANDOM_SETS", "SEED", "P_VALUE", "MIN_ABS_DELTA", "SIGNIFICANCE")}
    circuit_keys = {"N", "S", "reproduces", "inverts", "coverage", "size", "p_value", "random_N", "specificity_reason"}
    criteria = {
        "1_exactitude": vs["decisions"] == len(records) and all(vs[k] == len(records) for k in checks),
        # Chaque décision a toutes les unités « composant × rôle », les mêmes pour toutes, et des effets finis.
        "2_effets_par_unite": all(
            set(r["unit_effects"]) == set(records[0]["unit_effects"])
            and len(r["unit_effects"]) == len({u.split("@")[0] for u in r["unit_effects"]}) * len(manifest["roles"])
            and finite(r["unit_effects"]) for r in records),
        "3_circuits_mesures": all((r.get("circuit") and circuit_keys <= set(r["circuit_measures"])
                                   and (r["circuit_measures"]["p_value"] is not None
                                        or r["circuit_measures"]["specificity_reason"]))
                                  or r.get("circuit_reason") for r in reliable),
        "4_aretes_et_graphes": all(r["edges"] and finite(r["edges"]) and (OUT / "graphs" / f"{r['id']}.json").exists()
                                   and (OUT / "graphs" / f"{r['id']}.md").exists() for r in with_circuit),
        "5_justifications_et_nombres": not unknown and not missing,
        "6_rejeu_au_bit_pres": replay["summary"]["identical"] == len(records) == replay["summary"]["decisions"],
        "7_seuils_et_predictions": manifest["parameters"] == params and all(p["value"] is not None for p in preds.values()),
        "8_code": code["ok"],
    }
    result = {"parameters": params, "summary": summary, "comparison": comparison, "predictions": preds,
              "criteria": criteria, "code": code, "unknown_numbers": unknown, "missing_sections": missing}
    (OUT / "report.json").write_text(json.dumps(result, indent=2, ensure_ascii=False))

    # Lecture humaine.
    md = ["# Étape 9 — synthèse", "",
          f"Décisions mesurées : {summary['decisions']} ; fiables : {summary['reliable']} ; avec circuit : "
          f"{summary['with_circuit']} ; non analysées : {summary['not_analysed']}.",
          f"Exactitude : {vs}.", "", "## Circuits", "",
          "| Décision | Domaine | Unités | Part | S | N | p | Reproduit | Inverse | Recherche (s) |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    for r in with_circuit:
        cm = r["circuit_measures"]
        md.append(f"| {r['id']} | {r['domain']} | {cm['size']} | {100 * cm['coverage']:.1f} % | {cm['S']:.3f} | "
                  f"{cm['N']:.3f} | {cm['p_value'] if cm['p_value'] is not None else 'indéfinie'} | "
                  f"{'oui' if cm['reproduces'] else 'non'} | {'oui' if cm['inverts'] else 'non'} | {r['search_s']:.0f} |")
    md += ["", f"Taille médiane : {summary['median_size']} ; part médiane : {summary['median_coverage']} ; "
               f"reproduisent : {summary['reproduces']}/{len(cms)} ; inversent : {summary['inverts']}/{len(cms)}.",
           f"Unités présentes dans tous les circuits : {summary['units_in_all_circuits']}.",
           f"Corrélation de rang entre taille du circuit et |Δm| : {summary['size_vs_abs_delta_spearman']}.",
           f"Lecteur principal de la phrase : {summary['top_reader']}.",
           f"Écriture directe principale : {summary['top_writer']}.",
           f"Jaccard médian intra-domaine {summary['jaccard_intra']} contre inter-domaine {summary['jaccard_inter']} "
           f"(paires {summary['jaccard_pairs']}).", "",
           "## Comparaison des effets par unité (33 décisions)", "",
           f"Unité de plus grand N, comptes : {comparison['top_unit_counts']}.",
           f"N médian de {claims.RELAY_UNIT} : {comparison['relay_N_median']}.",
           f"Unités les plus souvent dans les 5 premières par N : {comparison['top5_frequency']}.", "",
           "## Prédictions", ""]
    md += [f"- {k} ({p['statement']}) : {p['value']} — {'confirmée' if p['confirmed'] else 'réfutée'}."
           for k, p in preds.items()]
    md += ["", "## Critères", ""]
    md += [f"- {k} : {'tenu' if v else 'NON TENU'}" for k, v in criteria.items()]
    (OUT / "report.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))
    if unknown:
        print("nombres introuvables :", unknown)
    if not all(criteria.values()):
        raise SystemExit("au moins un critère n'est pas tenu")


if __name__ == "__main__":
    main()
