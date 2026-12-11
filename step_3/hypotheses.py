"""Étape 3 — les hypothèses à tester, sous forme de données (doc/PLAN.md, étape 3).

Tout ce fichier a été écrit avant le premier résultat d'intervention. Il reprend mot pour mot les
décisions du plan :
- H2, l'hypothèse tirée de l'étape 2 : 8 unités « composant × rôle de position » ;
- les prédictions P1 à P4, tirées de la synthèse de l'étape 2 ;
- la règle qui choisira H3 d'après les effets mesurés, et les réglages des mesures d'ensemble.

Le code qui évalue ces hypothèses (circuits.py, report.py) ne contient aucune de ces valeurs.
"""

# H2 : chaque unité est un couple (composant, rôle de position). Les noms des composants sont ceux
# de `instrument.components` ; les rôles sont ceux de `interventions.ROLES`.
H2 = [
    # L'attention 8 transporte la différence vers le mot de la question.
    ("trunk.8.attn", "question"),
    # L'attention 10 la transporte vers les marqueurs (et les textes des options).
    ("trunk.10.attn", "marqueurs"),
    ("trunk.10.attn", "options"),
    # Les couches suivantes l'amplifient aux marqueurs.
    ("trunk.12.attn", "marqueurs"),
    ("trunk.14.attn", "marqueurs"),
    ("trunk.14.mlp", "marqueurs"),
    ("trunk.15.mlp", "marqueurs"),
    # Le premier MLP de la tête de décision, aux marqueurs.
    ("head.0.mlp", "marqueurs"),
]

# Prédictions, évaluées par report.py sur chaque jeu, en médiane sur les paires concernées.
# Chaque prédiction est une donnée : son type ("kind") dit comment l'évaluer.
# - "greater" : aux coupes indiquées, la médiane de D au rôle "role" dépasse celle au rôle "than" ;
# - "at_least" : aux coupes indiquées, la médiane de D au rôle "role" atteint "threshold" ;
# - "top_head" : parmi les têtes de "component", la tête "head" a la plus grande médiane de D au rôle "role".
# "pairs" : "contexte" pour les seules paires où le contexte change, "toutes" sinon.
PREDICTIONS = [
    {"id": "P1", "kind": "greater", "pairs": "contexte",
     "cuts": ["trunk.9.resid_pre", "trunk.10.resid_pre"], "role": "question", "than": "modifiés",
     "text": "À l'entrée des couches 9 et 10, restaurer la question restaure plus de Δm que restaurer "
             "les tokens modifiés (paires où le contexte change)."},
    {"id": "P2", "kind": "at_least", "pairs": "toutes",
     "cuts": ["trunk.11.resid_pre"], "role": "marqueurs", "threshold": 0.5,
     "text": "À l'entrée de la couche 11, restaurer les marqueurs restaure au moins 50 % de Δm."},
    {"id": "P3", "kind": "top_head", "pairs": "toutes",
     "component": "trunk.10.attn", "head": 6, "role": "marqueurs",
     "text": "Parmi les 16 têtes de l'attention 10, la tête 6 a le plus grand effet de débruitage "
             "aux marqueurs."},
    {"id": "P4", "kind": "at_least", "pairs": "toutes",
     "cuts": ["trunk.8.resid_pre"], "role": "modifiés", "threshold": 0.5,
     "text": "Avant l'attention 8 (entrée de la couche 8), restaurer les tokens modifiés restaure au "
             "moins 50 % de Δm."},
]

# Règle de H3 : le plus court début du classement (N médian décroissant, puis D médian) dont la
# suffisance médiane sur le jeu de sélection atteint ce seuil.
SUFFICIENCY_TARGET = 0.80

# Spécificité : nombre d'ensembles aléatoires de même taille, et graine du tirage.
RANDOM_SETS = 100
SEED = 0

# Localisation contrefactuelle : seuil de la moitié de Δm.
HALF = 0.5

# Seuil de signification de l'étape 1 (bruit de 5,1e-5 sur la métrique) : un effet plus petit, en
# unités de métrique, n'est pas interprété (accord des signes entre attribution et intervention).
SIGNIFICANCE = 1e-4
