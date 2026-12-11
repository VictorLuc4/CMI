"""Étape 6, tâche 6.2 — poids des éléments de l'entrée sur chaque décision.

Pour chaque décision (une question et son contexte, sans autre texte) :
- le score m = z_true - z_false et la réponse (oui si m > 0) ;
- le score sans contexte, pour dire si le contexte fait basculer la réponse ;
- le poids de chaque élément (contexte, question, phrases du contexte, mots) par deux références :
    w_R = m - m(sans les jetons de l'élément)       (retrait)
    w_M = m - m(jetons de l'élément -> <|pad|>)      (masquage)
  un poids positif poussait vers oui, un poids négatif vers non ;
- le contrôle du classement : retirer ensemble les k mots établis les plus lourds qui poussent
  vers la réponse, comparé au retrait de k mots tirés au hasard (100 tirages, graine 0) ;
- la bascule : retirer ces mots un à un, du plus lourd au moins lourd, jusqu'à ce que la
  réponse change.
Pour les décisions issues d'une paire, on note aussi le mot qui contient le jeton qui différait
dans la paire : il ne sert qu'à la prédiction P1, jamais au calcul des poids.

Sortie : step_6/outputs/weights.json.
Lancement : uv run step_6/weights.py
"""

# json : écrire le résultat ; random : tirages du contrôle ; pathlib : chemins ; time : durée.
import json
import random
import time
from pathlib import Path

# Instrumentation et éléments de l'étape.
import elements as el
import instrument as ins

# Dossier des sorties de l'étape.
OUT = Path(__file__).parent / "outputs"

# Nombre maximal de mots retirés ensemble par le contrôle du classement.
TOP_K = 3

# Nombre de tirages aléatoires du contrôle, et graine du générateur (fixée pour rejouer).
DRAWS = 100
SEED = 0


def weigh(model, ids: list[int], q, m0: float, positions: list[int]) -> dict:
    """Les deux poids d'un groupe de positions, et leur statut."""
    w_removal = m0 - el.score(model, el.removed(ids, positions), q)["metric"]
    w_mask = m0 - el.score(model, el.masked(model, ids, positions), q)["metric"]
    return {"w_removal": w_removal, "w_mask": w_mask, "status": el.status(w_removal, w_mask)}


def changed_words(model, decision: dict, word_list: list[dict]) -> list[int] | None:
    """Indices des mots qui contiennent un jeton différent dans l'autre côté de la paire.

    Les paires sont alignées (mêmes longueurs) : les jetons modifiés sont les positions où les
    deux séquences diffèrent. Renvoie None pour une décision qui ne vient pas d'une paire.
    """
    if decision["pair"] is None:
        return None
    pair = next(p for p in el.cases.SELECTION + el.cases.TEST if p["id"] == decision["pair"])
    other = pair["b" if decision["side"] == "a" else "a"]
    ids, _, _ = ins.encode(model, decision["state"], ins.question_of(decision["question"]))
    other_ids, _, _ = ins.encode(model, other["state"], ins.question_of(other["question"]))
    if len(ids) != len(other_ids):
        raise ValueError(f"la paire {decision['pair']} n'est pas alignée")
    diff = {p for p, (x, y) in enumerate(zip(ids, other_ids)) if x != y}
    return [i for i, w in enumerate(word_list) if diff & set(w["positions"])]


def explain(model, decision: dict) -> dict:
    """Toutes les mesures d'une décision."""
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
    # Score sans contexte : tous les jetons du contexte retirés (= API sur un contexte vide, verify.py).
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
    # Mots établis qui poussent vers la réponse, du plus lourd au plus léger (poids par retrait).
    support = sorted([w for w in word_list if w["status"] == "etabli" and w["toward"]],
                     key=lambda w: -abs(w["w_removal"]))
    k = min(TOP_K, len(support))
    # Contrôle du classement : recul du score vers l'autre réponse, s × (m0 - m'), positif si le
    # retrait éloigne de la réponse donnée.
    if k > 0:
        top = support[:k]
        top_pos = [p for w in top for p in w["positions"]]
        joint = s * (m0 - el.score(model, el.removed(ids, top_pos), q)["metric"])
        rng = random.Random(SEED)
        draws = []
        for _ in range(DRAWS):
            pick = rng.sample(range(len(word_list)), k)
            pos = [p for i in pick for p in word_list[i]["positions"]]
            draws.append(s * (m0 - el.score(model, el.removed(ids, pos), q)["metric"]))
        control = {
            "k": k,
            "top": [w["index"] for w in top],
            "joint_drop": joint,
            "summed_drop": s * sum(w["w_removal"] for w in top),
            "random_drops": draws,
            "p": (1 + sum(d >= joint for d in draws)) / (DRAWS + 1),
        }
    else:
        control = {"k": 0}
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
        **{key: decision[key] for key in ("id", "source", "pair", "side", "state", "question", "decisive")},
        "metric": m0,
        "probs": base["probs"],
        "answer": "oui" if m0 > 0 else "non",
        "context": context,
        "question_weight": question_weight,
        "sentences": sentence_list,
        "words": word_list,
        "control": control,
        "flip": flip,
        "changed_words": changed_words(model, decision, word_list),
    }


def main():
    device = ins.REFERENCE_DEVICE
    model = ins.load_model(device)
    results = []
    start = time.time()
    for decision in el.decisions():
        results.append(explain(model, decision))
        print(f"{decision['id']}: {time.time() - start:.0f} s", flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "weights.json").write_text(json.dumps(
        {"environment": ins.environment(device), "effect_floor": el.EFFECT_FLOOR,
         "top_k": TOP_K, "draws": DRAWS, "seed": SEED, "decisions": results},
        indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
