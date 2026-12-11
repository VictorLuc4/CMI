# Étape 6 — synthèse

Décisions : 90 ({'paire_selection': 32, 'paire_test': 38, 'question': 20}). Réponses oui : 59.
Décisions avec contexte : 86, dont 33 où le contexte fait basculer la réponse.
Mots : 1268, statuts {'etabli': 904, 'incertain': 364, 'nul': 0}. Quand les deux poids dépassent le seuil (1268 mots), même signe dans 0.713 des cas.
Contrôle du classement : 22/90 soutenus (p ≤ 0,05), par source {'paire_selection': [7, 32], 'paire_test': [9, 38], 'question': [6, 20]}. Médiane recul conjoint / somme des poids : 0.456.
Bascule trouvée : 86/90, tailles [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 4, 4, 5, 5, 5, 5, 5, 6, 7, 7, 8, 9].
Bascules par un seul mot : 56, dont 1 par un mot de ponctuation. Mots en cause : ['10', '500', '8', '?', 'Berlin', 'Does', 'German', 'Is', 'Madrid', 'Monday', 'Paul', 'Z', 'a', 'apples', 'approved', 'asleep', 'boiling', 'cannot', 'car', 'closed', 'coffee', 'debt', 'delayed', 'device', 'eggs', 'error', 'false', 'fever', 'fire', 'late', 'lives', 'locked', 'login', 'negative', 'not', 'off', 'pass', 'raining', 'rejected', 'returned', 'sky', 'snowing', 'status', 'subscription', 'user', 'vegetarian', 'we'].
Médiane de |m| des décisions : 4.509. Médiane de |w_R| : {'ponctuation': 0.7721222639083862, 'autres': 1.481822818517685} ; de |w_M| : {'ponctuation': 1.5430169105529785, 'autres': 1.8119317293167114} (342 mots de ponctuation). Mot le plus lourd fait de ponctuation : 4/90.

## P(oui) sans contexte, par question

53 questions distinctes ; médiane 0.855, min 0.100, max 0.993 ; au-dessus de 0,5 : 45.

- Can fish fly? : 0.946
- Can the ticket be refunded? : 0.340
- Did Anna order coffee? : 0.960
- Did Anna order tea? : 0.944
- Did the coin land on heads? : 0.904
- Did the login succeed? : 0.822
- Did the package arrive on time? : 0.924
- Did the student pass the exam? : 0.918
- Does Lena live in Paris? : 0.655
- Does Leo speak German? : 0.668
- Does Leo speak Spanish? : 0.776
- Does Sarah eat meat? : 0.357
- Does Tom have a dog? : 0.950
- Does the box weigh more than 10 kg? : 0.888
- Does the customer want to cancel? : 0.100
- Does the patient have a fever? : 0.920
- Does the room cost less than 100 dollars? : 0.932
- Has the order been shipped? : 0.911
- Is Acme a good investment? : 0.516
- Is Borex a good investment? : 0.393
- Is Mia allergic to eggs? : 0.695
- Is Paris the capital of France? : 0.940
- Is Paul older than Marie? : 0.855
- Is fire cold? : 0.623
- Is it raining in Oslo? : 0.919
- Is the account locked? : 0.121
- Is the baby asleep? : 0.514
- Is the basket empty? : 0.972
- Is the car blue? : 0.608
- Is the car red? : 0.956
- Is the door open? : 0.977
- Is the flight delayed? : 0.741
- Is the kitchen light on? : 0.985
- Is the meeting on Friday? : 0.962
- Is the meeting on Monday? : 0.966
- Is the meeting still happening? : 0.979
- Is the milk fresh? : 0.982
- Is the museum closed on Mondays? : 0.795
- Is the office in Berlin? : 0.490
- Is the office in Madrid? : 0.599
- Is the phone charging? : 0.767
- Is the sky blue? : 0.970
- Is the store open at 8 am? : 0.966
- Is the test result positive? : 0.762
- Is the train late? : 0.507
- Is the user subscribed? : 0.255
- Is the water boiling? : 0.981
- Is there food in the fridge? : 0.993
- Should the loan be approved? : 0.640
- Should we invest in company X? : 0.802
- Should we invest in company Y? : 0.671
- Should we invest in company Z? : 0.125
- Was the payment approved? : 0.857

## Prédictions

- P1 : 40/70 (0.571 ; attendu par le hasard : 11.6) — confirmée.
- P2 : 5/9 (0.556 ; attendu par le hasard : 4.5) — confirmée.
- P3 : 22/90 (0.244) — réfutée.
- P4 : 82/90 (0.911) — confirmée.

## Critères

- 1_exactitude : tenu
- 2_mesures_completes : tenu
- 3_justification_complete : tenu
- 4_nombres_retrouves : tenu
- 5_aucun_autre_modele : tenu
- 6_predictions_evaluees : tenu
- 7_scripts_de_bout_en_bout : tenu
