"""Étape 1 — cas de travail (tâche 1.8 du plan).

Ce sont des données, pas de la logique : aucun script de l'étape ne dépend de leur contenu.
Ils servent à éprouver l'instrumentation sur des entrées variées. Ce n'est pas le jeu de
référence de la DoD §7.

Variété voulue :
- connaissances générales en jeu (ciel) ou non (commande, patient, ticket) ;
- réponses attendues "yes" et "no" ;
- contexte en texte libre ou en JSON ;
- longueurs différentes.
"""

# Chaque cas est un dictionnaire :
# - "id" : nom court et unique, utilisé pour nommer les fichiers de sortie ;
# - "state" : le contexte (texte, ou toute valeur JSON) ;
# - "question" : la question oui/non posée sur ce contexte ;
# - "expected" : la réponse qu'un lecteur humain tirerait du contexte. Elle est purement
#   informative, et aucun critère de l'étape 1 n'en dépend.
CASES = [
    # Le contexte et les connaissances générales vont dans le même sens.
    {"id": "sky_blue", "state": "The sky is blue.", "question": "Is the sky blue?", "expected": "yes"},
    # Le contexte contredit les connaissances générales.
    {"id": "sky_green", "state": "The sky is green.", "question": "Is the sky blue?", "expected": "no"},
    # Seul le contexte permet de répondre, réponse attendue "no".
    {"id": "tea_not_coffee", "state": "Anna ordered tea, not coffee.", "question": "Did Anna order coffee?",
     "expected": "no"},
    # Même phrase avec les deux boissons échangées, réponse attendue "yes".
    {"id": "coffee_not_tea", "state": "Anna ordered coffee, not tea.", "question": "Did Anna order coffee?",
     "expected": "yes"},
    # Contexte JSON : une température élevée.
    {"id": "fever_high", "state": {"patient": "P-102", "temperature_c": 39.2},
     "question": "Does the patient have a fever?", "expected": "yes"},
    # Même contexte JSON avec une température normale.
    {"id": "fever_normal", "state": {"patient": "P-102", "temperature_c": 36.8},
     "question": "Does the patient have a fever?", "expected": "no"},
    # Message client plus long, demande explicite.
    {"id": "refund", "state": "I was charged twice this month, please refund one of them.",
     "question": "Is the customer asking for a refund?", "expected": "yes"},
    # Message client hors sujet par rapport à la question.
    {"id": "password", "state": "My password reset email never arrived.",
     "question": "Is this message about billing?", "expected": "no"},
]

# Paires de cas qui ne diffèrent que par un détail du contexte, avec la même question.
# Elles servent à la première vue brute des divergences (`compare_pairs.py`).
PAIRS = [
    ("sky_blue", "sky_green"),
    ("tea_not_coffee", "coffee_not_tea"),
    ("fever_high", "fever_normal"),
]
