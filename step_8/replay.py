"""Étape 8, tâche 8.3 — rejeu des deux explications à partir du seul manifeste.

Ce que ferait un tiers : relire `outputs/manifest.json`, charger le même modèle à la même révision,
recalculer chaque mesure et la comparer à `outputs/measures.json`. Le script n'importe pas
`cases.py`, et aucun des modules qu'il utilise ne l'importe : les entrées viennent du manifeste.

Tolérance : égalité au bit près, sur le même device que la mesure (MPS). L'étape 1 a montré que
le CPU donne des nombres légèrement différents ; un rejeu sur un autre device n'est pas couvert.

Sortie : step_8/outputs/replay.json. Le script échoue si une mesure diffère.
Lancement : uv run step_8/replay.py
"""

# json : lire le manifeste et les mesures ; pathlib : chemins.
import json
from pathlib import Path

# Éléments, explications et instrumentation de l'étape (aucun n'importe cases.py).
import elements as el
import explain_sentences as es
import explain_words as ew
import instrument as ins

# Dossier des sorties de l'étape.
OUT = Path(__file__).parent / "outputs"


def same(fresh: dict, stored: dict) -> bool:
    """Égalité après aller-retour JSON : les nombres sont comparés tels qu'ils sont écrits sur disque."""
    return json.loads(json.dumps(fresh, ensure_ascii=False)) == stored


def main():
    manifest = json.loads((OUT / "manifest.json").read_text())
    measures = json.loads((OUT / "measures.json").read_text())
    stored_s = {d["id"]: d for d in measures["sentences"]}
    stored_w = {d["id"]: d for d in measures["words"]}
    env = manifest["environment"]
    # Même modèle, même révision, même device : sinon le rejeu n'a pas de sens.
    if (env["model"], env["revision"]) != (ins.MODEL_ID, ins.REVISION):
        raise SystemExit(f"modèle du manifeste {env['model']}@{env['revision']} différent de l'instrumentation")
    if env["device"] != ins.REFERENCE_DEVICE:
        raise SystemExit(f"device {ins.REFERENCE_DEVICE} différent de celui du manifeste ({env['device']})")
    model = ins.load_model(env["device"])
    # Les réservoirs recalculés à partir des entrées du manifeste doivent être ceux du manifeste.
    pools_equal = (el.pool(model, manifest["decisions"]) == manifest["word_pool"]
                   and el.sentence_pool(manifest["decisions"]) == manifest["sentence_pool"])
    results = []
    for d in manifest["decisions"]:
        s_ok = same(es.explain(model, d, manifest["sentence_pool"]), stored_s[d["id"]])
        w_ok = same(ew.explain(model, d, manifest["word_pool"]), stored_w[d["id"]])
        results.append({"id": d["id"], "sentences_identical": s_ok, "words_identical": w_ok})
        print(f"{d['id']}: phrases {'identique' if s_ok else 'DIFFÉRENT'}, "
              f"mots {'identique' if w_ok else 'DIFFÉRENT'}", flush=True)
    summary = {"decisions": len(results),
               "sentences_identical": sum(r["sentences_identical"] for r in results),
               "words_identical": sum(r["words_identical"] for r in results),
               "pools_equal": pools_equal, "manifest_environment": env,
               "replay_environment": ins.environment(env["device"])}
    (OUT / "replay.json").write_text(json.dumps({"summary": summary, "results": results},
                                                indent=2, ensure_ascii=False))
    print(f"phrases identiques : {summary['sentences_identical']}/{len(results)} ; mots identiques : "
          f"{summary['words_identical']}/{len(results)} ; réservoirs identiques : {pools_equal}")
    if (summary["sentences_identical"] != len(results) or summary["words_identical"] != len(results)
            or not pools_equal):
        raise SystemExit("le rejeu ne retrouve pas toutes les mesures")


if __name__ == "__main__":
    main()
