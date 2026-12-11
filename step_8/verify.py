"""Étape 8, tâche 8.1 — exactitude de l'instrumentation et du découpage, pour chaque décision.

Recopié de `step_7/verify.py`, avec un quatrième contrôle : le découpage en phrases de l'étape 6
retrouve exactement les phrases du dossier, telles qu'écrites dans les données.

Trois contrôles numériques, tous au bit près (égalité exacte des nombres flottants, aucune tolérance) :
1. la boucle recopiée redonne les probabilités de l'API publique ;
2. une séquence où l'on ne retire ni ne masque rien redonne le même score ;
3. retirer tous les jetons du contexte donne exactement la séquence que produit l'API pour un
   contexte vide, et le même score que l'API sur ce contexte vide.
Le troisième contrôle garantit que le « score sans contexte » de measure.py est bien celui que
l'API donnerait si l'on posait la question sans contexte.

Sortie : step_8/outputs/verify.json. Le script échoue si un contrôle échoue.
Lancement : uv run step_8/verify.py
"""

# json : écrire le résultat ; pathlib : chemins de fichiers.
import json
from pathlib import Path

# torch : désactiver le gradient.
import torch

# Données, instrumentation et éléments de l'étape.
import cases
import elements as el
import instrument as ins

# Dossier des sorties de l'étape.
OUT = Path(__file__).parent / "outputs"


def check(model, decision: dict) -> dict:
    """Les trois contrôles pour une décision ; renvoie un dictionnaire de booléens et de valeurs."""
    question = ins.question_of(decision["question"])
    # Séquence d'origine et positions des marqueurs.
    ids, markers, q = ins.encode(model, decision["state"], question)
    # Contrôle 1 : boucle recopiée contre API publique, mêmes probabilités au bit près.
    with torch.no_grad():
        loop = ins.forward(model, ids, markers, q)
    api = ins.api_probabilities(model, decision["state"], question)
    loop_equals_api = loop["probs"] == list(api)
    # Contrôle 2 : aucun jeton retiré ni masqué, même séquence et même score.
    base = el.score(model, ids, q)
    untouched = (el.removed(ids, []) == ids and el.masked(model, ids, []) == ids
                 and base["metric"] == float(loop["metric"]))
    # Contrôle 3 : retrait de tout le contexte contre l'API sur un contexte vide.
    rows = ins.annotate(model, ids, markers)
    no_context = el.removed(ids, el.segment_positions(rows, "state"))
    empty_ids, _, _ = ins.encode(model, "", question)
    empty_api = ins.api_probabilities(model, "", question)
    empty_loop = el.score(model, no_context, q)
    context_removal_exact = no_context == empty_ids and empty_loop["probs"] == list(empty_api)
    # Contrôle 4 : les phrases découpées sont celles du dossier, dans le même ordre.
    found = [x["text"] for x in el.sentences(model, rows, el.words(model, rows))]
    split_matches = found == decision["sentence_texts"]
    return {
        "id": decision["id"],
        "loop_equals_api": loop_equals_api,
        "untouched_equals_base": untouched,
        "context_removal_equals_empty_api": context_removal_exact,
        "split_matches_data": split_matches,
        "split": found,
        "api_probs": list(api),
        "empty_api_probs": list(empty_api),
    }


def main():
    # Le modèle sur le device de référence.
    device = ins.REFERENCE_DEVICE
    model = ins.load_model(device)
    # Les contrôles, décision par décision.
    results = [check(model, d) for d in el.decisions(cases.GROUPS)]
    keys = ["loop_equals_api", "untouched_equals_base", "context_removal_equals_empty_api", "split_matches_data"]
    # Bilan : nombre de décisions qui passent chaque contrôle.
    summary = {k: sum(r[k] for r in results) for k in keys}
    summary["decisions"] = len(results)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "verify.json").write_text(json.dumps(
        {"environment": ins.environment(device), "summary": summary, "results": results},
        indent=2, ensure_ascii=False))
    for k in keys:
        print(f"{k}: {summary[k]}/{len(results)}")
    # Un seul échec suffit à arrêter : la suite de l'étape repose sur ces quatre contrôles.
    failed = [r["id"] for r in results if not all(r[k] for k in keys)]
    if failed:
        raise SystemExit(f"contrôles d'exactitude en échec : {failed}")


if __name__ == "__main__":
    main()
