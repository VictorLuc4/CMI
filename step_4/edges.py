"""Étape 4 — effets D et N de chaque arête de la règle (tâche 4.3).

La liste des arêtes est celle de `paths.planned_edges` : elle dépend du circuit déjà choisi
(`outputs/circuit.json`) et des prédictions. On ne retire aucune arête dont l'effet est petit.
Les paires mesurées sont `hypotheses.EDGE_PAIRS`, pas les 35 : le choix et sa raison sont
dans ce module.

Lancement, depuis la racine : `uv run step_4/edges.py`.
La durée dépend du nombre d'arêtes. Le script l'annonce avant la première paire.
"""

# json : lecture du circuit et écriture des effets. sys : code de sortie. time : durées.
import json
import sys
import time

# Path : fichiers de l'étape.
from pathlib import Path

# Le circuit figé, les paires, et la mesure de chemin.
import hypotheses as hy
import instrument
import interventions as iv
import paths
from cases import SELECTION, TEST

# Dossiers de sortie.
OUTPUT = Path(__file__).parent / "outputs"
EDGES = OUTPUT / "edges"


def main() -> int:
    circuit_path = OUTPUT / "circuit.json"
    if not circuit_path.exists():
        print("circuit.json manque : lancer circuit.py d'abord.", file=sys.stderr)
        return 1
    circuit = json.loads(circuit_path.read_text())["circuit"]
    begin = time.perf_counter()
    model = instrument.load_model(instrument.REFERENCE_DEVICE)
    env = instrument.environment(instrument.REFERENCE_DEVICE)
    edge_list = paths.planned_edges(model, circuit)
    EDGES.mkdir(parents=True, exist_ok=True)
    # Une passe par direction et par arête, moins celles que le raccourci exact évite.
    print(f"{len(edge_list)} arêtes. Au plus {2 * len(edge_list)} passes par paire.", flush=True)
    (EDGES / "index.json").write_text(json.dumps(
        {"edges": [paths.edge_key(*e) for e in edge_list], "environment": env},
        indent=2, ensure_ascii=False))
    # EDGE_PAIRS est une donnée. On la retrouve dans les jeux pour garder leur ordre,
    # et on refuse un identifiant qui n'existe pas.
    wanted = set(hy.EDGE_PAIRS)
    measured_pairs = []
    for set_name, pairs in (("selection", SELECTION), ("test", TEST)):
        for pair in pairs:
            if pair["id"] in wanted:
                measured_pairs.append((set_name, pair))
                wanted.remove(pair["id"])
    if wanted:
        raise KeyError(f"EDGE_PAIRS inconnu des jeux : {sorted(wanted)}")
    for set_name, pair in measured_pairs:
        start = time.perf_counter()
        prep = iv.prepare(model, pair)
        bundle = paths.bind(model, prep)
        measured = {}
        skipped = 0
        for sender, receiver in edge_list:
            effect = paths.path_effect(model, prep, bundle, sender, receiver)
            measured[paths.edge_key(sender, receiver)] = effect
            skipped += effect["skipped"]
        row = {"pair": pair["id"], "set": set_name, "format": pair["format"], "changes": pair["changes"],
               "delta": prep["delta"], "flip": prep["flip"], "edges": measured,
               "skipped": skipped, "environment": env, "seconds": time.perf_counter() - start}
        (EDGES / f"{pair['id']}.json").write_text(json.dumps(row, ensure_ascii=False))
        print(f"  {set_name:9s} {pair['id']:13s}  {len(measured)} arêtes, {skipped} raccourcis  "
              f"({row['seconds']:.0f} s)", flush=True)
    print(f"Durée : {time.perf_counter() - begin:.0f} s. Résultats : {EDGES}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
