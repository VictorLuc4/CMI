"""Étape 5 — ce qu'une phrase a le droit de dire (doc/PLAN.md, étape 5).

Ce fichier est des données, pas une mesure. Il fixe le squelette des justifications avant
qu'elles soient produites : quelles arêtes peuvent être nommées, quels mots sont interdits,
et les tournures qui accompagnent un nombre.

Lancement : ce module n'est pas un script.
"""

# Séparateur des noms d'arêtes, le même que dans les fichiers de l'étape 4.
ARROW = " -> "

# Seul récepteur qu'une phrase peut citer. Une arête vers un composant compte déjà
# tout ce que le reste du modèle fait ensuite : l'étape 4 a montré qu'on ne l'interprète pas
# comme l'effet de l'émetteur.
DECISION = "décision"

# Fragment interdit dans tout le texte. Il couvre les têtes de l'attention 10
# (trunk.10.attn.h6, et les autres). L'étape 4 n'a pas trouvé d'effet stable à ce grain.
FORBIDDEN_FRAGMENT = "trunk.10.attn.h"

# En dessous de la moitié de l'écart, la phrase dit que l'ensemble n'en porte pas l'essentiel.
# C'est un choix de formulation, repris du compte rendu de l'étape 4. Ce n'est pas un seuil
# de fidélité : l'étape 6 les fixera.
HALF = 0.5


def band_of(share: float, target: float) -> str:
    """La situation d'une suffisance. Le nombre, lui, est toujours écrit à côté."""
    if share < 0:
        return "negatif"
    if share < HALF:
        return "moitie"
    if share < target:
        return "sous_seuil"
    return "seuil"


# Tournures exactes, une par situation de la suffisance. verify.py les retrouve.
BANDS = {
    "negatif": "La part est négative : le remplacement renverse le sens de l'écart.",
    "moitie": "C'est moins de la moitié de l'écart : cet ensemble n'en porte pas l'essentiel.",
    "sous_seuil": "C'est plus de la moitié, et c'est sous le seuil utilisé pour constituer l'ensemble.",
    "seuil": "C'est au moins le seuil utilisé pour constituer l'ensemble.",
}

# Ajoutée quand la part dépasse l'écart entier.
OVERSHOOT = "C'est plus que l'écart entier : le remplacement l'amplifie."

# Phrase fixe : le principe de la réponse, et la limite de l'explication.
PRINCIPLE = (
    "Le modèle ne répond pas par une phrase. Il donne un score : le poids de oui, moins le poids de non. "
    "Un score positif veut dire que oui l'emporte."
)
LIMIT = (
    "Rien ici n'explique un texte pris seul. Les deux textes sont nécessaires à la comparaison."
)
NOT_SMALL = (
    "Ce n'est pas un petit groupe tenu pour responsable de la réponse : "
    "la mesure dit quelle part de l'écart ces composants portent, elle ne dit pas qu'ils sont le plus petit mécanisme."
)
NOT_MEASURED = (
    "Le trajet d'un composant vers un autre n'a pas été mesuré sur cette paire. "
    "Aucune écriture interne précise n'est donc nommée."
)

# Noms techniques que la phrase accompagne d'une périphrase. Les autres restent en nom technique :
# on n'invente pas de description pour un composant que le calcul n'a pas désigné à l'avance.
GLOSS = {
    "head.0.mlp@marqueurs": "le premier bloc qui écrit là où oui et non sont lus",
    "head.1.mlp@marqueurs": "le second bloc qui écrit là où oui et non sont lus",
}

# Rôles des positions, en français courant. La phrase utilise le rôle enregistré, quel qu'il soit.
ROLES = {
    "modifiés": "les morceaux qui changent d'un texte à l'autre",
    "contexte": "le reste du contexte",
    "question": "la question",
    "options": "les options",
    "marqueurs": "les positions où oui et non sont lus",
    "délimiteurs": "les séparateurs",
}
