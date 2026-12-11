"""Étape 3 — contrôles du jeu de test et de l'exactitude des interventions (tâches 3.1 et 3.2).

Pour chaque paire des deux jeux (sélection et test) :
1. alignement, Δm et inversion de la décision ;
2. la boucle recopiée redonne les sorties de l'API au bit près, sans hook et avec des hooks qui lisent ;
3. intervention par la valeur courante : remplacer un point par sa propre valeur ne change rien,
   pour chaque point remplaçable (composants, têtes, coupes), sur a et sur b ;
4. intervention sur une coupe complète : remplacer toute une coupe par sa valeur dans l'autre
   entrée redonne la métrique de l'autre entrée, au bit près, dans les deux directions ;
   les points en lecture seule (`instrument.read_only_points`) ne sont pas remplacés ;
5. intervention sur l'univers entier des 216 unités : redonne aussi la métrique de l'autre entrée ;
6. les rôles de position forment une partition (chaque position a exactement un rôle).

Écrit `outputs/verify_report.json`. Code de sortie 0 si tous les critères sont tenus, 1 sinon.

Lancement, depuis la racine du projet : `uv run step_3/verify.py` (environ 5 min sur MPS).
"""

# json : écriture du rapport.
import json

# sys : code de sortie ; time : durées.
import sys
import time

# Path : chemins des fichiers.
from pathlib import Path

# torch : masques.
import torch

# Les jeux de paires (données), l'instrumentation et les interventions de l'étape.
import instrument
import interventions as iv
from cases import SELECTION, TEST

# Dossier de sortie de l'étape.
OUTPUT = Path(__file__).parent / "outputs"

# Critère du jeu de test (doc/PLAN.md) : au moins 12 paires alignées, dont au moins 8 inversions.
MIN_TEST_PAIRS = 12
MIN_TEST_FLIPS = 8

# En dessous de cet écart |Δm|, normaliser un effet par Δm n'a pas de sens (même seuil qu'à l'étape 2).
MIN_ABS_DELTA = 0.01


def full_masks(values: dict, names: list[str]) -> dict:
    """Masques qui couvrent entièrement chacun des points donnés (toutes positions, toutes dimensions)."""
    return {n: torch.ones(values[n].shape[1:], dtype=torch.bool, device=values[n].device) for n in names}


def check_pair(model, pair: dict) -> dict:
    """Tous les contrôles d'une paire. Renvoie un résumé (booléens et nombres)."""
    # 1. Alignement (prepare s'arrête sur une paire non alignée : c'est une erreur de données).
    prep = iv.prepare(model, pair)
    encoded, values, metric = prep["encoded"], prep["values"], prep["metric"]

    # 2. Boucle recopiée contre API, au bit près, pour a et b.
    api_exact = {}
    for s in ("a", "b"):
        api = instrument.api_probabilities(model, pair[s]["state"], iv.question_of(pair[s]))
        with torch.no_grad():
            plain = instrument.forward(model, *encoded[s])
            read = instrument.forward(model, *encoded[s], at=instrument.keep)
        api_exact[s] = {"sans hook": api == plain["probs"], "avec lecture": api == read["probs"],
                        # La métrique de la passe qui enregistre les sources est la même.
                        "enregistrement": plain["metric"].item() == metric[s]}

    # Points remplaçables : tous les points nommés sauf ceux en lecture seule.
    read_only = instrument.read_only_points(model)
    replaceable = [n for n in values["a"] if n not in read_only]
    cuts = [c for c in instrument.cut_points(model) if c not in read_only]

    # 3. Identité : chaque point remplaçable, remplacé partout par sa propre valeur.
    identity_failures = []
    for s in ("a", "b"):
        for name in replaceable:
            got = iv.run(model, encoded[s], full_masks(values[s], [name]), values[s])
            if got != metric[s]:
                identity_failures.append(f"{s}:{name}")

    # 4. Coupes complètes, dans les deux directions : b ← a doit donner m(a), a ← b doit donner m(b).
    cut_failures = []
    for cut in cuts:
        if iv.run(model, encoded["b"], full_masks(values["a"], [cut]), values["a"]) != metric["a"]:
            cut_failures.append(f"b←a:{cut}")
        if iv.run(model, encoded["a"], full_masks(values["b"], [cut]), values["b"]) != metric["b"]:
            cut_failures.append(f"a←b:{cut}")

    # 5. Univers entier : les 216 unités remplacées en même temps, sans le raccourci.
    units = iv.universe(model, prep)
    spec = iv.set_spec(units, list(units))
    universe_exact = {
        "b←a": iv.run(model, encoded["b"], iv.masks_of(values["b"], spec), values["a"]) == metric["a"],
        "a←b": iv.run(model, encoded["a"], iv.masks_of(values["a"], spec), values["b"]) == metric["b"],
    }

    # 6. Partition : chaque position apparaît dans exactement un rôle.
    covered = sorted(p for r in iv.ROLES for p in prep["positions"][r])
    partition = covered == list(range(len(prep["roles"])))

    return {
        "id": pair["id"], "format": pair["format"], "changes": pair["changes"],
        "length": len(prep["roles"]), "changed": prep["alignment"]["changed"],
        "metric_a": metric["a"], "metric_b": metric["b"], "delta": prep["delta"], "flip": prep["flip"],
        "analysable": abs(prep["delta"]) >= MIN_ABS_DELTA,
        "role_sizes": {r: len(prep["positions"][r]) for r in iv.ROLES},
        "api_exact": api_exact,
        "identity_checks": 2 * len(replaceable), "identity_failures": identity_failures,
        "cut_checks": 2 * len(cuts), "cut_failures": cut_failures,
        "universe_units": len(units), "universe_exact": universe_exact,
        "partition": partition,
    }


