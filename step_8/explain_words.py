"""Étape 8 — l'explication **par mot** d'une décision et ses mesures, pour comparaison.

Recopié de `step_7/explain.py` sans changement de méthode : l'étape 8 réévalue l'explication par
mot sur le jeu version 2, pour la comparer à l'explication par phrase (explain_sentences.py).

Ce module ne lit aucune donnée : il reçoit une décision (contexte, question) et le réservoir de
mots de remplacement. C'est ce qui permet à replay.py de tout recalculer à partir du manifeste.

Pour une décision de score m (= z_true − z_false) et de réponse de signe s (+1 oui, −1 non) :
1. L'explication de l'étape 6, sans changement : poids de chaque mot par retrait et par masquage,
   statut, rôle du contexte, bascule. Ses **facteurs cités** C sont les k = min(3, n) mots établis
   les plus lourds qui poussent vers la réponse.
2. Quatre des cinq mesures de fidélité (la stabilité, qui compare les paraphrases d'un groupe,
   est calculée par report.py) :
   - suffisance  S = s · m(seulement C) / |m| ;
   - nécessité   N = s · (m − m(x sans C)) / |m| ;
   - spécificité p : retirer C contre 100 retraits de k mots au hasard ;
   - prédiction : part des mots de C dont le remplacement par d'autres mots fait reculer le score.
   Le recul sous remplacement est aussi mesuré pour les mots non cités : c'est la base.
"""

# random : tirages du contrôle et des remplacements.
import random

# Instrumentation, éléments et paramètres de l'étape.
import claims
import elements as el
import instrument as ins


def weigh(model, ids: list[int], q, m0: float, positions: list[int]) -> dict:
    """Les deux poids d'un groupe de positions (retrait, masquage), et leur statut."""
    w_removal = m0 - el.score(model, el.removed(ids, positions), q)["metric"]
    w_mask = m0 - el.score(model, el.masked(model, ids, positions), q)["metric"]
    return {"w_removal": w_removal, "w_mask": w_mask, "status": el.status(w_removal, w_mask)}


def explain(model, decision: dict, pool: list[str]) -> dict:
    """Toutes les mesures d'une décision. `pool` : mots de remplacement (elements.pool)."""
    question = ins.question_of(decision["question"])
    ids, markers, q = ins.encode(model, decision["state"], question)
    rows = ins.annotate(model, ids, markers)
    # Score et réponse de la décision d'origine. s = +1 si la réponse est oui, -1 si non.
    base = el.score(model, ids, q)
    m0 = base["metric"]
    s = 1 if m0 > 0 else -1
    # Éléments : mots, phrases du contexte, question, contexte.
    word_list = el.words(model, rows)
    sentence_list = el.sentences(model, rows, word_list)
    state_pos = el.segment_positions(rows, "state")
    question_pos = el.segment_positions(rows, "question")
    # Rôle du contexte : score sans aucun jeton de contexte (= API sur un contexte vide, verify.py).
    if state_pos:
        empty = el.score(model, el.removed(ids, state_pos), q)
        context = {**weigh(model, ids, q, m0, state_pos), "empty_metric": empty["metric"],
                   "empty_probs": empty["probs"], "flips": (empty["metric"] > 0) != (m0 > 0)}
    else:
        context = None
    question_weight = weigh(model, ids, q, m0, question_pos)
    for sentence in sentence_list:
        sentence.update(weigh(model, ids, q, m0, sentence["positions"]))
    for i, w in enumerate(word_list):
        w["index"] = i
        w.update(weigh(model, ids, q, m0, w["positions"]))
        # Le mot poussait-il vers la réponse donnée ? (signe du poids par retrait)
        w["toward"] = w["w_removal"] * s > 0
    # Facteurs cités : mots établis qui poussent vers la réponse, du plus lourd au plus léger.
    support = sorted([w for w in word_list if w["status"] == "etabli" and w["toward"]],
                     key=lambda w: -abs(w["w_removal"]))
    k = min(claims.TOP_K, len(support))
    cited = support[:k]
    cited_pos = [p for w in cited for p in w["positions"]]
    # Mesures de fidélité ; sans facteur cité, elles ne sont pas mesurables.
    fidelity = {"k": k, "cited": [w["index"] for w in cited]}
    if k > 0:
        # Suffisance : on ne garde, du contexte et de la question, que les jetons des facteurs cités.
        others = [p for p in state_pos + question_pos if p not in set(cited_pos)]
        only = el.score(model, el.removed(ids, others), q)["metric"]
        fidelity["only_metric"] = only
        fidelity["suffisance"] = s * only / abs(m0)
        # Nécessité : on retire les facteurs cités. `joint_drop` est le recul vers l'autre réponse.
        joint = s * (m0 - el.score(model, el.removed(ids, cited_pos), q)["metric"])
        fidelity["joint_drop"] = joint
        fidelity["summed_drop"] = s * sum(w["w_removal"] for w in cited)
        fidelity["necessite"] = joint / abs(m0)
        # Spécificité : le même retrait, pour k mots tirés au hasard (graine fixée).
        rng = random.Random(claims.SEED)
        draws = []
        for _ in range(claims.DRAWS):
            pick = rng.sample(range(len(word_list)), k)
            pos = [p for i in pick for p in word_list[i]["positions"]]
            draws.append(s * (m0 - el.score(model, el.removed(ids, pos), q)["metric"]))
        fidelity["random_drops"] = draws
        fidelity["specificite"] = (1 + sum(d >= joint for d in draws)) / (claims.DRAWS + 1)
    else:
        for name in ("suffisance", "necessite", "specificite"):
            fidelity[name] = None
    # Remplacement : pour chaque mot fait de lettres ou de chiffres, 10 mots du réservoir à sa place.
    # Recul moyen vers l'autre réponse : s · (m0 − moyenne des scores après remplacement).
    rng = random.Random(claims.SEED)
    for w in word_list:
        if not any(c.isalnum() for c in w["text"]):
            w["substitution"] = None
            continue
        candidates = [x for x in pool if x.lower() != w["text"].lower()]
        picks = rng.sample(candidates, claims.SUBSTITUTIONS)
        scores = [el.score(model, el.substituted(model, ids, w["positions"], x), q)["metric"] for x in picks]
        w["substitution"] = {"words": picks, "metrics": scores,
                             "drop": s * (m0 - sum(scores) / len(scores))}
    # Prédiction : part des facteurs cités (testables) dont le remplacement fait reculer le score.
    testable = [w for w in cited if w["substitution"] is not None]
    fidelity["prediction"] = (sum(w["substitution"]["drop"] > 0 for w in testable) / len(testable)
                              if testable else None)
    # Bascule : retrait cumulé des mots qui soutiennent la réponse, jusqu'au changement de réponse.
    removed_pos, flip = [], {"words": [], "flipped": False, "metric": m0}
    for w in support:
        removed_pos += w["positions"]
        flip["words"].append(w["index"])
        flip["metric"] = el.score(model, el.removed(ids, removed_pos), q)["metric"]
        if (flip["metric"] > 0) != (m0 > 0):
            flip["flipped"] = True
            break
    return {
        **decision,
        "metric": m0,
        "probs": base["probs"],
        "answer": "oui" if m0 > 0 else "non",
        "context": context,
        "question_weight": question_weight,
        "sentences": sentence_list,
        "words": word_list,
        "fidelity": fidelity,
        "flip": flip,
    }
