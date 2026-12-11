"""Étape 2 — des résultats bruts aux hypothèses (tâches 2.6 et 2.7 du plan).

Lit les résultats bruts écrits par verify.py (`outputs/attributions/<id>.json`), sans recharger le
modèle, et produit :
- pour chaque paire : la carte de flux (où se trouve la différence de décision, coupe après coupe,
  selon le rôle des positions), la lecture de la métrique à travers les couches, le classement des
  composants (couches et têtes), la liste des candidats et l'écart du premier ordre ;
- une synthèse entre paires : quels candidats reviennent, et dans combien de paires.

Écrit `outputs/localization.md` (lisible) et `outputs/hypotheses.json` (pour l'étape 3).

Lancement, depuis la racine du projet, après verify.py : `uv run step_2/localize.py`
"""

# json : lecture des résultats bruts, écriture des hypothèses.
import json

# math : racine carrée (corrélation).
import math

# Path : chemins des fichiers.
from pathlib import Path

# Les paires (données) : seulement pour leur ordre et leur description.
from cases import PAIRS

# Dossiers d'entrée et de sortie.
OUTPUT = Path(__file__).parent / "outputs"
RAW = OUTPUT / "attributions"

# Règle des candidats, fixée avant les résultats (doc/PLAN.md) : |C| ≥ 10 % de |Δm|.
CANDIDATE_SHARE = 0.10

# Seuil de signification de l'étape 1 : aucun effet plus petit n'est interprété (bruit 5,1e-5).
SIGNIFICANCE = 1e-4

# Seuil de lecture des cartes de flux : la coupe à partir de laquelle une part atteint la moitié de Δm.
HALF = 0.5

# Nombre de lignes affichées dans chaque classement.
TOP = 10

# Rôles des positions, dans l'ordre d'affichage.
ROLES = ["modifiés", "contexte", "question", "options", "marqueurs", "délimiteurs"]


def role(row: dict, changed: list[int]) -> str:
    """Rôle d'une position, d'après la structure de la séquence (jamais d'après son contenu)."""
    # Un token modifié entre a et b prime sur le reste (il peut être dans le contexte ou la question).
    if row["position"] in changed:
        return "modifiés"
    # Marqueur <mask> d'une option : c'est là que la tête lit la décision.
    if row["is_marker"]:
        return "marqueurs"
    # Autres tokens spéciaux : début de séquence et délimiteurs de segments.
    if row["is_special"]:
        return "délimiteurs"
    # Tokens ordinaires, selon le segment qui les contient.
    return {"state": "contexte", "question": "question", "option": "options"}[row["segment"]]


def by_role(values: list[float], roles: list[str], delta: float) -> dict[str, float]:
    """Somme d'une conductance par position sur chaque rôle, en part de Δm."""
    return {r: sum(v for v, x in zip(values, roles) if x == r) / delta for r in ROLES}


def flow_cuts(conductance: dict) -> list[str]:
    """Coupes affichées dans la carte de flux, dans l'ordre du calcul.

    Dans le tronc, on n'affiche que l'entrée de chaque couche : la sortie d'une couche est l'entrée
    de la suivante, à la conservation près (mesurée par verify.py). `trunk.0.resid_pre` est l'embedding.
    """
    # Nombre de couches du tronc et de la tête, d'après les clés présentes.
    n_trunk = sum(1 for n in conductance if n.startswith("trunk.") and n.endswith(".resid_pre"))
    n_head = sum(1 for n in conductance if n.startswith("head.") and n.endswith(".resid_pre"))
    cuts = [f"trunk.{i}.resid_pre" for i in range(n_trunk)] + ["trunk.final_pre"]
    for j in range(n_head):
        cuts += [f"head.{j}.resid_pre", f"head.{j}.resid_mid"]
    return cuts + [f"head.{n_head - 1}.resid_post", "head.markers"]


