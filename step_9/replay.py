"""Étape 9, tâche 9.4 — rejeu de toutes les mesures à partir du seul manifeste.

Le manifeste donne, pour chaque décision, le contexte, la question, les positions de la phrase
citée et le circuit trouvé par la recherche gloutonne. replay.py ne lit ni l'étape 8 ni `source.py` :
il reconstruit la paire générée, puis recalcule le score de x et de x', les effets des 216 unités,
les mesures du circuit et ses arêtes, et les compare au bit près (après un aller-retour JSON) à
`outputs/measures/<id>.json`.

La recherche gloutonne n'est pas rejouée : c'est la procédure de sélection, et elle prend plus d'une
heure. Le circuit est une entrée du rejeu ; on vérifie que sa suffisance recalculée est celle de
la fin de la recherche.

Écrit `outputs/replay.json`. Lancement, depuis la racine : `uv run step_9/replay.py`.
"""

# json : lecture du manifeste et des mesures. sys : code de sortie. time : durées.
import json
import sys
import time

# Path : dossier de sortie.
from pathlib import Path

# Calcul d'une décision, instrumentation et interventions de l'étape.
import circuit as cc
import instrument
import interventions as iv

# Dossiers de sortie de l'étape.
OUTPUT = Path(__file__).parent / "outputs"


def same(x, y) -> bool:
    """Égalité au bit près de deux résultats, après le même aller-retour JSON (floats compris)."""
    return json.loads(json.dumps(x)) == json.loads(json.dumps(y))


def main() -> int:
    begin = time.perf_counter()
    manifest = json.loads((OUTPUT / "manifest.json").read_text())
    model = instrument.load_model(manifest["environment"]["device"])
    if manifest["roles"] != iv.ROLES:
        raise SystemExit("les rôles du manifeste ne sont pas ceux de interventions.py")
    rows = []
    for d in manifest["decisions"]:
        start = time.perf_counter()
        recorded = json.loads((OUTPUT / "measures" / f"{d['id']}.json").read_text())
        prep = iv.prepare(model, d["entry"])
        units = iv.universe(model, prep)
        row = {"id": d["id"],
               "metrics": same([prep["metric"]["a"], prep["metric"]["b"], prep["delta"]],
                               [recorded["metric_x"], recorded["metric_masked"], recorded["delta"]]),
               "unit_effects": same(cc.unit_effects(model, prep, units), recorded["unit_effects"])}
        if d["circuit"]:
            measures = cc.circuit_measures(model, prep, units, d["circuit"])
            row["circuit_measures"] = same(measures, recorded["circuit_measures"])
            row["final_S"] = measures["S"] == d["search_final_S"]
            row["edges"] = same(cc.edge_effects(model, prep, d["circuit"]), recorded["edges"])
        row["identical"] = all(v for k, v in row.items() if k != "id")
        rows.append(row)
        print(f"  {d['id']:15s} identique : {'oui' if row['identical'] else 'NON'} {row}  "
              f"({time.perf_counter() - start:.0f} s)", flush=True)
    summary = {"decisions": len(rows), "identical": sum(r["identical"] for r in rows),
               "with_circuit": sum("edges" in r for r in rows)}
    (OUTPUT / "replay.json").write_text(json.dumps(
        {"summary": summary, "decisions": rows, "duration_s": time.perf_counter() - begin},
        indent=2, ensure_ascii=False))
    print(f"\n{summary}. Durée : {time.perf_counter() - begin:.0f} s.")
    return 0 if summary["identical"] == len(rows) else 1


if __name__ == "__main__":
    sys.exit(main())
