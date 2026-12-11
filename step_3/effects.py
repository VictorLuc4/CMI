"""Étape 3 — effets causaux individuels (tâche 3.3 du plan).

Pour chaque paire des deux jeux, on mesure le débruitage D et le bruitage N (interventions.py) :
- de chaque unité « composant × rôle » et de chaque composant entier (36 composants : mixers et
  MLP du tronc, attentions et MLP de la tête de décision) ;
- de chaque unité « tête × rôle » et de chaque tête entière (96 têtes des attentions du tronc) ;
- de chaque case du flux résiduel (coupe × position) et de chaque coupe × rôle, sur les 17 coupes
  tracées (entrée de chaque couche du tronc, puis sa sortie).

Le raccourci exact s'applique : une intervention dont la valeur source est identique au bit près à
la valeur courante a un effet nul, sans refaire la passe (son exactitude repose sur verify.py).

Écrit `outputs/effects/<id>.json`, un fichier par paire.

Lancement, depuis la racine du projet, après verify.py : `uv run step_3/effects.py` (environ 1 h sur MPS).
"""

# json : écriture des résultats.
import json

# time : durées.
import time

# Path : chemins des fichiers.
from pathlib import Path

# Les jeux de paires (données), l'instrumentation et les interventions de l'étape.
import instrument
import interventions as iv
from cases import SELECTION, TEST

# Dossier de sortie des effets.
OUTPUT = Path(__file__).parent / "outputs" / "effects"


def pair_effects(model, prep: dict) -> dict:
    """Tous les effets individuels d'une paire. Renvoie un dictionnaire prêt à écrire en JSON."""
    positions = prep["positions"]
    # Nombre d'interventions faites et évitées par le raccourci exact (deux directions chacune).
    counts = {"interventions": 0, "skipped": 0}

    # Mesure d'une intervention et mise à jour des compteurs.
    def measure(spec):
        e = iv.effect(model, prep, spec)
        counts["interventions"] += 2
        counts["skipped"] += e["skipped"]
        return {"D": e["D"], "N": e["N"]}

    # Unités : composants puis têtes, chacun à chaque rôle et à toutes les positions.
    units = {}
    for item in instrument.components(model) + instrument.heads(model):
        for r in iv.ROLES + [iv.ALL]:
            units[f"{item['name']}@{r}"] = measure(iv.unit_spec(item, positions[r]))

    # Flux résiduel : chaque case (coupe, position), puis chaque coupe à chaque rôle.
    cells, cut_roles = {}, {}
    for cut in instrument.traced_cuts(model):
        per_position = [measure([(cut, [p], None)]) for p in range(len(prep["roles"]))]
        cells[cut] = {"D": [e["D"] for e in per_position], "N": [e["N"] for e in per_position]}
        cut_roles[cut] = {r: measure([(cut, positions[r], None)]) for r in iv.ROLES}

    return {
        "pair": prep["pair"],
        "changed": prep["alignment"]["changed"],
        "tokens": {s: [row["token"] for row in prep["annotations"][s]] for s in ("a", "b")},
        "roles": prep["roles"],
        "markers": prep["encoded"]["a"][1],
        "metric_a": prep["metric"]["a"], "metric_b": prep["metric"]["b"],
        "delta": prep["delta"], "flip": prep["flip"],
        "units": units, "cells": cells, "cut_roles": cut_roles,
        "counts": counts,
    }


def main() -> None:
    begin = time.perf_counter()
    model = instrument.load_model(instrument.REFERENCE_DEVICE)
    env = instrument.environment(instrument.REFERENCE_DEVICE)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    for set_name, pairs in (("selection", SELECTION), ("test", TEST)):
        for pair in pairs:
            start = time.perf_counter()
            prep = iv.prepare(model, pair)
            result = pair_effects(model, prep)
            result.update({"set": set_name, "environment": env, "seconds": time.perf_counter() - start})
            (OUTPUT / f"{pair['id']}.json").write_text(json.dumps(result, ensure_ascii=False))
            c = result["counts"]
            print(f"  {set_name:9s} {pair['id']:13s} Δm = {prep['delta']:+7.3f}  "
                  f"{c['interventions']} interventions, dont {c['skipped']} évitées par le raccourci exact  "
                  f"({result['seconds']:.0f} s)", flush=True)
    print(f"Durée : {time.perf_counter() - begin:.0f} s. Résultats : {OUTPUT}")


if __name__ == "__main__":
    main()
