"""Étape 4 — ce qui est fixé avant toute mesure de l'étape (doc/PLAN.md, étape 4).

Tout ce fichier est une donnée :
- H3, recopié du résultat de l'étape 3, sert de comparaison et non de liste de candidats ;
- HEAD_COMPONENTS nomme les attentions dont les arêtes sont aussi mesurées tête par tête ;
- les prédictions P1 à P4 ;
- les constantes des mesures.

Le code qui évalue ces données (circuit.py, edges.py, report.py) ne contient aucune de ces valeurs.
"""

# H3 de l'étape 3, dans l'ordre de son classement : le plus court préfixe du classement par
# nécessité médiane dont la suffisance médiane sur la sélection atteint 80 %. 77 unités.
# Le circuit de cette étape est cherché parmi les 216, pas dans cette liste.
H3 = [
    "head.0.mlp@marqueurs",
    "trunk.4.mlp@modifiés",
    "trunk.10.attn@marqueurs",
    "trunk.15.mlp@marqueurs",
    "trunk.14.mlp@marqueurs",
    "trunk.8.attn@question",
    "trunk.14.attn@marqueurs",
    "head.1.mlp@marqueurs",
    "trunk.0.mlp@modifiés",
    "trunk.9.conv@question",
    "trunk.10.mlp@marqueurs",
    "trunk.9.mlp@question",
    "trunk.13.mlp@marqueurs",
    "trunk.12.attn@marqueurs",
    "trunk.8.mlp@question",
    "trunk.10.attn@options",
    "trunk.11.mlp@marqueurs",
    "trunk.10.mlp@question",
    "trunk.10.mlp@options",
    "trunk.12.mlp@marqueurs",
    "trunk.8.attn@modifiés",
    "trunk.10.attn@question",
    "trunk.7.mlp@modifiés",
    "trunk.8.attn@options",
    "trunk.11.conv@marqueurs",
    "trunk.11.mlp@question",
    "trunk.6.mlp@modifiés",
    "trunk.10.attn@délimiteurs",
    "head.0.attn@marqueurs",
    "trunk.12.attn@question",
    "trunk.5.attn@question",
    "trunk.13.mlp@question",
    "trunk.8.mlp@options",
    "trunk.11.conv@question",
    "trunk.5.attn@contexte",
    "trunk.13.conv@marqueurs",
    "trunk.7.conv@modifiés",
    "trunk.6.mlp@question",
    "trunk.7.mlp@question",
    "trunk.9.mlp@options",
    "trunk.7.mlp@contexte",
    "trunk.5.mlp@question",
    "trunk.10.mlp@délimiteurs",
    "trunk.12.mlp@question",
    "trunk.11.mlp@options",
    "trunk.12.mlp@délimiteurs",
    "trunk.9.mlp@contexte",
    "trunk.9.mlp@modifiés",
    "trunk.5.mlp@modifiés",
    "trunk.13.mlp@délimiteurs",
    "trunk.1.mlp@modifiés",
    "trunk.15.conv@marqueurs",
    "trunk.5.attn@modifiés",
    "trunk.2.mlp@modifiés",
    "trunk.9.conv@modifiés",
    "trunk.4.mlp@question",
    "trunk.8.mlp@contexte",
    "trunk.8.attn@contexte",
    "trunk.13.mlp@options",
    "trunk.13.conv@question",
    "trunk.7.conv@question",
    "head.1.attn@marqueurs",
    "trunk.11.conv@options",
    "trunk.8.mlp@modifiés",
    "trunk.2.attn@modifiés",
    "trunk.11.mlp@délimiteurs",
    "trunk.2.mlp@question",
    "trunk.4.conv@question",
    "trunk.14.attn@options",
    "trunk.13.conv@délimiteurs",
    "trunk.9.conv@délimiteurs",
    "trunk.0.conv@contexte",
    "trunk.3.conv@modifiés",
    "trunk.5.mlp@délimiteurs",
    "trunk.15.mlp@options",
    "trunk.15.mlp@délimiteurs",
    "trunk.1.mlp@contexte",
]

# Attentions dont on mesure aussi chaque tête, à la place du composant entier.
# L'étape 3 a montré qu'une tête de l'attention 10 porte l'effet, et qu'aucune tête de
# l'attention 8 ne dépasse 20 % : celle-ci reste un composant entier. Le code ne contient
# pas ce choix, seulement cette liste.
HEAD_COMPONENTS = ["trunk.10.attn"]

# Prédictions évaluées par report.py. "pairs" : "contexte" pour les paires dont le contexte
# change, "toutes" sinon. "kind" dit comment trancher.
PREDICTIONS = [
    {"id": "P1", "kind": "top_sender", "pairs": "toutes", "effect": "N", "among": "H3",
     "sender": "head.0.mlp@marqueurs", "receiver": "décision",
     "text": "Parmi les unités de H3, head.0.mlp@marqueurs a le plus grand effet direct N vers la décision."},
    {"id": "P2", "kind": "greater_edge", "pairs": "contexte", "effect": "D",
     "edge": ["trunk.8.attn@question", "trunk.10.attn@marqueurs"],
     "than": ["trunk.8.attn@modifiés", "trunk.10.attn@marqueurs"],
     "text": "Sur les paires où le contexte change, l'arête de l'attention 8 à la question vers "
             "l'attention 10 aux marqueurs a un plus grand D que la même arête partie des tokens modifiés."},
    {"id": "P3", "kind": "top_head", "pairs": "toutes", "effect": "D",
     "component": "trunk.10.attn", "head": 6, "role": "marqueurs", "receiver": "head.0.mlp@marqueurs",
     "text": "Parmi les têtes de l'attention 10, la tête 6 a le plus grand D sur l'arête qui va "
             "de la tête, aux marqueurs, vers head.0.mlp@marqueurs."},
    {"id": "P4", "kind": "smaller_circuit", "pairs": "selection",
     "text": "Le circuit glouton atteint 80 % de suffisance médiane sur la sélection avec "
             "strictement moins d'unités que H3."},
]

# Paires dont on mesure les arêtes. Le circuit, lui, est mesuré sur les 35 paires.
# Liste fixée le 24 novembre 2026, une fois ces 11 fichiers écrits, pas avant.
# Quatre paires ne donnent pas le même constat : l'arête de P2 change de sens selon la paire,
# et la tête en tête de P3 aussi. Ces 11 couvrent le texte, le JSON, un changement de question
# et des Δm petits. On n'en retire aucune. Les 5 paires de sélection restantes et les 19 du
# test ne sont pas mesurées : elles répètent ce partage, pour environ 25 minutes chacune.
EDGE_PAIRS = [
    "sky",
    "drink",
    "fever",
    "door",
    "light",
    "age",
    "order",
    "city",
    "basket",
    "ask_drink",
    "ask_day",
]

# Suffisance médiane à atteindre sur la sélection pour arrêter la règle gloutonne.
SUFFICIENCY_TARGET = 0.80

# Spécificité : nombre d'ensembles aléatoires de même taille, et graine du tirage.
RANDOM_SETS = 100
SEED = 0

# Seuil de l'étape 1 : en dessous de 1e-4 en unités de métrique, l'effet n'est pas interprété.
SIGNIFICANCE = 1e-4

# En dessous de cet |Δm|, diviser un écart de métrique par Δm n'a pas de sens (même seuil qu'aux étapes 2 et 3).
MIN_ABS_DELTA = 0.01
