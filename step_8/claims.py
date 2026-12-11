"""Étape 8 — les seuils de fidélité et les paramètres des mesures, en un seul endroit.

Les seuils sont ceux de doc/PLAN.md (étape 8), fixés avant toute mesure, sans calibration :
- explication par mot : ceux de l'étape 7, inchangés ;
- explication par phrase : les mêmes, sauf la spécificité, qui devient une marge (au plus 3
  autres phrases à comparer : une valeur p tirée du hasard ne pourrait pas devenir petite).
Ils sont recopiés dans les résultats (manifeste, rapport).
"""

# Explication par mot : nombre maximal de facteurs cités, comme aux étapes 6 et 7.
TOP_K = 3

# Explication par phrase : une seule phrase citée.
SENTENCE_K = 1

# Contrôle de spécificité de l'explication par mot : tirages aléatoires et graine du générateur.
DRAWS = 100
SEED = 0

# Prédiction : nombre de remplacements tirés pour chaque mot ou phrase testé (même graine).
SUBSTITUTIONS = 10

# Seuils de l'explication par mot (étape 7). Une explication est fiable si elle passe les cinq.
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

# Seuils de l'explication par phrase.
SENTENCE_THRESHOLDS = {
    # Suffisance : le contexte réduit à la phrase citée redonne la même réponse.
    "suffisance": 0.0,
    # Nécessité : retirer la phrase citée efface au moins la moitié du score.
    "necessite": 0.5,
    # Spécificité (marge) : la meilleure autre phrase recule au plus de la moitié de la phrase citée.
    "specificite": 0.5,
    # Stabilité : part des paraphrases de même réponse qui citent le même fait, au moins 0,5.
    "stabilite": 0.5,
    # Prédiction : le remplacement de la phrase citée fait reculer le score (1 sur 1).
    "prediction": 2 / 3,
}


def passes(name: str, value, thresholds: dict) -> bool:
    """Vrai si la valeur d'une mesure passe son seuil ; une mesure non mesurable (None) échoue.

    La suffisance doit dépasser strictement son seuil ; la spécificité doit rester en dessous
    (valeur p pour les mots, marge pour les phrases) ; les autres doivent l'atteindre.
    """
    if value is None:
        return False
    if name == "suffisance":
        return value > thresholds[name]
    if name == "specificite":
        return value <= thresholds[name]
    return value >= thresholds[name]
