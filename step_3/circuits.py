"""Étape 3 — ensembles d'unités : H3, puis nécessité, suffisance et spécificité de H2 et H3 (tâche 3.5).

Lit les effets individuels écrits par effects.py et refait des interventions d'ensemble :
1. classement des 216 unités « composant × rôle » sur le jeu de sélection : N médian décroissant,
   ex aequo départagés par D médian décroissant (règle fixée dans hypotheses.py) ;
2. courbes N(k) et S(k) des k premières unités du classement, k = 1 … 216, sur chaque paire des
   deux jeux ;
3. H3 : le plus court début du classement dont la suffisance médiane, sur la sélection, atteint
   le seuil fixé (80 %) ;
4. pour H2 et H3, sur chaque paire : nécessité, suffisance, reproduction, inversion, nécessité de
   100 ensembles aléatoires de même taille (spécificité) et part du modèle couverte.

Écrit `outputs/circuits.json`.

Lancement, depuis la racine du projet, après effects.py : `uv run step_3/circuits.py` (environ 20 min sur MPS).
"""

# json : lecture des effets, écriture des résultats.
import json

# time : durées.
import time

# Path : chemins des fichiers ; median : médiane d'une liste.
from pathlib import Path
from statistics import median

# Les jeux de paires (données), les hypothèses (données), l'instrumentation et les interventions.
import hypotheses as hy
import instrument
import interventions as iv
from cases import SELECTION, TEST

# Dossiers d'entrée et de sortie.
OUTPUT = Path(__file__).parent / "outputs"
EFFECTS = OUTPUT / "effects"


def unit_names(model) -> list[str]:
    """Noms des 216 unités de l'univers, dans l'ordre des composants puis des rôles."""
    return [f"{c['name']}@{r}" for c in instrument.components(model) for r in iv.ROLES]


def ranking(effects: list[dict], names: list[str]) -> list[dict]:
    """Classement des unités : N médian décroissant, puis D médian décroissant (sur les paires données)."""
    rows = [{"unit": n,
             "median_N": median(e["units"][n]["N"] for e in effects),
             "median_D": median(e["units"][n]["D"] for e in effects)} for n in names]
    return sorted(rows, key=lambda r: (-r["median_N"], -r["median_D"]))


def curves(model, prep: dict, units: dict, order: list[str]) -> dict:
    """N(k) et S(k) pour les k premières unités du classement, k = 1 … 216."""
    n_values, s_values = [], []
    for k in range(1, len(order) + 1):
        m = iv.set_measures(model, prep, units, order[:k])
        n_values.append(m["N"])
        s_values.append(m["S"])
    return {"N": n_values, "S": s_values}


def measure_set(model, prep: dict, units: dict, names: list[str], random_sets: list[list[str]]) -> dict:
    """Toutes les mesures d'un ensemble H sur une paire."""
    m = iv.set_measures(model, prep, units, names)
    # Spécificité : nécessité de chaque ensemble aléatoire, comparée à celle de H.
    random_n = [iv.necessity(model, prep, units, r) for r in random_sets]
    m["random_N"] = random_n
    m["p_value"] = (1 + sum(1 for x in random_n if x >= m["N"])) / (len(random_n) + 1)
    # Part du modèle : cases (composant, position) couvertes, sur 36 × L.
    m["coverage"] = iv.coverage(units, names, len(prep["roles"]), len(instrument.components(model)))
    return m


def main() -> None:
    begin = time.perf_counter()
    model = instrument.load_model(instrument.REFERENCE_DEVICE)
    names = unit_names(model)
    sets = {"selection": SELECTION, "test": TEST}

    # 1. Classement sur le jeu de sélection, à partir des effets individuels.
    selection_effects = [json.loads((EFFECTS / f"{p['id']}.json").read_text()) for p in SELECTION]
    ranked = ranking(selection_effects, names)
    order = [r["unit"] for r in ranked]

    # 2. Courbes N(k) et S(k) sur chaque paire des deux jeux. Chaque paire est préparée (entrées,
    # rôles, valeurs sources : deux passes) au moment où elle sert, pour ne garder en mémoire que
    # les valeurs d'une seule paire.
    pair_curves = {}
    for set_name, pairs in sets.items():
        for p in pairs:
            start = time.perf_counter()
            prep = iv.prepare(model, p)
            pair_curves[p["id"]] = {"set": set_name, **curves(model, prep, iv.universe(model, prep), order)}
            print(f"  courbes {set_name:9s} {p['id']:13s} ({time.perf_counter() - start:.0f} s)", flush=True)
    median_curves = {s: {key: [median(pair_curves[p["id"]][key][k] for p in pairs) for k in range(len(order))]
                         for key in ("N", "S")} for s, pairs in sets.items()}

    # 3. H3 : le plus court début du classement dont la suffisance médiane sur la sélection atteint
    # le seuil. Il existe toujours : avec les 216 unités, le complément est vide et S vaut 1.
    size = next(k + 1 for k, s in enumerate(median_curves["selection"]["S"]) if s >= hy.SUFFICIENCY_TARGET)
    h3 = order[:size]
    print(f"H3 : {size} unités (suffisance médiane sur la sélection "
          f"{median_curves['selection']['S'][size - 1]:+.3f})", flush=True)

    # 4. Mesures de H2 et H3 sur chaque paire des deux jeux.
    h2 = [f"{component}@{r}" for component, r in hy.H2]
    unknown = [n for n in h2 if n not in names]
    if unknown:
        raise ValueError(f"unités de H2 absentes de l'univers : {unknown}")
    results = {}
    for label, members in (("H2", h2), ("H3", h3)):
        # Ensembles aléatoires de même taille, hors de H, les mêmes pour toutes les paires.
        randoms = iv.random_sets(names, members, len(members), hy.RANDOM_SETS, hy.SEED)
        per_pair = {}
        for set_name, pairs in sets.items():
            for p in pairs:
                start = time.perf_counter()
                prep = iv.prepare(model, p)
                per_pair[p["id"]] = {"set": set_name, "flip": prep["flip"], "delta": prep["delta"],
                                     "metric_a": prep["metric"]["a"], "metric_b": prep["metric"]["b"],
                                     **measure_set(model, prep, iv.universe(model, prep), members, randoms)}
                r = per_pair[p["id"]]
                print(f"  {label} {set_name:9s} {p['id']:13s} N = {r['N']:+.3f}  S = {r['S']:+.3f}  "
                      f"p = {r['p_value']:.3f}  ({time.perf_counter() - start:.0f} s)", flush=True)
        results[label] = {"units": members, "random_sets": randoms, "pairs": per_pair}

    out = {"ranking": ranked, "curves": pair_curves, "median_curves": median_curves,
           "H3_rule": {"target": hy.SUFFICIENCY_TARGET, "size": size},
           "hypotheses": results, "environment": instrument.environment(instrument.REFERENCE_DEVICE),
           "duration_s": time.perf_counter() - begin}
    (OUTPUT / "circuits.json").write_text(json.dumps(out, ensure_ascii=False))
    print(f"Durée : {out['duration_s']:.0f} s. Résultats : {OUTPUT / 'circuits.json'}")


if __name__ == "__main__":
    main()
