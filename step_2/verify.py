"""Étape 2 — script de vérification (tâches 2.1 à 2.5 du plan).

Pour chaque paire de `cases.py` :
- vérifie l'alignement des deux entrées et détecte si la décision du modèle s'inverse (2.1) ;
- revérifie la non-intrusion de l'instrumentation dupliquée : API = point d'entrée (2.2) ;
- lit la métrique de décision à travers les couches, pour chacune des deux entrées (2.5) ;
- calcule les conductances le long du chemin de b vers a, en doublant le nombre de pas jusqu'à
  tenir la complétude (2.3), puis fait les contrôles de la tâche 2.4.

Écrit les résultats bruts de chaque paire dans `outputs/attributions/<id>.json` (lus par
localize.py) et un résumé dans `outputs/verify_report.json`. Se termine en échec (code 1) si un
critère de sortie n'est pas tenu.

Lancement, depuis la racine du projet : `uv run step_2/verify.py` (environ 5 minutes sur MPS)
"""

# json : écriture des résultats.
import json

# sys : code de sortie du script.
import sys

# time : durées.
import time

# Path : chemins des fichiers de sortie.
from pathlib import Path

# torch : calcul sans gradient.
import torch

# Les paires (données).
from cases import PAIRS

# L'instrumentation et l'attribution de l'étape.
import attribution
import instrument

# Dossiers de sortie : résumé, et résultats bruts par paire.
OUTPUT = Path(__file__).parent / "outputs"
RAW = OUTPUT / "attributions"

# Taille minimale du jeu de paires et nombre minimal d'inversions de décision (critère 1).
MIN_PAIRS = 15
MIN_FLIPS = 8

# Une paire n'est analysable que si |Δm| atteint 0,01 : 1 % de cette différence reste alors au-dessus
# du seuil de signification de l'étape 1 (1e-4, soit environ deux fois le bruit numérique mesuré).
MIN_ABS_DELTA = 0.01

# Complétude : écart maximal toléré entre la somme des conductances d'une coupe complète et Δm,
# en part de |Δm|. Fixé avant tout résultat (doc/PLAN.md) ; seul le nombre de pas s'adapte.
COMPLETENESS_TOL = 0.01

# Nombre de pas du chemin : on part de STEPS_START et on double jusqu'à STEPS_MAX au plus.
STEPS_START = 128
STEPS_MAX = 2048

# Somme des têtes contre conductance de la couche, en part de |Δm| : bien au-dessus des arrondis
# du float32, bien en dessous de l'effet d'une erreur de découpage (qui serait d'ordre 1).
HEAD_SUM_TOL = 1e-3


def question_of(side: dict) -> dict:
    """La question oui/non d'une entrée, au format attendu par le modèle."""
    return {"type": "noul", "instructions": side["question"]}


