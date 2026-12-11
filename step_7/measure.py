"""Étape 7, tâche 7.2 — mesures de chaque décision du jeu de référence, et manifeste de rejeu.

Pour chaque décision : l'explication de l'étape 6 et quatre mesures de fidélité (explain.py).
Le script écrit aussi un **manifeste** : tout ce qu'il faut pour rejouer les mesures sans relire
`cases.py` (modèle, révision, environnement, version et empreinte du jeu, entrées, réservoir de
mots, graines, paramètres, seuils).

Sorties : step_7/outputs/manifest.json et step_7/outputs/measures.json.
Lancement : uv run step_7/measure.py
"""

# hashlib : empreinte SHA-256 du fichier de données ; json, pathlib, time : sorties et durée.
import hashlib
import json
import time
from pathlib import Path

# Données, paramètres, éléments, mesures et instrumentation de l'étape.
import cases
import claims
import elements as el
import explain as ex
import instrument as ins

# Dossiers de l'étape et des sorties.
HERE = Path(__file__).parent
OUT = HERE / "outputs"


def main():
    device = ins.REFERENCE_DEVICE
    model = ins.load_model(device)
    decisions = el.decisions(cases.GROUPS)
    # Réservoir de mots de remplacement, tiré des entrées du jeu.
    pool = el.pool(model, decisions)
    # Manifeste : écrit avant les mesures, il ne dépend que des données et des paramètres.
    manifest = {
        "environment": ins.environment(device),
        "reference_version": cases.VERSION,
        "cases_sha256": hashlib.sha256((HERE / "cases.py").read_bytes()).hexdigest(),
        "parameters": {"top_k": claims.TOP_K, "draws": claims.DRAWS, "seed": claims.SEED,
                       "substitutions": claims.SUBSTITUTIONS, "effect_floor": el.EFFECT_FLOOR},
        "thresholds": claims.THRESHOLDS,
        "pool": pool,
        "decisions": decisions,
    }
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False))
    # Mesures, décision par décision.
    results, start = [], time.time()
    for d in decisions:
        results.append(ex.explain(model, d, pool))
        print(f"{d['id']}: {time.time() - start:.0f} s", flush=True)
    (OUT / "measures.json").write_text(json.dumps(
        {"environment": ins.environment(device), "decisions": results}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
