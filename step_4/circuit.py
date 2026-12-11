"""Étape 4 — le circuit, choisi sur la sélection et évalué sur les deux jeux (tâche 4.2).

Règle gloutonne, fixée dans le plan avant ce calcul :
1. on part de l'ensemble vide ;
2. on ajoute l'unité dont l'ajout donne la plus grande suffisance médiane sur la sélection ;
   les ex aequo sont départagés par la nécessité médiane, puis par le nom ;
3. on s'arrête quand cette médiane atteint 80 %, ou quand il ne reste plus d'unité.

H3 est mesuré avec le même code, pour la comparaison. Il n'entre pas dans le choix.

Lancement, depuis la racine : `uv run step_4/circuit.py`.
La recherche refait une passe par candidate et par paire de la sélection : de l'ordre de l'heure.
"""

# json : écriture du résultat. sys : rien à renvoyer, l'échec est une exception. time : durées.
import json
import time

# statistics.median : la même médiane que le reste de l'étape (moyenne des deux valeurs centrales).
from statistics import median

# Path : dossier de sortie.
from pathlib import Path

# Les jeux, les données fixées, l'instrumentation et les mesures d'ensemble.
import hypotheses as hy
import instrument
import interventions as iv
from cases import SELECTION, TEST

# Dossier de sortie de l'étape.
OUTPUT = Path(__file__).parent / "outputs"


def sufficiency(model, prep: dict, units: dict, names: list[str]) -> float:
    """Suffisance S(H), la même que `interventions.set_measures`, sans calculer la nécessité.

    On calcule sur a et toutes les unités hors de H reçoivent leur valeur de b.
    """
    rest = [n for n in units if n not in set(names)]
    m_only, _ = iv.patched(model, prep, iv.set_spec(units, rest), "a")
    return (m_only - prep["metric"]["b"]) / prep["delta"]


def changed_of(prep: dict) -> list[dict]:
    """Tokens qui diffèrent entre les deux entrées, avec leur position et leur rôle.

    Calculés sur cette paire : rien n'est écrit à la main.
    """
    ann_a, ann_b = prep["annotations"]["a"], prep["annotations"]["b"]
    return [{"position": i, "a": ann_a[i]["token"], "b": ann_b[i]["token"], "role": prep["roles"][i]}
            for i in prep["alignment"]["changed"]]


def measure(model, prep: dict, units: dict, names: list[str], random_sets) -> dict:
    """Nécessité, suffisance, reproduction, inversion, spécificité et part du modèle, pour une paire."""
    row = iv.set_measures(model, prep, units, names)
    if random_sets is None:
        # Pas assez d'unités hors de l'ensemble pour en tirer autant : on le dit, on n'en retire pas.
        row["random_N"] = None
        row["p_value"] = None
    else:
        random_n = [iv.necessity(model, prep, units, drawn) for drawn in random_sets]
        row["random_N"] = random_n
        row["p_value"] = (1 + sum(1 for x in random_n if x >= row["N"])) / (len(random_n) + 1)
    row["coverage"] = iv.coverage(units, names, len(prep["roles"]), len(instrument.components(model)))
    row["flip"] = prep["flip"]
    row["changed"] = changed_of(prep)
    return row


def greedy(model, preps: list[dict]) -> tuple[list[str], list[dict], list[float]]:
    """Le circuit et l'historique de la recherche. `preps` est la sélection, dans son ordre."""
    universes = [iv.universe(model, prep) for prep in preps]
    names = list(universes[0])
    if any(list(u) != names for u in universes):
        raise RuntimeError("l'univers des unités n'est pas le même pour toutes les paires")
    # Unité identique au bit près entre a et b : l'ajouter ne change pas la suffisance.
    noop = []
    for prep, units in zip(preps, universes):
        flags = {}
        for name in names:
            masks = iv.masks_of(prep["values"]["a"], units[name])
            flags[name] = iv.unchanged(masks, prep["values"]["b"], prep["values"]["a"])
        noop.append(flags)
    # Ensemble vide : le complément est l'univers, la suffisance vaut 0 si le contrôle d'univers tient.
    current_s = [sufficiency(model, prep, units, []) for prep, units in zip(preps, universes)]
    history = [{"k": 0, "unit": None, "median_S": median(current_s), "median_N": 0.0}]
    chosen = []
    remaining = set(names)
    while remaining and median(current_s) < hy.SUFFICIENCY_TARGET:
        best = None
        ordered = sorted(remaining)
        step_start = time.perf_counter()
        for seen, name in enumerate(ordered, start=1):
            if seen % 36 == 0:
                print(f"    essai {seen}/{len(ordered)}", flush=True)
            s_values = []
            for i, (prep, units) in enumerate(zip(preps, universes)):
                if noop[i][name]:
                    s_values.append(current_s[i])
                else:
                    s_values.append(sufficiency(model, prep, units, chosen + [name]))
            med_s = median(s_values)
            # Strictement meilleure suffisance : ce candidat devient le meilleur, sans départage.
            if best is None or med_s > best["median_S"]:
                best = {"name": name, "median_S": med_s, "s_values": s_values, "median_N": None}
            elif med_s == best["median_S"]:
                # Ex aequo : on compare la nécessité médiane, puis le nom. Le parcours est trié,
                # donc à nécessité égale le premier nom, le plus petit, est conservé.
                if best["median_N"] is None:
                    best["median_N"] = median(iv.necessity(model, prep, units, chosen + [best["name"]])
                                              for prep, units in zip(preps, universes))
                med_n = median(iv.necessity(model, prep, units, chosen + [name])
                               for prep, units in zip(preps, universes))
                if med_n > best["median_N"]:
                    best = {"name": name, "median_S": med_s, "s_values": s_values, "median_N": med_n}
        chosen.append(best["name"])
        remaining.remove(best["name"])
        current_s = best["s_values"]
        med_n = median(iv.necessity(model, prep, units, chosen) for prep, units in zip(preps, universes))
        history.append({"k": len(chosen), "unit": best["name"], "median_S": best["median_S"], "median_N": med_n})
        print(f"  +{len(chosen):3d} {best['name']:32s}  S = {100 * best['median_S']:+6.1f} %  "
              f"N = {100 * med_n:+6.1f} %  ({time.perf_counter() - step_start:.0f} s)", flush=True)
    return chosen, history, current_s


