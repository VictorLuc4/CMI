"""Étape 7, tâche 7.3 — rejeu de toutes les mesures à partir du seul manifeste.

Ce que ferait un tiers : relire `outputs/manifest.json`, charger le même modèle à la même révision,
recalculer chaque mesure et la comparer à `outputs/measures.json`. Le script n'importe pas
`cases.py` : les entrées viennent du manifeste.

Tolérance : égalité au bit près, sur le même device que la mesure (MPS). L'étape 1 a montré que
le CPU donne des nombres légèrement différents ; un rejeu sur un autre device n'est pas couvert.

Sortie : step_7/outputs/replay.json. Le script échoue si une mesure diffère.
Lancement : uv run step_7/replay.py
"""

# json : lire le manifeste et les mesures ; pathlib : chemins.
import json
from pathlib import Path

# Éléments, mesures et instrumentation de l'étape (aucun n'importe cases.py).
import elements as el
import explain as ex
import instrument as ins

# Dossier des sorties de l'étape.
OUT = Path(__file__).parent / "outputs"


def main():
    manifest = json.loads((OUT / "manifest.json").read_text())
    stored = {d["id"]: d for d in json.loads((OUT / "measures.json").read_text())["decisions"]}
    env = manifest["environment"]
    # Même modèle, même révision, même device : sinon le rejeu n'a pas de sens.
    if (env["model"], env["revision"]) != (ins.MODEL_ID, ins.REVISION):
        raise SystemExit(f"modèle du manifeste {env['model']}@{env['revision']} différent de l'instrumentation")
    if env["device"] != ins.REFERENCE_DEVICE:
        raise SystemExit(f"device {ins.REFERENCE_DEVICE} différent de celui du manifeste ({env['device']})")
    model = ins.load_model(env["device"])
    # Le réservoir recalculé à partir des entrées du manifeste doit être celui du manifeste.
    pool_equal = el.pool(model, manifest["decisions"]) == manifest["pool"]
    results = []
    for d in manifest["decisions"]:
        # Aller-retour JSON : les nombres sont comparés tels qu'ils sont écrits sur disque.
        fresh = json.loads(json.dumps(ex.explain(model, d, manifest["pool"]), ensure_ascii=False))
        results.append({"id": d["id"], "identical": fresh == stored[d["id"]]})
        print(f"{d['id']}: {'identique' if results[-1]['identical'] else 'DIFFÉRENT'}", flush=True)
    summary = {"decisions": len(results), "identical": sum(r["identical"] for r in results),
               "pool_equal": pool_equal, "manifest_environment": env,
               "replay_environment": ins.environment(env["device"])}
    (OUT / "replay.json").write_text(json.dumps({"summary": summary, "results": results},
                                                indent=2, ensure_ascii=False))
    print(f"identiques : {summary['identical']}/{summary['decisions']} ; réservoir identique : {pool_equal}")
    if summary["identical"] != len(results) or not pool_equal:
        raise SystemExit("le rejeu ne retrouve pas toutes les mesures")


if __name__ == "__main__":
    main()
