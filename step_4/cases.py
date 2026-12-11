"""Étape 4 — les deux jeux de paires contrefactuelles, recopiés de l'étape 3.

La sélection sert à choisir le circuit. Le test sert à l'évaluer. Aucun script ne dépend du
contenu d'une paire : les positions et les rôles sont calculés pour chaque entrée.

Ce sont des données, pas de la logique : aucun script de l'étape ne dépend de leur contenu.
Chaque paire réunit deux entrées qui ne diffèrent que par un ou deux tokens :
- "a" est la variante à laquelle un lecteur humain répondrait "yes" ;
- "b" est la variante à laquelle il répondrait "no".

Deux jeux :
- SELECTION : les 16 paires de l'étape 2, recopiées telles quelles. Elles ont servi à formuler
  les hypothèses ; c'est sur elles qu'est choisi l'ensemble H3 ;
- TEST : des paires nouvelles, dans des domaines absents de SELECTION, écrites avant tout résultat
  d'intervention. Elles servent à évaluer les hypothèses sur des données qui n'ont servi à rien
  d'autre. Toutes les paires alignées écrites sont gardées, qu'elles inversent ou non la décision.

Le code vérifie lui-même l'alignement et calcule, à partir de la sortie du modèle, si la décision
s'inverse entre a et b.
"""

# Chaque paire est un dictionnaire :
# - "id" : nom court et unique, utilisé pour nommer les fichiers de sortie ;
# - "format" : "texte" ou "json", la forme du contexte ;
# - "changes" : "contexte" ou "question", l'endroit où les deux entrées diffèrent ;
# - "a", "b" : les deux entrées, chacune avec "state" (le contexte) et "question".
SELECTION = [
    # Couleur du ciel : le contexte contredit les connaissances générales dans b.
    {"id": "sky", "format": "texte", "changes": "contexte",
     "a": {"state": "The sky is blue.", "question": "Is the sky blue?"},
     "b": {"state": "The sky is green.", "question": "Is the sky blue?"}},
    # Deux boissons échangées dans une phrase avec négation.
    {"id": "drink", "format": "texte", "changes": "contexte",
     "a": {"state": "Anna ordered coffee, not tea.", "question": "Did Anna order coffee?"},
     "b": {"state": "Anna ordered tea, not coffee.", "question": "Did Anna order coffee?"}},
    # Température dans un contexte JSON.
    {"id": "fever", "format": "json", "changes": "contexte",
     "a": {"state": {"patient": "P-102", "temperature_c": 39.2}, "question": "Does the patient have a fever?"},
     "b": {"state": {"patient": "P-102", "temperature_c": 36.8}, "question": "Does the patient have a fever?"}},
    # Antonymes : état d'une porte.
    {"id": "door", "format": "texte", "changes": "contexte",
     "a": {"state": "The door is open.", "question": "Is the door open?"},
     "b": {"state": "The door is closed.", "question": "Is the door open?"}},
    # Antonymes : état d'une lumière.
    {"id": "light", "format": "texte", "changes": "contexte",
     "a": {"state": "The kitchen light is on.", "question": "Is the kitchen light on?"},
     "b": {"state": "The kitchen light is off.", "question": "Is the kitchen light on?"}},
    # Comparaison entre deux personnes.
    {"id": "age", "format": "texte", "changes": "contexte",
     "a": {"state": "Paul is older than Marie.", "question": "Is Paul older than Marie?"},
     "b": {"state": "Paul is younger than Marie.", "question": "Is Paul older than Marie?"}},
    # Statut d'une commande dans un contexte JSON.
    {"id": "order", "format": "json", "changes": "contexte",
     "a": {"state": {"order": "A-17", "status": "shipped"}, "question": "Has the order been shipped?"},
     "b": {"state": {"order": "A-17", "status": "returned"}, "question": "Has the order been shipped?"}},
    # Lieu de résidence.
    {"id": "city", "format": "texte", "changes": "contexte",
     "a": {"state": "Lena lives in Paris.", "question": "Does Lena live in Paris?"},
     "b": {"state": "Lena lives in Rome.", "question": "Does Lena live in Paris?"}},
    # Quantité nulle ou non : la question porte sur l'absence.
    {"id": "basket", "format": "texte", "changes": "contexte",
     "a": {"state": "There are no apples in the basket.", "question": "Is the basket empty?"},
     "b": {"state": "There are three apples in the basket.", "question": "Is the basket empty?"}},
    # Même contexte, la question change d'objet.
    {"id": "ask_drink", "format": "texte", "changes": "question",
     "a": {"state": "Anna ordered tea.", "question": "Did Anna order tea?"},
     "b": {"state": "Anna ordered tea.", "question": "Did Anna order coffee?"}},
    # Même contexte, la question change de jour.
    {"id": "ask_day", "format": "texte", "changes": "question",
     "a": {"state": "The meeting was moved to Friday.", "question": "Is the meeting on Friday?"},
     "b": {"state": "The meeting was moved to Friday.", "question": "Is the meeting on Monday?"}},
    # Résultat d'un examen.
    {"id": "exam", "format": "texte", "changes": "contexte",
     "a": {"state": "The student passed the exam.", "question": "Did the student pass the exam?"},
     "b": {"state": "The student failed the exam.", "question": "Did the student pass the exam?"}},
    # Booléen dans un contexte JSON.
    {"id": "subscribed", "format": "json", "changes": "contexte",
     "a": {"state": {"user": "u-31", "subscribed": True}, "question": "Is the user subscribed?"},
     "b": {"state": {"user": "u-31", "subscribed": False}, "question": "Is the user subscribed?"}},
    # Demande d'un client.
    {"id": "cancel", "format": "texte", "changes": "contexte",
     "a": {"state": "Please cancel my subscription.", "question": "Does the customer want to cancel?"},
     "b": {"state": "Please renew my subscription.", "question": "Does the customer want to cancel?"}},
    # Statut d'un paiement.
    {"id": "payment", "format": "texte", "changes": "contexte",
     "a": {"state": "The payment was approved.", "question": "Was the payment approved?"},
     "b": {"state": "The payment was rejected.", "question": "Was the payment approved?"}},
    # Comparaison numérique.
    {"id": "weight", "format": "texte", "changes": "contexte",
     "a": {"state": "The box weighs 30 kg.", "question": "Does the box weigh more than 10 kg?"},
     "b": {"state": "The box weighs 3 kg.", "question": "Does the box weigh more than 10 kg?"}},
]