def main() -> int:
    begin = time.perf_counter()
    # Modèle sur le device de référence.
    model = instrument.load_model(instrument.REFERENCE_DEVICE)
    env = instrument.environment(instrument.REFERENCE_DEVICE)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    # Contrôles de chaque paire, jeu par jeu.
    results = {}
    for set_name, pairs in (("selection", SELECTION), ("test", TEST)):
        results[set_name] = []
        for pair in pairs:
            start = time.perf_counter()
            r = check_pair(model, pair)
            results[set_name].append(r)
            ok = (not r["identity_failures"] and not r["cut_failures"] and all(r["universe_exact"].values())
                  and all(all(v.values()) for v in r["api_exact"].values()))
            print(f"  {set_name:9s} {pair['id']:13s} m(a) = {r['metric_a']:+7.3f}  m(b) = {r['metric_b']:+7.3f}  "
                  f"inversion : {'oui' if r['flip'] else 'non'}  exact : {'oui' if ok else 'NON'}  "
                  f"({time.perf_counter() - start:.0f} s)", flush=True)

    # ---- Critères de sortie.
    everything = results["selection"] + results["test"]
    test = results["test"]
    test_flips = [r for r in test if r["flip"]]
    criteria = {
        "jeu de test : ≥ 12 paires alignées, ≥ 8 inversions, ≥ 1 JSON, ≥ 1 question seule":
            len(test) >= MIN_TEST_PAIRS and len(test_flips) >= MIN_TEST_FLIPS
            and any(r["format"] == "json" for r in test) and any(r["changes"] == "question" for r in test),
        "toutes les paires sont analysables (|Δm| ≥ 0,01)":
            all(r["analysable"] for r in everything),
        "boucle recopiée = API au bit près (sans hook et avec lecture)":
            all(all(v.values()) for r in everything for v in r["api_exact"].values()),
        "intervention par la valeur courante exacte, pour chaque point":
            all(not r["identity_failures"] for r in everything),
        "intervention sur chaque coupe complète exacte, dans les deux directions":
            all(not r["cut_failures"] for r in everything),
        "intervention sur l'univers entier exacte, dans les deux directions":
            all(all(r["universe_exact"].values()) for r in everything),
        "les rôles forment une partition des positions":
            all(r["partition"] for r in everything),
    }
    report = {"environment": env,
              "settings": {"min_test_pairs": MIN_TEST_PAIRS, "min_test_flips": MIN_TEST_FLIPS,
                           "min_abs_delta": MIN_ABS_DELTA},
              "pairs": results, "criteria": criteria, "duration_s": time.perf_counter() - begin}
    (OUTPUT / "verify_report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False))
    # Affichage des critères.
    print(f"\nSélection : {len(results['selection'])} paires ; test : {len(test)} paires, {len(test_flips)} inversions")
    for name, ok in criteria.items():
        print(f"[{'OK' if ok else 'ÉCHEC'}] {name}")
    print(f"Durée : {report['duration_s']:.0f} s. Rapport : {OUTPUT / 'verify_report.json'}")
    return 0 if all(criteria.values()) else 1


# Point d'entrée : le code de sortie du script reflète le succès des vérifications.
if __name__ == "__main__":
    sys.exit(main())