def pairs_of(model, pairs: list[dict]) -> list[dict]:
    """Prépare chaque paire et refuse celles dont |Δm| est trop petit pour servir de dénominateur."""
    prepared = []
    for pair in pairs:
        prep = iv.prepare(model, pair)
        if abs(prep["delta"]) < hy.MIN_ABS_DELTA:
            raise ValueError(f"la paire {pair['id']} a |Δm| = {abs(prep['delta'])} < {hy.MIN_ABS_DELTA}")
        prepared.append(prep)
    return prepared


def main() -> None:
    begin = time.perf_counter()
    model = instrument.load_model(instrument.REFERENCE_DEVICE)
    env = instrument.environment(instrument.REFERENCE_DEVICE)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    print("Préparation de la sélection.", flush=True)
    selection = pairs_of(model, SELECTION)
    print("Recherche gloutonne.", flush=True)
    circuit, history, search_s = greedy(model, selection)
    print("Préparation du test et mesures.", flush=True)
    test = pairs_of(model, TEST)
    # Univers de la première paire : les noms des unités sont les mêmes pour toutes.
    universe = iv.universe(model, selection[0])
    names = list(universe)
    drawn = None if len(circuit) > len(names) - len(circuit) else iv.random_sets(
        names, circuit, len(circuit), hy.RANDOM_SETS, hy.SEED)
    h3_drawn = None if len(hy.H3) > len(names) - len(hy.H3) else iv.random_sets(
        names, hy.H3, len(hy.H3), hy.RANDOM_SETS, hy.SEED)
    records = {}
    h3_records = {}
    for set_name, preps in (("selection", selection), ("test", test)):
        for index, prep in enumerate(preps):
            units = iv.universe(model, prep)
            row = measure(model, prep, units, circuit, drawn)
            # La suffisance recomputée doit être celle de la recherche : mêmes opérations.
            # On compare les nombres, pas les préparations : elles contiennent des tenseurs.
            if set_name == "selection" and row["S"] != search_s[index]:
                raise RuntimeError(f"suffisance recomputée différente pour {prep['pair']['id']} : "
                                   f"{row['S']} contre {search_s[index]}")
            row["set"] = set_name
            records[prep["pair"]["id"]] = row
            h3_row = measure(model, prep, units, hy.H3, h3_drawn)
            h3_row["set"] = set_name
            h3_records[prep["pair"]["id"]] = h3_row
            print(f"  {set_name:9s} {prep['pair']['id']:13s}  circuit S = {100 * row['S']:+6.1f} %  "
                  f"N = {100 * row['N']:+6.1f} %  H3 S = {100 * h3_row['S']:+6.1f} %", flush=True)
    result = {
        "rule": "gloutonne : suffisance médiane sur la sélection, départage par la nécessité médiane puis le nom, "
                "arrêt à SUFFICIENCY_TARGET",
        "chosen_on": "selection",
        "target": hy.SUFFICIENCY_TARGET,
        "circuit": circuit,
        "history": history,
        "specificity_defined": drawn is not None,
        "H3": list(hy.H3),
        "H3_specificity_defined": h3_drawn is not None,
        "pairs": records,
        "H3_pairs": h3_records,
        "environment": env,
        "duration_s": time.perf_counter() - begin,
    }
    (OUTPUT / "circuit.json").write_text(json.dumps(result, indent=2, ensure_ascii=False))
    print(f"Circuit : {len(circuit)} unités. Durée : {result['duration_s']:.0f} s. "
          f"Résultat : {OUTPUT / 'circuit.json'}")


if __name__ == "__main__":
    main()
