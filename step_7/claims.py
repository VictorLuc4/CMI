"""Étape 7 — les seuils de fidélité et les paramètres des mesures, en un seul endroit.

Les seuils sont ceux de doc/PLAN.md (étape 7), fixés avant toute mesure, sans calibration sur
des données. Ils sont recopiés dans les résultats (measure.py, report.py) pour qu'un tiers sache
quels seuils ont été appliqués.
"""

# Nombre maximal de facteurs cités par une explication (les mots établis les plus lourds qui
# poussent vers la réponse), comme à l'étape 6.
TOP_K = 3

# Contrôle de spécificité : nombre de tirages aléatoires et graine du générateur.
DRAWS = 100
SEED = 0

# Prédiction : nombre de mots de remplacement tirés pour chaque mot testé (même graine).
SUBSTITUTIONS = 10

# Seuils de fidélité. Une explication est fiable si elle passe les cinq.
THRESHOLDS = {
    # Suffisance S = s · m(seulement C) / |m| : strictement positive (même réponse).
    "suffisance": 0.0,
    # Nécessité N = s · (m − m(x sans C)) / |m| : au moins la moitié du score effacée.
    "necessite": 0.5,
    # Spécificité : valeur p du contrôle au plus 0,05.
    "specificite": 0.05,
    # Stabilité : part moyenne de facteurs repris par les paraphrases, au moins 0,5.
    "stabilite": 0.5,
    # Prédiction : part des facteurs cités dont le remplacement fait reculer le score, au moins 2/3.
    "prediction": 2 / 3,
}


def passes(name: str, value) -> bool:
    """Vrai si la valeur d'une mesure passe son seuil ; une mesure non mesurable (None) échoue."""
    if value is None:
        return False
    if name == "suffisance":
        return value > THRESHOLDS[name]
    if name == "specificite":
        return value <= THRESHOLDS[name]
    return value >= THRESHOLDS[name]
