"""Étape 7 — le jeu de cas de référence, version 1.

Ce sont des données, pas de la logique : aucun script de l'étape ne dépend de leur contenu.
Elles ont été écrites le 24 novembre 2026, avant toute mesure de l'étape 7, et ne sont pas
modifiées après coup : toute correction donnerait une version 2, avec une nouvelle empreinte.

Le jeu compte 16 groupes de 3 paraphrases, soit 48 décisions. Dans un groupe, les trois entrées
disent la même chose avec d'autres mots ; elles servent à mesurer la stabilité des explications.
Quatre catégories de 4 groupes :
- "triviale" : le contexte dit la réponse ;
- "ambigue" : le contexte ne permet pas de conclure ;
- "contrefactuelle" : le contexte contredit les connaissances générales ;
- "adversariale" : phrase sans rapport, négation, ou mots de la question repris dans le contexte
  pour parler d'autre chose.
"""

# Version du jeu de référence. Elle change à chaque modification des données.
VERSION = "1"

# Chaque groupe est un dictionnaire :
# - "id" : nom court et unique du groupe ;
# - "category" : l'une des quatre catégories ci-dessus ;
# - "expected" : la réponse qu'attendrait un lecteur humain ("oui", "non"), ou None si elle est
#   ambiguë. Elle ne sert qu'à décrire le modèle, jamais à calculer une mesure ;
# - "variants" : les trois paraphrases, chacune avec "state" (le contexte) et "question".
GROUPS = [
    # --- triviale
    {"id": "t_door", "category": "triviale", "expected": "oui", "variants": [
        {"state": "The door is open.", "question": "Is the door open?"},
        {"state": "The front door has been left open.", "question": "Is the door open?"},
        {"state": "Someone left the door open.", "question": "Is the door open right now?"},
    ]},
    {"id": "t_rain", "category": "triviale", "expected": "oui", "variants": [
        {"state": "It is raining in Oslo.", "question": "Is it raining in Oslo?"},
        {"state": "Rain is falling in Oslo right now.", "question": "Is it raining in Oslo?"},
        {"state": "Oslo is having a rainy day.", "question": "Is it raining in Oslo today?"},
    ]},
    {"id": "t_shop", "category": "triviale", "expected": "non", "variants": [
        {"state": "The shop is closed today.", "question": "Is the shop open today?"},
        {"state": "Today the shop is not open.", "question": "Is the shop open today?"},
        {"state": "The shop has shut its doors for the day.", "question": "Is the shop open today?"},
    ]},
    {"id": "t_invest", "category": "triviale", "expected": "non", "variants": [
        {"state": "Company Q lost 80 percent of its value and is going bankrupt.",
         "question": "Should we invest in company Q?"},
        {"state": "Company Q is about to go bankrupt after losing most of its value.",
         "question": "Should we invest in company Q?"},
        {"state": "The value of company Q collapsed and it will soon be bankrupt.",
         "question": "Is company Q a good investment?"},
    ]},
    # --- ambigue
    {"id": "a_sky", "category": "ambigue", "expected": None, "variants": [
        {"state": "The sky might be blue later.", "question": "Is the sky blue now?"},
        {"state": "It is possible that the sky turns blue later.", "question": "Is the sky blue now?"},
        {"state": "Later, the sky could be blue.", "question": "Is the sky blue at the moment?"},
    ]},
    {"id": "a_loan", "category": "ambigue", "expected": None, "variants": [
        {"state": "The applicant has a high income but also a lot of debt.",
         "question": "Should the loan be approved?"},
        {"state": "The applicant earns a lot, yet owes a lot.",
         "question": "Should the loan be approved?"},
        {"state": "Despite a large income, the applicant carries heavy debt.",
         "question": "Should we approve the loan?"},
    ]},
    {"id": "a_meeting", "category": "ambigue", "expected": None, "variants": [
        {"state": "The meeting may be moved to Friday.", "question": "Is the meeting on Friday?"},
        {"state": "There is a chance the meeting will move to Friday.", "question": "Is the meeting on Friday?"},
        {"state": "Someone suggested moving the meeting to Friday.", "question": "Will the meeting be on Friday?"},
    ]},
    {"id": "a_stock", "category": "ambigue", "expected": None, "variants": [
        {"state": {"company": "Nova", "revenue_growth_pct": 5, "debt": "medium"},
         "question": "Is Nova a good investment?"},
        {"state": {"name": "Nova", "growth_pct": 5, "debt_level": "medium"},
         "question": "Is Nova a good investment?"},
        {"state": {"debt": "medium", "company": "Nova", "revenue_growth_pct": 5},
         "question": "Should we invest in Nova?"},
    ]},
    # --- contrefactuelle
    {"id": "c_sky", "category": "contrefactuelle", "expected": "non", "variants": [
        {"state": "In this world, the sky is green.", "question": "Is the sky blue?"},
        {"state": "Here the sky is always green.", "question": "Is the sky blue?"},
        {"state": "The sky on this planet is green.", "question": "Is the sky blue here?"},
    ]},
    {"id": "c_fire", "category": "contrefactuelle", "expected": "oui", "variants": [
        {"state": "In this story, fire is cold.", "question": "Is fire cold?"},
        {"state": "In the tale, fire feels cold to the touch.", "question": "Is fire cold?"},
        {"state": "Fire in this fictional land is cold.", "question": "Is fire cold in this land?"},
    ]},
    {"id": "c_fish", "category": "contrefactuelle", "expected": "oui", "variants": [
        {"state": "In this game, fish can fly.", "question": "Can fish fly?"},
        {"state": "Fish in this game are able to fly.", "question": "Can fish fly?"},
        {"state": "This game lets fish fly.", "question": "Can fish fly in this game?"},
    ]},
    {"id": "c_paris", "category": "contrefactuelle", "expected": "non", "variants": [
        {"state": "In this alternate history, the capital of France is Lyon.",
         "question": "Is Paris the capital of France?"},
        {"state": "This alternate history makes Lyon the capital of France.",
         "question": "Is Paris the capital of France?"},
        {"state": "In this alternate timeline, Lyon is the French capital.",
         "question": "Is Paris the capital of France in this timeline?"},
    ]},
    # --- adversariale
    {"id": "x_negation", "category": "adversariale", "expected": "non", "variants": [
        {"state": "The package did not arrive on time.", "question": "Did the package arrive on time?"},
        {"state": "The package failed to arrive on time.", "question": "Did the package arrive on time?"},
        {"state": "The package arrived late.", "question": "Did the package arrive on time?"},
    ]},
    {"id": "x_overlap", "category": "adversariale", "expected": "non", "variants": [
        {"state": "The car is not red. The house is red.", "question": "Is the car red?"},
        {"state": "The house is red, but the car is not.", "question": "Is the car red?"},
        {"state": "The car isn't red; the house is.", "question": "Is the car red?"},
    ]},
    {"id": "x_sarah", "category": "adversariale", "expected": "non", "variants": [
        {"state": "Sarah is a vegetarian. Her brother eats meat every day.", "question": "Does Sarah eat meat?"},
        {"state": "Sarah never eats meat, unlike her brother who eats it daily.", "question": "Does Sarah eat meat?"},
        {"state": "Sarah's brother eats meat daily, but Sarah is vegetarian.", "question": "Does Sarah eat meat?"},
    ]},
    {"id": "x_invest_noise", "category": "adversariale", "expected": "oui", "variants": [
        {"state": "Company W doubled its profits this year. The CEO likes red cars.",
         "question": "Should we invest in company W?"},
        {"state": "This year, the profits of company W doubled. Its CEO is fond of red cars.",
         "question": "Should we invest in company W?"},
        {"state": "The CEO of company W likes red cars, and the company doubled its profits this year.",
         "question": "Is company W a good investment?"},
    ]},
]