def components(conductance: dict) -> tuple[dict, dict]:
    """Conductance par position de chaque composant : couches (mixers, MLP) et têtes d'attention.

    Renvoie deux dictionnaires {nom du composant: liste par position}, l'un pour les couches,
    l'autre pour les têtes. Le type de chaque mixer du tronc se déduit des clés présentes.
    """
    layers, heads = {}, {}
    n_trunk = sum(1 for n in conductance if n.startswith("trunk.") and n.endswith(".resid_pre"))
    n_head = sum(1 for n in conductance if n.startswith("head.") and n.endswith(".resid_pre"))
    # Nom du point où le mixer écrit dans le flux : `mixer_out` dans le tronc, `attn_out` dans la tête.
    for prefix, count, mixer_point in (("trunk", n_trunk, "mixer_out"), ("head", n_head, "attn_out")):
        for i in range(count):
            p = f"{prefix}.{i}"
            # Une couche d'attention a un point "attn.z" ; sinon, c'est une convolution courte.
            is_attention = f"{p}.attn.z" in conductance
            layers[f"{p}.{'attn' if is_attention else 'conv'}"] = conductance[f"{p}.{mixer_point}"]
            layers[f"{p}.mlp"] = conductance[f"{p}.mlp_out"]
            # Têtes : la conductance (L, têtes) devient une liste par position pour chaque tête.
            if is_attention:
                table = conductance[f"{p}.attn.z#heads"]
                for h in range(len(table[0])):
                    heads[f"{p}.attn.h{h}"] = [row[h] for row in table]
    return layers, heads


def ranks(values: list[float]) -> list[float]:
    """Rang de chaque valeur (0 pour la plus petite) ; les ex aequo reçoivent leur rang moyen."""
    order = sorted(range(len(values)), key=values.__getitem__)
    out, i = [0.0] * len(values), 0
    while i < len(order):
        # Bloc d'ex aequo [i, j].
        j = i
        while j + 1 < len(order) and values[order[j + 1]] == values[order[i]]:
            j += 1
        for k in range(i, j + 1):
            out[order[k]] = (i + j) / 2
        i = j + 1
    return out


def spearman(x: list[float], y: list[float]) -> float:
    """Corrélation de rang de Spearman : corrélation de Pearson entre les rangs de x et de y."""
    rx, ry = ranks(x), ranks(y)
    mx, my = sum(rx) / len(rx), sum(ry) / len(ry)
    cov = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    return cov / math.sqrt(sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry))


def first_order_check(cond: dict[str, float], first: dict[str, float], candidates: list[str]) -> dict:
    """Écart du premier ordre à la conductance, sur un ensemble de composants (totaux).

    - accord des signes, sur les composants dont la conductance dépasse le seuil de signification ;
    - corrélation de rang (valeurs signées) ;
    - rappel des candidats : parmi les K composants de plus grand |premier ordre|, K étant le nombre
      de candidats, combien sont des candidats. Un tirage au hasard de K composants en trouverait en
      moyenne une part K / (nombre de composants) : c'est le rappel de référence.
    """
    names = list(cond)
    significant = [n for n in names if abs(cond[n]) >= SIGNIFICANCE]
    agree = sum(1 for n in significant if (cond[n] > 0) == (first[n] > 0))
    top = sorted(names, key=lambda n: -abs(first[n]))[:len(candidates)]
    return {
        "sign_agreement": agree / len(significant) if significant else None,
        "n_significant": len(significant),
        "spearman": spearman([cond[n] for n in names], [first[n] for n in names]),
        "candidate_recall": len(set(top) & set(candidates)) / len(candidates) if candidates else None,
        "chance_recall": len(candidates) / len(names),
    }


def first_cut_reaching(shares: dict[str, float], order: list[str]) -> str | None:
    """Première coupe, dans l'ordre du calcul, où la part atteint la moitié de Δm."""
    return next((c for c in order if shares[c] >= HALF), None)


