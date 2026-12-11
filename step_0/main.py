"""Étape 0 : charger d1-omni-600M en local et lui poser des questions oui/non triviales.

Aucune instrumentation ici : on vérifie seulement que le modèle tourne et qu'il répond
de façon cohérente sur des cas évidents. Ce sera notre point de référence pour la suite.

Lancement, depuis la racine du projet : `uv run step_0/main.py`
"""

# torch : bibliothèque de calcul tensoriel sur laquelle le modèle est construit.
import torch

# AutoModel : charge n'importe quel modèle du Hub Hugging Face à partir de son nom.
from transformers import AutoModel

# Identifiant du modèle sur le Hub Hugging Face.
MODEL_ID = "LiquidAI/d1-omni-600M"

# Révision exacte (commit) du dépôt du modèle. On l'épingle pour deux raisons :
# - reproductibilité : mêmes poids et même code à chaque exécution ;
# - sécurité : `trust_remote_code=True` exécute du code Python téléchargé, on fige donc la version relue.
REVISION = "02b55d7076f15129e59ab3f94783f32c4b088674"

# Choix du matériel de calcul : GPU Apple Silicon (MPS) s'il est disponible, sinon CPU.
DEVICE = "mps" if torch.backends.mps.is_available() else "cpu"

# Précision float32 : le modèle a été entraîné en float32. On garde la pleine précision
# pour que les futures mesures (activations, gradients) ne soient pas bruitées par des arrondis.
DTYPE = torch.float32

# Les cas à évaluer. Ce sont des données : le code plus bas ne dépend pas de leur contenu.
# Chaque cas associe :
# - "state" : le contexte, c'est-à-dire le texte sur lequel le modèle doit raisonner ;
# - "question" : la question oui/non posée sur ce contexte.
# Le second cas contredit les connaissances générales : il teste si le contexte l'emporte.
CASES = [
    {"state": "The sky is blue.", "question": "Is the sky blue?"},
    {"state": "The sky is green.", "question": "Is the sky blue?"},
]


def main() -> None:
    # Téléchargement (au premier lancement, ~2,4 Go mis en cache dans ~/.cache/huggingface),
    # puis chargement des poids en mémoire.
    # trust_remote_code=True : l'architecture d1 n'est pas intégrée à transformers,
    # son code (modeling_d1.py, encoder.py, ...) est fourni dans le dépôt du modèle.
    model = AutoModel.from_pretrained(MODEL_ID, revision=REVISION, trust_remote_code=True, dtype=DTYPE)

    # Déplacement des poids sur le matériel choisi (MPS ou CPU).
    model = model.to(DEVICE)

    # Mode évaluation : désactive les comportements propres à l'entraînement (dropout, etc.),
    # pour qu'une même entrée produise toujours la même sortie.
    model.eval()

    # Rappel du matériel utilisé, pour situer les résultats.
    print(f"Device : {DEVICE}")

    # On traite les cas un par un, chacun dans sa propre passe forward.
    for case in CASES:
        # La question, au format attendu par d1 :
        # - "type": "noul" signifie une question oui/non (le modèle renvoie la probabilité de "oui") ;
        # - "instructions": la question posée en langage naturel.
        question = {"type": "noul", "instructions": case["question"]}

        # Une seule passe forward, sans génération de texte.
        # `probabilities` renvoie, pour chaque question, sa distribution sur les options.
        # Pour une question "noul", l'ordre est [P(oui), P(non)].
        # On passe une liste d'une seule question, puis [0] récupère le résultat de cette question.
        p_yes, p_no = model.probabilities(case["state"], [question])[0]

        # La décision est l'option la plus probable.
        decision = "yes" if p_yes >= p_no else "no"

        # Affichage de l'entrée, des probabilités et de la décision.
        print()
        print(f"State    : {case['state']}")
        print(f"Question : {case['question']}")
        print(f"P(yes)   : {p_yes:.4f}")
        print(f"P(no)    : {p_no:.4f}")
        print(f"Decision : {decision}")


# Point d'entrée : n'exécute main() que si le fichier est lancé directement (`uv run step_0/main.py`).
if __name__ == "__main__":
    main()
