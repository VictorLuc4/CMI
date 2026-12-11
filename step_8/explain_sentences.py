"""Étape 8 — l'explication **par phrase** d'une décision, et quatre de ses cinq mesures de fidélité.

Ce module ne lit aucune donnée : il reçoit une décision et le réservoir de phrases de
remplacement. C'est ce qui permet à replay.py de tout recalculer à partir du manifeste.

Pour une décision de score m (= z_true − z_false) et de réponse de signe s (+1 oui, −1 non) :
1. L'explication : poids de chaque phrase du contexte par retrait et par masquage, statut et sens
   (règles de l'étape 6), rôle du contexte, poids de la question, bascule. Le **facteur cité** C
   est la phrase établie la plus lourde (poids par retrait) qui pousse vers la réponse. La question
   n'est pas un facteur : c'est ce qui est demandé.
2. Les mesures (la stabilité, qui compare les paraphrases, est calculée par report.py) :
   - suffisance  S = s · m(contexte réduit à C) / |m|, la question restant entière ;
   - nécessité   N = s · (m − m(x sans C)) / |m| ;
   - spécificité = max sur les autres phrases j de s · w_R(j), divisé par s · w_R(C) : le recul de la
     meilleure autre phrase, rapporté à celui de la phrase citée (une marge) ;
   - prédiction : C remplacée par 10 phrases d'autres groupes ; juste (1) si le recul moyen est
     positif, fausse (0) sinon. Le même remplacement est mesuré pour les phrases non citées (base).
"""

# random : tirage des phrases de remplacement.
import random

# Paramètres, éléments et instrumentation de l'étape.
import claims
import elements as el
import instrument as ins


def weigh(model, ids: list[int], q, m0: float, positions: list[int]) -> dict:
    """Les deux poids d'un groupe de positions (retrait, masquage), et leur statut."""
    w_removal = m0 - el.score(model, el.removed(ids, positions), q)["metric"]
    w_mask = m0 - el.score(model, el.masked(model, ids, positions), q)["metric"]
    return {"w_removal": w_removal, "w_mask": w_mask, "status": el.status(w_removal, w_mask)}


def explain(model, decision: dict, sentence_pool: list[list[str]]) -> dict:
    """L'explication par phrase d'une décision et ses mesures. `sentence_pool` : [groupe, phrase]."""
    question = ins.question_of(decision["question"])
    ids, markers, q = ins.encode(model, decision["state"], question)
    rows = ins.annotate(model, ids, markers)
    # Score et réponse. s = +1 si la réponse est oui, -1 si non.
    base = el.score(model, ids, q)
    m0 = base["metric"]
    s = 1 if m0 > 0 else -1
    # Phrases du contexte, découpées par la règle de l'étape 6 (verify.py contrôle qu'elles
    # coïncident avec celles des données).
    sentence_list = el.sentences(model, rows, el.words(model, rows))
    if len(sentence_list) != len(decision["facts"]):
        raise ValueError(f"{decision['id']} : {len(sentence_list)} phrases découpées, "
                         f"{len(decision['facts'])} dans les données")
    state_pos = el.segment_positions(rows, "state")
    question_pos = el.segment_positions(rows, "question")
    # Rôle du contexte : score sans aucun jeton de contexte.
    empty = el.score(model, el.removed(ids, state_pos), q)
    context = {**weigh(model, ids, q, m0, state_pos), "empty_metric": empty["metric"],
               "empty_probs": empty["probs"], "flips": (empty["metric"] > 0) != (m0 > 0)}
    question_weight = weigh(model, ids, q, m0, question_pos)
    # Poids de chaque phrase ; on lui attache son fait et son rôle (données, pour le rapport).
    for sentence, fact, role in zip(sentence_list, decision["facts"], decision["roles"]):
        sentence.update(weigh(model, ids, q, m0, sentence["positions"]))
        sentence["fact"], sentence["role"] = fact, role
        # La phrase poussait-elle vers la réponse donnée ? (signe du poids par retrait)
        sentence["toward"] = sentence["w_removal"] * s > 0
    # Facteur cité : la phrase établie la plus lourde qui pousse vers la réponse.
    support = sorted([x for x in sentence_list if x["status"] == "etabli" and x["toward"]],
                     key=lambda x: -abs(x["w_removal"]))
    cited = support[:claims.SENTENCE_K]
    fidelity = {"k": len(cited), "cited": [x["index"] for x in cited]}
    if cited:
        c = cited[0]
        # Suffisance : le contexte réduit à la phrase citée ; la question reste entière.
        others = [p for x in sentence_list if x["index"] != c["index"] for p in x["positions"]]
        only = el.score(model, el.removed(ids, others), q)["metric"]
        fidelity["only_metric"] = only
        fidelity["suffisance"] = s * only / abs(m0)
        # Nécessité : retrait de la phrase citée ; son recul est s · w_R(C).
        recul = s * c["w_removal"]
        fidelity["necessite"] = recul / abs(m0)
        # Spécificité : recul de la meilleure autre phrase, rapporté à celui de la phrase citée.
        alternatives = [s * x["w_removal"] for x in sentence_list if x["index"] != c["index"]]
        fidelity["best_alternative"] = max(alternatives)
        fidelity["specificite"] = max(alternatives) / recul
    else:
        for name in ("suffisance", "necessite", "specificite"):
            fidelity[name] = None
    # Remplacement de chaque phrase par 10 phrases d'autres groupes ; recul moyen vers l'autre réponse.
    rng = random.Random(claims.SEED)
    candidates = [text for group, text in sentence_pool if group != decision["group"]]
    for x in sentence_list:
        picks = rng.sample(candidates, claims.SUBSTITUTIONS)
        scores = [el.score(model, el.substituted(model, ids, x["positions"], p), q)["metric"] for p in picks]
        x["substitution"] = {"sentences": picks, "metrics": scores,
                             "drop": s * (m0 - sum(scores) / len(scores))}
    # Prédiction : le remplacement de la phrase citée fait-il reculer le score ?
    fidelity["prediction"] = (sum(x["substitution"]["drop"] > 0 for x in cited) / len(cited)) if cited else None
    # Bascule : retrait cumulé des phrases qui soutiennent la réponse.
    removed_pos, flip = [], {"sentences": [], "flipped": False, "metric": m0}
    for x in support:
        removed_pos += x["positions"]
        flip["sentences"].append(x["index"])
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
        "fidelity": fidelity,
        "flip": flip,
    }
