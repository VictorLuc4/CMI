"""Étape 3 — conductance par unité et par case du flux résiduel (tâche 3.4 du plan).

Pour chaque paire des deux jeux, la conductance de l'étape 2 est recalculée (attribution.py, code
dupliqué), en doublant le nombre de pas jusqu'à ce que la complétude tienne à 1 % de |Δm| sur
chaque coupe complète. Elle est ensuite ramenée aux mêmes objets que les interventions :
- chaque unité « composant × rôle », chaque composant entier, chaque tête × rôle et chaque tête ;
- chaque case (coupe, position) et chaque coupe × rôle du flux résiduel, sur les 17 coupes tracées.
Toutes les valeurs sont rapportées en part de Δm, comme D et N.

Écrit `outputs/conductance/<id>.json`, un fichier par paire. Code de sortie 1 si la complétude
n'est pas tenue sur une paire.

Lancement, depuis la racine du projet : `uv run step_3/conductance.py` (environ 10 min sur MPS).
"""

# json : écriture des résultats.
import json

# sys : code de sortie ; time : durées.
import sys
import time

# Path : chemins des fichiers.
from pathlib import Path

# Les jeux de paires (données), l'instrumentation, les interventions (rôles) et l'attribution.
import attribution
import instrument
import interventions as iv
from cases import SELECTION, TEST

# Dossier de sortie.
OUTPUT = Path(__file__).parent / "outputs" / "conductance"

# Complétude et nombre de pas, comme à l'étape 2 : départ à 128 pas, doublé jusqu'à 2048 au plus,
# jusqu'à ce que l'écart relatif de complétude soit ≤ 1 % sur chaque coupe complète.
COMPLETENESS_TOL = 0.01
STEPS_START = 128
STEPS_MAX = 2048


def attribute(model, prep: dict, cuts: list[str]) -> tuple[dict, dict, list]:
    """Conductances, en doublant le nombre de pas jusqu'à tenir la complétude. Repris de l'étape 2.

    Renvoie (résultat du dernier calcul, écart relatif de complétude par coupe, historique).
    """
    # Embeddings des deux entrées : leur valeur à l'entrée du tronc, enregistrée par prepare.
    e_a, e_b = prep["values"]["a"]["trunk.0.resid_pre"], prep["values"]["b"]["trunk.0.resid_pre"]
    history, steps = [], STEPS_START
    while True:
        start = time.perf_counter()
        # Le chemin est parcouru avec la séquence de a (même longueur et mêmes marqueurs que b).
        result = attribution.integrate(model, prep["encoded"]["a"], e_a, e_b, steps)
        # Différence de métrique entre les extrémités du chemin : la cible exacte de l'intégrale.
        delta = result["metric_a"] - result["metric_b"]
        errors = {c: abs(result["conductance"][c].sum().item() - delta) / abs(delta) for c in cuts}
        worst = max(errors, key=errors.get)
        history.append({"steps": steps, "worst_rel_error": errors[worst], "worst_cut": worst,
                        "seconds": time.perf_counter() - start})
        if errors[worst] <= COMPLETENESS_TOL or steps >= STEPS_MAX:
            return result, errors, history
        steps *= 2


def by_units(model, prep: dict, conductance: dict, delta: float) -> dict:
    """Conductance de chaque unité (composant ou tête, à chaque rôle et en entier), en part de Δm."""
    positions = prep["positions"]
    out = {}
    for c in instrument.components(model):
        values = conductance[c["point"]]
        for r in iv.ROLES + [iv.ALL]:
            out[f"{c['name']}@{r}"] = values[positions[r]].sum().item() / delta
    for h in instrument.heads(model):
        # Indice de la tête dans sa couche, d'après son bloc de colonnes.
        index = h["columns"][0] // (h["columns"][1] - h["columns"][0])
        values = conductance[f"{h['point']}#heads"][:, index]
        for r in iv.ROLES + [iv.ALL]:
            out[f"{h['name']}@{r}"] = values[positions[r]].sum().item() / delta
    return out


def main() -> int:
    begin = time.perf_counter()
    model = instrument.load_model(instrument.REFERENCE_DEVICE)
    env = instrument.environment(instrument.REFERENCE_DEVICE)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    # Coupes complètes où se contrôle la complétude (toutes, y compris celles en lecture seule :
    # la lecture y est exacte).
    cuts = instrument.cut_points(model)
    all_ok = True
    for set_name, pairs in (("selection", SELECTION), ("test", TEST)):
        for pair in pairs:
            start = time.perf_counter()
            prep = iv.prepare(model, pair)
            result, errors, history = attribute(model, prep, cuts)
            cond = result["conductance"]
            delta = result["metric_a"] - result["metric_b"]
            ok = max(errors.values()) <= COMPLETENESS_TOL
            all_ok &= ok
            record = {
                "pair": pair, "set": set_name, "environment": env,
                "steps": result["steps"], "history": history, "completeness": errors, "complete": ok,
                # Extrémités du chemin (passes avec gradient) et passes ordinaires sans gradient.
                "path": {"metric_a": result["metric_a"], "metric_b": result["metric_b"], "delta": delta},
                "plain": {"metric_a": prep["metric"]["a"], "metric_b": prep["metric"]["b"], "delta": prep["delta"]},
                "units": by_units(model, prep, cond, delta),
                "cells": {cut: (cond[cut] / delta).tolist() for cut in instrument.traced_cuts(model)},
                "cut_roles": {cut: {r: cond[cut][prep["positions"][r]].sum().item() / delta for r in iv.ROLES}
                              for cut in instrument.traced_cuts(model)},
                "seconds": time.perf_counter() - start,
            }
            (OUTPUT / f"{pair['id']}.json").write_text(json.dumps(record, ensure_ascii=False))
            print(f"  {set_name:9s} {pair['id']:13s} N = {result['steps']:4d}  "
                  f"complétude {max(errors.values()):.1e} ({history[-1]['worst_cut']})  "
                  f"({record['seconds']:.0f} s)", flush=True)
    print(f"Durée : {time.perf_counter() - begin:.0f} s. Complétude tenue partout : {'oui' if all_ok else 'NON'}")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