def alignment(annotations_a: list[dict], annotations_b: list[dict], markers_a: list, markers_b: list) -> dict:
    """Les deux entrées sont-elles comparables position par position ? Positions modifiées.

    Conditions : même longueur, mêmes positions de marqueurs, même structure à chaque position
    (segment, option, token spécial ou non), et au moins une position modifiée, jamais spéciale.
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


def side_checks(model, side: dict, encoded: tuple) -> dict:
    """Pour une entrée : non-intrusion (2.2), sorties de référence et lecture de la métrique (2.5)."""
    ids, markers, q = encoded
    # (a) l'API publique seule.
    api = instrument.api_probabilities(model, side["state"], question_of(side))
    # (c) le point d'entrée sans gradient, sans hook.
    with torch.no_grad():
        plain = instrument.forward(model, ids, markers, q)
    # (c) le point d'entrée sans gradient, avec tous les hooks de lecture.
    out, acts = instrument.read_all(model, ids, markers, q)
    # Lecture de la métrique à travers les couches, sur les états de cette passe.
    lens = attribution.metric_lens(model, acts, markers, q)
    return {
        "probs_yes_no": api,
        "metric": out["metric"].item(),
        "api_eq_forward": api == plain["probs"],
        "api_eq_forward_with_hooks": api == out["probs"],
        "lens": lens,
        # À la dernière coupe, la lecture refait exactement le calcul du modèle.
        "lens_final_exact": lens["trunk.final_pre"] == out["metric"].item(),
    }


def attribute(model, encoded_a: tuple, encoded_b: tuple, cuts: list[str]) -> tuple[dict, dict, list]:
    """Conductances le long du chemin, en doublant le nombre de pas jusqu'à tenir la complétude.

    Renvoie (résultat du dernier calcul, écart relatif de complétude par coupe, historique).
    """
    history, steps = [], STEPS_START
    while True:
        start = time.perf_counter()
        result = attribution.integrate(model, encoded_a, encoded_b, steps)
        # Différence de métrique entre les extrémités du chemin : la cible exacte de l'intégrale.
        delta = result["metric_a"] - result["metric_b"]
        # Écart relatif de complétude à chaque coupe complète.
        errors = {c: abs(result["conductance"][c].sum().item() - delta) / abs(delta) for c in cuts}
        worst = max(errors, key=errors.get)
        history.append({"steps": steps, "worst_rel_error": errors[worst], "worst_cut": worst,
                        "seconds": time.perf_counter() - start})
        # Arrêt dès que la complétude est tenue, ou au plafond.
        if errors[worst] <= COMPLETENESS_TOL or steps >= STEPS_MAX:
            return result, errors, history
        steps *= 2


def head_sums(model, conductance: dict, delta: float) -> dict:
    """Somme des conductances des têtes contre conductance de la couche, en part de |Δm|.

    Tronc : la couche écrit out_proj(z), linéaire et sans biais, donc la somme sur les têtes de la
    conductance de z égale celle de mixer_out. Tête de décision : même chose avec attn_out, la sortie
    par tête étant recalculée et le biais constant le long du chemin.
    """
    out = {}
    for name in attribution.head_counts(model):
        layer = name.replace("attn.z", "mixer_out") if name.startswith("trunk") else name.replace("attn.z", "attn_out")
        out[name] = abs(conductance[f"{name}#heads"].sum().item() - conductance[layer].sum().item()) / abs(delta)
    return out


def conservation(model, conductance: dict, markers: list[int], delta: float) -> dict:
    """Mesure : la conductance par position est-elle conservée par les opérations position par position ?

    Entre deux coupes qui ne sont séparées que par des opérations faites position par position
    (normalisations, MLP, ajout d'une constante), la conductance de chaque position est la même en
    théorie. On rapporte l'écart maximal sur les positions, en part de |Δm|.
    """
    # Couples (coupe amont, coupe aval) séparés uniquement par des opérations position par position.
    n_trunk, n_head = len(model.encoder.layers), len(model.head.head.layers)
    couples = [(f"trunk.{i}.resid_mid", f"trunk.{i + 1}.resid_pre" if i + 1 < n_trunk else "trunk.final_pre")
               for i in range(n_trunk)]
    couples += [("trunk.final_pre", "trunk.final"), ("trunk.final", "head.0.resid_pre")]
    for j in range(n_head):
        couples.append((f"head.{j}.resid_mid", f"head.{j}.resid_post"))
        if j + 1 < n_head:
            couples.append((f"head.{j}.resid_post", f"head.{j + 1}.resid_pre"))
    couples += [("head.markers", "head.scorer.hidden"), ("head.scorer.hidden", "head.logits")]
    out = {f"{x} -> {y}": (conductance[x] - conductance[y]).abs().max().item() / abs(delta) for x, y in couples}
    # Dernière couche de la tête -> marqueurs : les marqueurs reprennent les positions des marqueurs,
    # et toutes les autres positions doivent avoir une conductance nulle (le scorer ne les lit pas).
    last = conductance[f"head.{n_head - 1}.resid_post"]
    others = [p for p in range(last.shape[0]) if p not in markers]
    gap = max((last[markers] - conductance["head.markers"]).abs().max().item(), last[others].abs().max().item())
    out[f"head.{n_head - 1}.resid_post -> head.markers"] = gap / abs(delta)
    return out


def main() -> int:
    # Horodatage du début, pour la durée totale.
    begin = time.perf_counter()
    # Modèle sur le device de référence.
    model = instrument.load_model(instrument.REFERENCE_DEVICE)
    env = instrument.environment(instrument.REFERENCE_DEVICE)
    # Coupes complètes du calcul, où se contrôle la complétude.
    cuts = [n for n, spec in attribution.axes(model).items() if spec["cut"]]
    RAW.mkdir(parents=True, exist_ok=True)
    # Résumé par paire.
    summary = {}
    for pair in PAIRS:
        start = time.perf_counter()
        # Sérialisation et annotation des deux entrées.
        encoded = {s: instrument.encode(model, pair[s]["state"], question_of(pair[s])) for s in ("a", "b")}
        annotations = {s: instrument.annotate(model, *encoded[s]) for s in ("a", "b")}
        # 2.1 : alignement.
        aligned = alignment(annotations["a"], annotations["b"], encoded["a"][1], encoded["b"][1])
        # 2.2 et 2.5 : non-intrusion, sorties de référence, lecture de la métrique, pour a et b.
        sides = {s: side_checks(model, pair[s], encoded[s]) for s in ("a", "b")}
        # Différence de métrique de référence (passes sans gradient) et inversion de la décision.
        delta = sides["a"]["metric"] - sides["b"]["metric"]
        flip = (sides["a"]["metric"] > 0) != (sides["b"]["metric"] > 0)
        record = {"pair": pair, "environment": env, "alignment": aligned, "markers": encoded["a"][1],
                  "annotations": annotations, "sides": sides, "delta_metric": delta, "flip": flip,
                  "analysable": aligned["ok"] and abs(delta) >= MIN_ABS_DELTA}
        if record["analysable"]:
            # 2.3 : conductances.
            result, errors, history = attribute(model, encoded["a"], encoded["b"], cuts)
            path_delta = result["metric_a"] - result["metric_b"]
            # 2.4 : extrémités du chemin contre passes avec gradient ordinaires.
            endpoints = {"a": result["metric_a"] == attribution.grad_pass_metric(model, encoded["a"]),
                         "b": result["metric_b"] == attribution.grad_pass_metric(model, encoded["b"])}
            record.update({
                "path": {"steps": result["steps"], "history": history, "metric_a": result["metric_a"],
                         "metric_b": result["metric_b"], "delta": path_delta, "endpoints_exact": endpoints},
                "completeness": errors,
                "head_sums": head_sums(model, result["conductance"], path_delta),
                "conservation": conservation(model, result["conductance"], encoded["a"][1], path_delta),
                "conductance": {n: v.tolist() for n, v in result["conductance"].items()},
                "first_order": {n: v.tolist() for n, v in result["first_order"].items()},
            })
        # Résultats bruts de la paire.
        (RAW / f"{pair['id']}.json").write_text(json.dumps(record, ensure_ascii=False))
        # Résumé : tout sauf les tableaux par position.
        summary[pair["id"]] = {k: v for k, v in record.items()
                               if k not in ("conductance", "first_order", "annotations", "environment")}
        # Affichage.
        status = (f"N = {record['path']['steps']:4d}, complétude {max(record['completeness'].values()):.1e}"
                  if record["analysable"] else "non analysable")
        print(f"  {pair['id']:12s} m(a) = {sides['a']['metric']:+7.3f}  m(b) = {sides['b']['metric']:+7.3f}  "
              f"inversion : {'oui' if flip else 'non'}  {status}  ({time.perf_counter() - start:.0f} s)")

    # ---- Critères de sortie.
    records = list(summary.values())
    analysed = [r for r in records if r["analysable"]]
    flips = [r for r in records if r["flip"] and r["alignment"]["ok"]]
    criteria = {
        "jeu de paires (alignement, taille, inversions)":
            all(r["alignment"]["ok"] for r in records) and len(records) >= MIN_PAIRS and len(flips) >= MIN_FLIPS
            and any(r["pair"]["format"] == "json" for r in flips)
            and any(r["pair"]["changes"] == "question" for r in flips),
        "non-intrusion (a) = (c) au bit près":
            all(s["api_eq_forward"] and s["api_eq_forward_with_hooks"] for r in records for s in r["sides"].values()),
        "extrémités du chemin exactes":
            all(r["path"]["endpoints_exact"]["a"] and r["path"]["endpoints_exact"]["b"] for r in analysed),
        "complétude à 1 % sur toutes les coupes, N ≤ 2048":
            len(analysed) == len(records)
            and all(max(r["completeness"].values()) <= COMPLETENESS_TOL for r in analysed),
        "somme des têtes = couche":
            all(max(r["head_sums"].values()) <= HEAD_SUM_TOL for r in analysed),
        "lecture de la métrique exacte à la dernière couche":
            all(s["lens_final_exact"] for r in records for s in r["sides"].values()),
    }
    report = {"environment": env,
              "settings": {"min_pairs": MIN_PAIRS, "min_flips": MIN_FLIPS, "min_abs_delta": MIN_ABS_DELTA,
                           "completeness_tol": COMPLETENESS_TOL, "steps_start": STEPS_START,
                           "steps_max": STEPS_MAX, "head_sum_tol": HEAD_SUM_TOL},
              "pairs": summary, "criteria": criteria, "duration_s": time.perf_counter() - begin}
    (OUTPUT / "verify_report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False))
    # Affichage des critères.
    print(f"\n{len(records)} paires, {len(flips)} inversions, {len(analysed)} analysées")
    for name, ok in criteria.items():
        print(f"[{'OK' if ok else 'ÉCHEC'}] {name}")
    print(f"Durée : {report['duration_s']:.0f} s. Rapport : {OUTPUT / 'verify_report.json'}")
    # Code de sortie : 0 si tous les critères sont tenus, 1 sinon.
    return 0 if all(criteria.values()) else 1


# Point d'entrée : le code de sortie du script reflète le succès des vérifications.
if __name__ == "__main__":
    sys.exit(main())