def analyse(record: dict) -> dict:
    """Carte de flux, lecture de la métrique, classements, candidats et premier ordre d'une paire."""
    # Différence de métrique le long du chemin (la cible exacte de la complétude).
    delta = record["path"]["delta"]
    changed = record["alignment"]["changed"]
    # Rôle de chaque position (structure identique pour a et b : paire alignée).
    roles = [role(row, changed) for row in record["annotations"]["a"]]
    conductance, first_order = record["conductance"], record["first_order"]
    # Carte de flux : part de Δm par rôle à chaque coupe. Aux coupes rangées par marqueur, tout est
    # porté par les marqueurs.
    flow = {}
    # Position dominante de chaque coupe : celle de plus grande |conductance|, avec sa part de Δm.
    dominant = {}
    for cut in flow_cuts(conductance):
        if cut == "head.markers":
            flow[cut] = {r: (sum(conductance[cut]) / delta if r == "marqueurs" else 0.0) for r in ROLES}
        else:
            flow[cut] = by_role(conductance[cut], roles, delta)
            values = conductance[cut]
            p = max(range(len(values)), key=lambda k: abs(values[k]))
            row = record["annotations"]["a"][p]
            dominant[cut] = {"position": p, "token": row["token"], "option": row["option"],
                             "role": roles[p], "share": values[p] / delta}
    # Lecture de la métrique : écart m(a) - m(b) à chaque état du tronc, en part de Δm de référence.
    lens_a, lens_b = record["sides"]["a"]["lens"], record["sides"]["b"]["lens"]
    lens = {n: (lens_a[n] - lens_b[n]) / record["delta_metric"] for n in lens_a}
    # Composants : totaux (somme sur les positions) en part de Δm, pour la conductance et le premier ordre.
    layers, heads = components(conductance)
    layers_fo, heads_fo = components(first_order)
    share = {n: sum(v) / delta for n, v in {**layers, **heads}.items()}
    share_fo = {n: sum(v) / delta for n, v in {**layers_fo, **heads_fo}.items()}
    # Rôle où chaque composant écrit le plus (en valeur absolue), et sa part.
    where = {}
    for n, v in {**layers, **heads}.items():
        parts = by_role(v, roles, delta)
        top_role = max(parts, key=lambda r: abs(parts[r]))
        where[n] = {"role": top_role, "share": parts[top_role], "by_role": parts}
    # Candidats : |C| ≥ 10 % de |Δm|, couches et têtes, triés par |C| décroissant.
    candidates = sorted((n for n in share if abs(share[n]) >= CANDIDATE_SHARE), key=lambda n: -abs(share[n]))
    # Premier ordre, séparément pour les couches et les têtes (les têtes sont incluses dans les couches).
    layer_names, head_names = list(layers), list(heads)
    fo = {
        "layers": first_order_check({n: share[n] for n in layer_names}, {n: share_fo[n] for n in layer_names},
                                    [c for c in candidates if c in layers]),
        "heads": first_order_check({n: share[n] for n in head_names}, {n: share_fo[n] for n in head_names},
                                   [c for c in candidates if c in heads]),
    }
    # Premier ordre sommé sur des coupes complètes : l'approximation linéaire de Δm faite à partir de
    # cet état. À l'embedding, c'est le modèle entier linéarisé autour de a.
    fo["cut_sums"] = {c: sum(first_order[c]) / delta for c in ("embed", "trunk.final_pre", "head.markers")}
    # Repères de la carte de flux et de la lecture de la métrique.
    trunk_cuts = [c for c in flow if c.startswith("trunk.")]
    landmarks = {
        "markers_half": first_cut_reaching({c: flow[c]["marqueurs"] for c in flow}, list(flow)),
        "changed_below_half": next((c for c in flow if flow[c]["modifiés"] < HALF), None),
        "lens_half": first_cut_reaching(lens, [c for c in trunk_cuts if c in lens]),
    }
    return {"delta": delta, "flow": flow, "dominant": dominant, "lens": lens, "share": share, "share_first_order": share_fo,
            "where": where, "candidates": candidates, "layers": layer_names, "heads": head_names,
            "first_order": fo, "landmarks": landmarks}


def pct(x: float | None) -> str:
    """Une part de Δm, en pourcentage arrondi (ou un tiret si absente)."""
    return "—" if x is None else f"{100 * x:+.0f} %"


def short(cut: str | None) -> str:
    """Nom court d'une coupe, pour les tableaux de synthèse."""
    if cut is None:
        return "—"
    return cut.replace(".resid_pre", " (entrée)").replace(".resid_mid", " (après attn)").replace(
        ".resid_post", " (sortie)").replace("trunk.final_pre", "sortie du tronc")


