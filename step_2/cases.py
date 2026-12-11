"""Étape 2 — paires contrefactuelles (tâche 2.1 du plan).

Ce sont des données, pas de la logique : aucun script de l'étape ne dépend de leur contenu.
Chaque paire réunit deux entrées qui ne diffèrent que par un ou deux tokens :
- "a" est la variante à laquelle un lecteur humain répondrait "yes" ;
- "b" est la variante à laquelle il répondrait "no".

Le sens attendu est purement informatif. Le code calcule lui-même, à partir de la sortie du
modèle, si la décision s'inverse entre a et b, et vérifie que les deux entrées sont alignées
(même longueur, mêmes positions de marqueurs, différences hors tokens spéciaux).

Variété voulue :
- contexte en texte libre ("texte") ou en JSON ("json") ;
- changement dans le contexte ("contexte") ou dans la question ("question") ;
- domaines variés : commande, objets, personnes, chiffres, statuts, demandes de clients ;
- avec et sans inversion de la décision du modèle (constatée, pas choisie à l'avance).

Les trois premières paires reprennent celles de l'étape 1, réorientées selon la convention a / b.
"""

# Chaque paire est un dictionnaire :
# - "id" : nom court et unique, utilisé pour nommer les fichiers de sortie ;
# - "format" : "texte" ou "json", la forme du contexte ;
# - "changes" : "contexte" ou "question", l'endroit où les deux entrées diffèrent ;
# - "a", "b" : les deux entrées, chacune avec "state" (le contexte) et "question".
PAIRS = [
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
