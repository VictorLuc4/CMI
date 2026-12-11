"""Étape 8, tâche 8.2 — les deux explications de chaque décision du jeu version 2, et le manifeste.

Pour chaque décision :
- l'explication par phrase et quatre de ses mesures (explain_sentences.py) ;
- l'explication par mot de l'étape 7 et quatre de ses mesures (explain_words.py), pour comparer.
Le manifeste contient tout ce qu'il faut pour rejouer les mesures sans relire `cases.py` (modèle,
révision, environnement, version et empreinte du jeu, entrées, réservoirs, graines, paramètres,
seuils).

Sorties : step_8/outputs/manifest.json et step_8/outputs/measures.json.
Lancement : uv run step_8/measure.py
"""

# hashlib : empreinte SHA-256 du fichier de données ; json, pathlib, time : sorties et durée.
import hashlib
import json
import time
from pathlib import Path

# Données, paramètres, éléments, explications et instrumentation de l'étape.
import cases
import claims
import elements as el
import explain_sentences as es
import explain_words as ew
import instrument as ins

# Dossiers de l'étape et des sorties.
HERE = Path(__file__).parent
OUT = HERE / "outputs"


def main():
    device = ins.REFERENCE_DEVICE
    model = ins.load_model(device)
    decisions = el.decisions(cases.GROUPS)
    # Réservoirs de remplacement, tirés des entrées du jeu : mots (explication par mot) et
    # phrases avec leur groupe (explication par phrase).
    word_pool = el.pool(model, decisions)
    sentence_pool = el.sentence_pool(decisions)
    # Manifeste : écrit avant les mesures, il ne dépend que des données et des paramètres.
    manifest = {
        "environment": ins.environment(device),
        "reference_version": cases.VERSION,
        "cases_sha256": hashlib.sha256((HERE / "cases.py").read_bytes()).hexdigest(),
        "parameters": {"top_k": claims.TOP_K, "sentence_k": claims.SENTENCE_K, "draws": claims.DRAWS,
                       "seed": claims.SEED, "substitutions": claims.SUBSTITUTIONS,
                       "effect_floor": el.EFFECT_FLOOR},
        "thresholds": {"mots": claims.THRESHOLDS, "phrases": claims.SENTENCE_THRESHOLDS},
        "word_pool": word_pool,
        "sentence_pool": sentence_pool,
        "decisions": decisions,
    }
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False))
    # Les deux explications, décision par décision.
    by_sentence, by_word, start = [], [], time.time()
    for d in decisions:
        by_sentence.append(es.explain(model, d, sentence_pool))
        by_word.append(ew.explain(model, d, word_pool))
        print(f"{d['id']}: {time.time() - start:.0f} s", flush=True)
    (OUT / "measures.json").write_text(json.dumps(
        {"environment": ins.environment(device), "sentences": by_sentence, "words": by_word},
        indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