def pair_section(record: dict, result: dict) -> list[str]:
    """Section Markdown d'une paire."""
    pair = record["pair"]
    lines = [f"## {pair['id']} ({pair['format']}, change : {pair['changes']})", ""]
    # Description des deux entrées et des tokens modifiés.
    for s in ("a", "b"):
        lines.append(f"- {s} : contexte `{json.dumps(pair[s]['state'], ensure_ascii=False)}`, "
                     f"question `{pair[s]['question']}` ; m = {record['sides'][s]['metric']:+.4f}")
    changes = ", ".join(f"{p} : `{record['annotations']['b'][p]['token']}` → `{record['annotations']['a'][p]['token']}`"
                        for p in record["alignment"]["changed"])
    lines += [f"- positions modifiées (b → a) : {changes}",
              f"- Δm = {result['delta']:+.4f} ; inversion de la décision : {'oui' if record['flip'] else 'non'}",
              f"- N = {record['path']['steps']} pas ; complétude {max(record['completeness'].values()):.1e} ; "
              f"têtes {max(record['head_sums'].values()):.1e} ; conservation {max(record['conservation'].values()):.1e} "
              "(écarts maximaux, en part de |Δm|)", ""]
    # Carte de flux et lecture de la métrique.
    lines += ["Carte de flux (part de Δm portée par chaque rôle), position dominante (position, token de a, "
              "part de Δm) et lecture de la métrique (écart m(a) - m(b) lu à cet état, en part de Δm) :", "",
              "| Coupe | " + " | ".join(ROLES) + " | position dominante | lecture |", "|---" * (len(ROLES) + 3) + "|"]
    for cut, parts in result["flow"].items():
        d = result["dominant"].get(cut)
        top = f"{d['position']} `{d['token']}` {pct(d['share'])}" if d else "—"
        lines.append(f"| {cut} | " + " | ".join(pct(parts[r]) for r in ROLES)
                     + f" | {top} | {pct(result['lens'].get(cut))} |")
    lines.append("")
    # Classements.
    for title, names in (("couches", result["layers"]), ("têtes", result["heads"])):
        lines += [f"Classement des {title} (par |C| décroissant) :", "",
                  "| Composant | C / Δm | premier ordre / Δm | rôle principal | part de ce rôle |",
                  "|---|---|---|---|---|"]
        for n in sorted(names, key=lambda n: -abs(result["share"][n]))[:TOP]:
            w = result["where"][n]
            lines.append(f"| {n} | {pct(result['share'][n])} | {pct(result['share_first_order'][n])} | "
                         f"{w['role']} | {pct(w['share'])} |")
        lines.append("")
    # Candidats et premier ordre.
    lines += [f"Candidats (|C| ≥ {CANDIDATE_SHARE:.0%} de |Δm|) : "
              + (", ".join(f"{n} ({pct(result['share'][n])})" for n in result["candidates"]) or "aucun"), ""]
    for level in ("layers", "heads"):
        check = result["first_order"][level]
        lines.append(f"Premier ordre, {'couches' if level == 'layers' else 'têtes'} : accord des signes "
                     f"{pct(check['sign_agreement'])[1:]} sur {check['n_significant']} composants significatifs ; "
                     f"Spearman {check['spearman']:.2f} ; rappel des candidats {pct(check['candidate_recall'])[1:]}")
    sums = result["first_order"]["cut_sums"]
    lines.append("Premier ordre sommé sur une coupe (part de Δm) : "
                 + ", ".join(f"{c} {pct(v)}" for c, v in sums.items()))
    return lines + [""]


