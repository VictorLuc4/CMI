"""Étape 9 — ce qui est fixé avant toute mesure de l'étape (doc/PLAN.md, étape 9).

Tout ce fichier est une donnée : les paramètres des mesures, les seuils et les prédictions P1 à P5.
Le code qui les évalue (measure.py, report.py) ne contient aucune de ces valeurs.
"""

# Sorties figées de l'étape 8, d'où viennent les décisions, leur phrase citée et leur verdict.
# Chemins relatifs à la racine du projet ; source.py les résout depuis son propre dossier.
STEP8_MEASURES = "step_8/outputs/measures.json"
STEP8_REPORT = "step_8/outputs/report.json"
STEP8_JUSTIFICATIONS = "step_8/outputs/justifications"

# Règle gloutonne : suffisance à atteindre pour arrêter l'ajout d'unités (la même qu'à l'étape 4).
SUFFICIENCY_TARGET = 0.80

# Spécificité : nombre d'ensembles aléatoires de même taille, graine du tirage, seuil de la valeur p.
RANDOM_SETS = 100
SEED = 0
P_VALUE = 0.05

# En dessous de cet |Δm|, diviser un écart de score par Δm n'a pas de sens (seuil des étapes 2 à 4).
MIN_ABS_DELTA = 0.01

# Seuil de l'étape 1 : en dessous de 1e-4 en unités de score, un effet n'est pas interprété.
SIGNIFICANCE = 1e-4

# Nombre d'unités nommées dans la justification, pour chaque liste (lecteurs et écritures directes).
TOP_UNITS = 3

# Prédictions, évaluées par report.py.
# P1 : part médiane du modèle couverte par les circuits, au plus COVERAGE_SMALL.
COVERAGE_SMALL = 0.20
# P2 : chaque circuit contient une unité à chacun de ces rôles.
REQUIRED_ROLES = ["citée", "marqueurs"]
# P3 : cette unité est dans au moins RECURRENCE des circuits.
RELAY_UNIT = "head.0.mlp@marqueurs"
RECURRENCE = 2 / 3
# P4 : Jaccard médian intra-domaine > inter-domaine (pas de constante).
# P5 : p ≤ P_VALUE pour au moins SPECIFIC_SHARE des circuits où la spécificité est définie.
SPECIFIC_SHARE = 2 / 3

PREDICTIONS = {
    "P1": "la part médiane du modèle couverte par les circuits est au plus 20 %",
    "P2": "chaque circuit contient au moins une unité au rôle citée et une au rôle marqueurs",
    "P3": "head.0.mlp@marqueurs est dans au moins 2/3 des circuits",
    "P4": "le Jaccard médian entre circuits du même domaine dépasse celui entre domaines différents",
    "P5": "là où elle est définie, la spécificité donne p ≤ 0,05 pour au moins 2/3 des circuits",
}
