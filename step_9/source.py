"""Étape 9 — les décisions à rattacher au calcul interne, lues dans les sorties figées de l'étape 8.

L'étape 8 n'est pas importée : on lit ses fichiers de résultats (comme l'étape 5 lisait ceux de
l'étape 4). Pour chaque décision, on garde ce dont l'étape 9 a besoin : l'entrée, la phrase citée
(indice, texte, positions), le score et le poids par masquage mesurés à l'étape 8, et le verdict
de fiabilité de l'explication par phrase. verify.py recalcule ces nombres et contrôle qu'ils sont
identiques au bit près.

verify.py, measure.py et report.py utilisent ce module. replay.py ne le lit pas : il repart du manifeste.
"""

# json : lecture des sorties de l'étape 8. Path : chemins des fichiers.
import json
from pathlib import Path

# Chemins des sorties de l'étape 8, fixés dans claims.py.
import claims

# Racine du projet : le dossier parent de step_9/.
ROOT = Path(__file__).resolve().parent.parent


def decisions() -> list[dict]:
    """Les 36 décisions de l'étape 8, dans leur ordre, avec la phrase citée et le verdict.

    `cited` vaut None si l'étape 8 n'a cité aucune phrase (aucune phrase établie ne poussait vers
    la réponse) : ces décisions n'ont pas de paire à construire.
    """
    measures = json.loads((ROOT / claims.STEP8_MEASURES).read_text())["sentences"]
    report = json.loads((ROOT / claims.STEP8_REPORT).read_text())["decisions"]
    # Verdict de l'explication par phrase, par identifiant de décision.
    verdicts = {r["id"]: r["sentence_verdict"] for r in report}
    out = []
    for d in measures:
        # Phrase citée : la première (et seule, k = 1) de la liste `cited` de l'étape 8.
        cited = None
        if d["fidelity"]["cited"]:
            sentence = d["sentences"][d["fidelity"]["cited"][0]]
            cited = {"index": sentence["index"], "text": sentence["text"], "positions": sentence["positions"],
                     "fact": sentence["fact"], "role": sentence["role"], "w_mask": sentence["w_mask"]}
        out.append({
            "id": d["id"], "group": d["group"], "domain": d["domain"],
            "state": d["state"], "question": d["question"],
            "answer": d["answer"], "metric": d["metric"],
            "cited": cited,
            "reliable": verdicts[d["id"]]["reliable"],
        })
    return out


def justification(decision_id: str) -> str:
    """Le texte de la justification par phrase de l'étape 8, tel qu'il a été écrit."""
    return (ROOT / claims.STEP8_JUSTIFICATIONS / f"{decision_id}.md").read_text()