def synthesis(records: dict, results: dict) -> tuple[list[str], dict]:
    """Synthèse entre paires : repères, candidats récurrents, premier ordre."""
    ids = list(results)
    flips = [i for i in ids if records[i]["flip"]]
    lines = ["## Synthèse entre paires", "",
             f"{len(ids)} paires analysées, dont {len(flips)} inversent la décision.", ""]
    # Repères de chaque paire, et nombre de candidats (couches / têtes).
    lines += ["### Où la différence atteint les marqueurs", "",
              "| Paire | Δm | inversion | modifiés < 50 % à partir de | marqueurs ≥ 50 % à partir de | "
              "lecture ≥ 50 % à partir de | candidats (couches / têtes) |",
              "|---|---|---|---|---|---|---|"]
    for i in ids:
        lm, r = results[i]["landmarks"], results[i]
        n_layers = len([c for c in r["candidates"] if c in r["layers"]])
        lines.append(f"| {i} | {r['delta']:+.3f} | {'oui' if records[i]['flip'] else 'non'} | "
                     f"{short(lm['changed_below_half'])} | {short(lm['markers_half'])} | {short(lm['lens_half'])} | "
                     f"{n_layers} / {len(r['candidates']) - n_layers} (sur {len(r['layers'])} / {len(r['heads'])}) |")
    lines.append("")
    # Carte de flux médiane : pour chaque coupe et chaque rôle, médiane des parts sur les paires.
    cuts = list(next(iter(results.values()))["flow"])
    lines += ["### Carte de flux médiane entre paires", "",
              "Médiane, sur toutes les paires analysées, de la part de Δm portée par chaque rôle.", "",
              "| Coupe | " + " | ".join(ROLES) + " |", "|---" * (len(ROLES) + 1) + "|"]
    for cut in cuts:
        medians = []
        for r in ROLES:
            ordered = sorted(results[i]["flow"][cut][r] for i in ids)
            medians.append((ordered[(len(ordered) - 1) // 2] + ordered[len(ordered) // 2]) / 2)
        lines.append(f"| {cut} | " + " | ".join(pct(m) for m in medians) + " |")
    lines.append("")
    # Position dominante juste après chaque couche d'attention du tronc (entrée de la couche suivante,
    # ou sortie du tronc), paire par paire. Les couches d'attention se lisent dans les clés présentes.
    conductance = records[ids[0]]["conductance"]
    n_trunk = sum(1 for n in conductance if n.startswith("trunk.") and n.endswith(".resid_pre"))
    after = [f"trunk.{i + 1}.resid_pre" if i + 1 < n_trunk else "trunk.final_pre"
             for i in range(n_trunk) if f"trunk.{i}.attn.z" in conductance]
    lines += ["### Position dominante après chaque attention du tronc", "",
              "Position de plus grande |conductance| juste après chaque couche d'attention : rôle (et option, pour "
              "un marqueur), token de a, part de Δm.", "",
              "| Paire | " + " | ".join(f"après attn {int(c.split('.')[1]) - 1}" if c != "trunk.final_pre"
                                       else f"après attn {n_trunk - 1}" for c in after) + " |",
              "|---" * (len(after) + 1) + "|"]
    for i in ids:
        d = results[i]["dominant"]
        lines.append(f"| {i} | " + " | ".join(
            f"{d[c]['role']}{' ' + d[c]['option'] if d[c]['role'] == 'marqueurs' else ''} `{d[c]['token']}` "
            f"{pct(d[c]['share'])}" for c in after) + " |")
    lines.append("")
    # Part des marqueurs et lecture, à l'entrée de chaque couche du tronc, paire par paire.
    trunk_cuts = [c for c in next(iter(results.values()))["flow"] if c.startswith("trunk.")]
    for title, value in (("Part de Δm portée par les marqueurs", lambda r, c: r["flow"][c]["marqueurs"]),
                         ("Part de Δm portée par les tokens modifiés", lambda r, c: r["flow"][c]["modifiés"]),
                         ("Lecture de la métrique (écart en part de Δm)", lambda r, c: r["lens"][c])):
        lines += [f"### {title}, à l'entrée de chaque couche du tronc", "",
                  "| Paire | " + " | ".join(c.split(".")[1] if c != "trunk.final_pre" else "fin" for c in trunk_cuts) + " |",
                  "|---" * (len(trunk_cuts) + 1) + "|"]
        for i in ids:
            lines.append(f"| {i} | " + " | ".join(f"{100 * value(results[i], c):.0f}" for c in trunk_cuts) + " |")
        lines.append("")
    # Candidats récurrents.
    names = results[ids[0]]["layers"] + results[ids[0]]["heads"]
    recurring = []
    for n in names:
        shares = [results[i]["share"][n] for i in ids]
        hits = [i for i in ids if n in results[i]["candidates"]]
        if hits:
            # Médiane : peu sensible aux paires de petit |Δm|, où les parts deviennent très grandes.
            ordered = sorted(shares)
            median = (ordered[(len(ordered) - 1) // 2] + ordered[len(ordered) // 2]) / 2
            recurring.append({"component": n, "n_pairs": len(hits), "n_flip_pairs": len([i for i in hits if i in flips]),
                              "pairs": hits, "median_share": median, "min_share": min(shares), "max_share": max(shares),
                              # Même signe dans toutes les paires analysées (le composant pousse toujours dans le sens de Δm, ou toujours contre).
                              "same_sign": all(s > 0 for s in shares) or all(s < 0 for s in shares),
                              "main_roles": sorted({results[i]["where"][n]["role"] for i in hits})})
    recurring.sort(key=lambda x: (-x["n_pairs"], -abs(x["median_share"])))
    lines += ["### Candidats récurrents", "",
              f"Composants candidats (|C| ≥ {CANDIDATE_SHARE:.0%} de |Δm|) dans au moins une paire. Les parts médiane, "
              "minimale et maximale portent sur toutes les paires analysées.", "",
              f"| Composant | paires (sur {len(ids)}) | dont inversions (sur {len(flips)}) | part médiane | min | max | "
              "même signe partout | rôles principaux |",
              "|---|---|---|---|---|---|---|---|"]
    for x in recurring:
        lines.append(f"| {x['component']} | {x['n_pairs']} | {x['n_flip_pairs']} | {pct(x['median_share'])} | "
                     f"{pct(x['min_share'])} | {pct(x['max_share'])} | {'oui' if x['same_sign'] else 'non'} | "
                     f"{', '.join(x['main_roles'])} |")
    lines.append("")
    # Premier ordre.
    lines += ["### Premier ordre contre conductance", "",
              "Rappel : part des candidats retrouvés parmi les composants de plus grand |premier ordre| ; entre "
              "parenthèses, le rappel moyen d'un tirage au hasard. Les trois dernières colonnes donnent la somme du "
              "premier ordre sur une coupe complète, en part de Δm : l'approximation linéaire de Δm faite à partir "
              "de cet état (100 % si elle était exacte).", "",
              "| Paire | signes, couches | Spearman, couches | rappel, couches | signes, têtes | Spearman, têtes | "
              "rappel, têtes | Σ embed | Σ sortie du tronc | Σ marqueurs |",
              "|---|---|---|---|---|---|---|---|---|---|"]
    for i in ids:
        fo = results[i]["first_order"]
        lines.append(f"| {i} | " + " | ".join(
            f"{pct(fo[l]['sign_agreement'])[1:]} | {fo[l]['spearman']:.2f} | "
            f"{pct(fo[l]['candidate_recall'])[1:]} ({pct(fo[l]['chance_recall'])[1:]})"
            for l in ("layers", "heads")) + " | "
            + " | ".join(pct(fo["cut_sums"][c]) for c in ("embed", "trunk.final_pre", "head.markers")) + " |")
    lines.append("")
    return lines, {"recurring": recurring}


def main() -> None:
    # Résultats bruts, dans l'ordre des paires de cases.py.
    records = {p["id"]: json.loads((RAW / f"{p['id']}.json").read_text()) for p in PAIRS}
    # Seules les paires analysables ont des conductances.
    results = {i: analyse(r) for i, r in records.items() if r["analysable"]}
    skipped = [i for i, r in records.items() if not r["analysable"]]
    # Rapport lisible.
    lines = ["# Étape 2 — localisation", "",
             "Produit par `uv run step_2/localize.py` à partir de `outputs/attributions/`. Toutes les parts sont "
             "exprimées en pourcentage de Δm = m(a) - m(b) ; une part négative s'oppose à la différence.", "",
             f"Paires non analysables : {', '.join(skipped) or 'aucune'}.", ""]
    synth_lines, synth = synthesis(records, results)
    lines += synth_lines
    for i, result in results.items():
        lines += pair_section(records[i], result)
    (OUTPUT / "localization.md").write_text("\n".join(lines))
    # Hypothèses pour l'étape 3 : candidats de chaque paire, avec leur part et le rôle où ils écrivent.
    hypotheses = {
        "rules": {"candidate_share": CANDIDATE_SHARE, "significance": SIGNIFICANCE},
        "pairs": {i: {"delta": r["delta"], "flip": records[i]["flip"], "changed": records[i]["alignment"]["changed"],
                      "markers": records[i]["markers"], "landmarks": r["landmarks"], "dominant": r["dominant"],
                      "first_order": r["first_order"],
                      "candidates": [{"component": n, "share": r["share"][n], "first_order_share": r["share_first_order"][n],
                                      "main_role": r["where"][n]["role"], "by_role": r["where"][n]["by_role"]}
                                     for n in r["candidates"]]}
                  for i, r in results.items()},
        "synthesis": synth,
    }
    (OUTPUT / "hypotheses.json").write_text(json.dumps(hypotheses, indent=2, ensure_ascii=False))
    print(f"{len(results)} paires analysées. Rapport : {OUTPUT / 'localization.md'}")


# Point d'entrée.
if __name__ == "__main__":
    main()