TEST = [
    # Ponctualité d'un train.
    {"id": "train", "format": "texte", "changes": "contexte",
     "a": {"state": "The train is late.", "question": "Is the train late?"},
     "b": {"state": "The train is early.", "question": "Is the train late?"}},
    # Animal de compagnie.
    {"id": "pet", "format": "texte", "changes": "contexte",
     "a": {"state": "Tom has a dog.", "question": "Does Tom have a dog?"},
     "b": {"state": "Tom has a cat.", "question": "Does Tom have a dog?"}},
    # Météo.
    {"id": "rain", "format": "texte", "changes": "contexte",
     "a": {"state": "It is raining in Oslo.", "question": "Is it raining in Oslo?"},
     "b": {"state": "It is snowing in Oslo.", "question": "Is it raining in Oslo?"}},
    # Statut d'un vol dans un contexte JSON.
    {"id": "flight", "format": "json", "changes": "contexte",
     "a": {"state": {"flight": "LH-400", "status": "delayed"}, "question": "Is the flight delayed?"},
     "b": {"state": {"flight": "LH-400", "status": "boarding"}, "question": "Is the flight delayed?"}},
    # Allergie.
    {"id": "allergy", "format": "texte", "changes": "contexte",
     "a": {"state": "Mia is allergic to eggs.", "question": "Is Mia allergic to eggs?"},
     "b": {"state": "Mia is allergic to milk.", "question": "Is Mia allergic to eggs?"}},
    # Booléen dans un contexte JSON : appareil en charge.
    {"id": "charging", "format": "json", "changes": "contexte",
     "a": {"state": {"device": "phone", "charging": True}, "question": "Is the phone charging?"},
     "b": {"state": {"device": "phone", "charging": False}, "question": "Is the phone charging?"}},
    # Résultat d'un test médical.
    {"id": "test_result", "format": "texte", "changes": "contexte",
     "a": {"state": "The test result is positive.", "question": "Is the test result positive?"},
     "b": {"state": "The test result is negative.", "question": "Is the test result positive?"}},
    # Pile ou face.
    {"id": "coin", "format": "texte", "changes": "contexte",
     "a": {"state": "The coin landed on heads.", "question": "Did the coin land on heads?"},
     "b": {"state": "The coin landed on tails.", "question": "Did the coin land on heads?"}},
    # Connexion dans un contexte JSON.
    {"id": "login", "format": "json", "changes": "contexte",
     "a": {"state": {"user": "k-7", "login": "ok"}, "question": "Did the login succeed?"},
     "b": {"state": {"user": "k-7", "login": "error"}, "question": "Did the login succeed?"}},
    # Remboursement, avec une négation.
    {"id": "refund", "format": "texte", "changes": "contexte",
     "a": {"state": "The ticket can be refunded.", "question": "Can the ticket be refunded?"},
     "b": {"state": "The ticket cannot be refunded.", "question": "Can the ticket be refunded?"}},
    # Même contexte, la question change de couleur.
    {"id": "ask_color", "format": "texte", "changes": "question",
     "a": {"state": "The car is red.", "question": "Is the car red?"},
     "b": {"state": "The car is red.", "question": "Is the car blue?"}},
    # Même contexte, la question change de langue.
    {"id": "ask_language", "format": "texte", "changes": "question",
     "a": {"state": "Leo speaks Spanish.", "question": "Does Leo speak Spanish?"},
     "b": {"state": "Leo speaks Spanish.", "question": "Does Leo speak German?"}},
    # Contexte JSON, la question change de ville.
    {"id": "ask_office", "format": "json", "changes": "question",
     "a": {"state": {"employee": "E-55", "office": "Berlin"}, "question": "Is the office in Berlin?"},
     "b": {"state": {"employee": "E-55", "office": "Berlin"}, "question": "Is the office in Madrid?"}},
    # Booléen dans un contexte JSON : compte verrouillé.
    {"id": "locked", "format": "json", "changes": "contexte",
     "a": {"state": {"account": "u-9", "locked": True}, "question": "Is the account locked?"},
     "b": {"state": {"account": "u-9", "locked": False}, "question": "Is the account locked?"}},
    # État de l'eau.
    {"id": "water", "format": "texte", "changes": "contexte",
     "a": {"state": "The water is boiling.", "question": "Is the water boiling?"},
     "b": {"state": "The water is frozen.", "question": "Is the water boiling?"}},
    # Sommeil.
    {"id": "baby", "format": "texte", "changes": "contexte",
     "a": {"state": "The baby is asleep.", "question": "Is the baby asleep?"},
     "b": {"state": "The baby is awake.", "question": "Is the baby asleep?"}},
    # Fraîcheur d'un aliment.
    {"id": "milk", "format": "texte", "changes": "contexte",
     "a": {"state": "The milk is fresh.", "question": "Is the milk fresh?"},
     "b": {"state": "The milk is sour.", "question": "Is the milk fresh?"}},
    # Comparaison numérique de prix.
    {"id": "price", "format": "texte", "changes": "contexte",
     "a": {"state": "The room costs 50 dollars.", "question": "Does the room cost less than 100 dollars?"},
     "b": {"state": "The room costs 500 dollars.", "question": "Does the room cost less than 100 dollars?"}},
    # Inférence : un réfrigérateur plein contient de la nourriture.
    {"id": "fridge", "format": "texte", "changes": "contexte",
     "a": {"state": "The fridge is full.", "question": "Is there food in the fridge?"},
     "b": {"state": "The fridge is empty.", "question": "Is there food in the fridge?"}},
]
