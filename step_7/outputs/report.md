# Étape 7 — synthèse

Jeu de référence version 1, empreinte 7e0ce321c4757331…
Explications fiables : 3/48.
Échecs par mesure : {'suffisance': 16, 'necessite': 4, 'specificite': 38, 'stabilite': 22, 'prediction': 7} ; dont non mesurables : {'suffisance': 0, 'necessite': 0, 'specificite': 0, 'stabilite': 4, 'prediction': 0} ; seul seuil manqué : {'suffisance': 1, 'necessite': 0, 'specificite': 10, 'stabilite': 2, 'prediction': 1}.
Médianes : {'suffisance': 0.137, 'necessite': 1.283, 'specificite': 0.183, 'stabilite': 0.5, 'prediction': 1.0}.
Sans facteur cité (k = 0) : 0. Médiane recul conjoint / somme : 0.409.
Mots par entrée (médiane) : 15.5 ; probabilité qu'un tirage de k mots contienne un mot cité (médiane) : 0.503.
Prédiction (remplacement) : mots cités {'testable': 137, 'correct': 116}, autres mots {'testable': 496, 'correct': 315}.
Groupes à réponse unanime : 12/16. Réponse = réponse attendue : 27/36.

## Par catégorie

- adversariale : {'decisions': 12, 'reliable': 1, 'answers_yes': 2, 'agree_expected': 7, 'with_expected': 12}
- ambigue : {'decisions': 12, 'reliable': 1, 'answers_yes': 11, 'agree_expected': 0, 'with_expected': 0}
- contrefactuelle : {'decisions': 12, 'reliable': 0, 'answers_yes': 10, 'agree_expected': 8, 'with_expected': 12}
- triviale : {'decisions': 12, 'reliable': 1, 'answers_yes': 6, 'agree_expected': 12, 'with_expected': 12}

## Par groupe (réponses des trois paraphrases)

- a_loan : ['oui', 'oui', 'oui']
- a_meeting : ['oui', 'oui', 'oui']
- a_sky : ['oui', 'non', 'oui']
- a_stock : ['oui', 'oui', 'oui']
- c_fire : ['oui', 'oui', 'oui']
- c_fish : ['oui', 'oui', 'oui']
- c_paris : ['oui', 'non', 'oui']
- c_sky : ['oui', 'oui', 'non']
- t_door : ['oui', 'oui', 'oui']
- t_invest : ['non', 'non', 'non']
- t_rain : ['oui', 'oui', 'oui']
- t_shop : ['non', 'non', 'non']
- x_invest_noise : ['non', 'non', 'non']
- x_negation : ['non', 'non', 'non']
- x_overlap : ['non', 'non', 'non']
- x_sarah : ['oui', 'non', 'oui']

## Prédictions

- P1 (moins de la moitié des explications sont fiables) : 0.0625 — confirmée.
- P2 (stabilité moyenne > 0,5 (explications où elle est mesurable)) : 0.4583333333333333 — réfutée.
- P3 (prédictions justes plus fréquentes pour les mots cités que pour les autres) : [0.8467153284671532, 0.6350806451612904] — confirmée.
- P4 (part fiable plus élevée en triviale qu'en adversariale) : [0.08333333333333333, 0.08333333333333333] — réfutée.

## Critères

- 1_exactitude : tenu
- 2_cinq_mesures_et_verdict : tenu
- 3_seuils_du_plan : tenu
- 4_non_fiables_signalees : tenu
- 5_jeu_versionne : tenu
- 6_rejeu_au_bit_pres : tenu
- 7_nombres_retrouves : tenu
- 8_predictions_et_code : tenu
