# Étape 8 — synthèse

Jeu de référence version 2, empreinte 5d995e873179453f…
Explication par phrase : fiables 11/36 ['inv_strong_2', 'inv_fraud_2', 'inv_fraud_3', 'med_fit_1', 'med_fit_2', 'med_fit_3', 'log_shipped_1', 'log_shipped_3', 'log_delay_1', 'log_stock_1', 'log_stock_3'] ; échecs {'suffisance': 11, 'necessite': 12, 'specificite': 15, 'stabilite': 20, 'prediction': 7} ; non mesurables {'suffisance': 3, 'necessite': 3, 'specificite': 3, 'stabilite': 10, 'prediction': 3} ; seul seuil manqué {'suffisance': 1, 'necessite': 2, 'specificite': 0, 'stabilite': 1, 'prediction': 0} ; médianes {'suffisance': 0.793, 'necessite': 0.907, 'specificite': 0.367, 'stabilite': 0.5, 'prediction': 1.0} ; fiables par domaine {'investissement': 3, 'logistique': 5, 'médical': 3, 'prêt': 0}.
Explication par mot : fiables 5/36 ['loan_bad_2', 'med_allergy_1', 'med_fit_2', 'log_shipped_2', 'log_shipped_3'] ; échecs {'suffisance': 16, 'necessite': 2, 'specificite': 17, 'stabilite': 21, 'prediction': 2} ; non mesurables {'suffisance': 0, 'necessite': 0, 'specificite': 0, 'stabilite': 8, 'prediction': 0} ; seul seuil manqué {'suffisance': 5, 'necessite': 0, 'specificite': 2, 'stabilite': 4, 'prediction': 0} ; médianes {'suffisance': 0.113, 'necessite': 1.572, 'specificite': 0.045, 'stabilite': 0.5, 'prediction': 1.0} ; fiables par domaine {'investissement': 0, 'logistique': 2, 'médical': 2, 'prêt': 1}.
Rôle de la phrase citée : {'pour': 10, 'contre': 14, 'neutre': 9} sur 33 ; non neutre et dans le sens de la réponse : 21/24.
Phrases neutres à poids établi : 45/72 ; médiane |w_R| par rôle : {'pour': 2.306, 'contre': 2.417, 'neutre': 1.633}.
Prédiction par remplacement de phrase : citée [29, 33], autres [56, 111].
Réponses oui : 14/36 ; réponse = réponse attendue : 27/36, par domaine {'investissement': [5, 9], 'logistique': [8, 9], 'médical': [8, 9], 'prêt': [6, 9]} ; le dossier fait basculer la réponse : 19 ; groupes unanimes : 5/12.

## Par groupe (réponse attendue : réponses des trois paraphrases)

- inv_fraud (non) : ['oui', 'non', 'non']
- inv_loss (non) : ['oui', 'non', 'non']
- inv_strong (oui) : ['oui', 'non', 'non']
- loan_bad (non) : ['non', 'non', 'non']
- loan_debt (non) : ['non', 'non', 'oui']
- loan_good (oui) : ['oui', 'non', 'non']
- log_delay (non) : ['non', 'non', 'non']
- log_shipped (oui) : ['oui', 'oui', 'oui']
- log_stock (non) : ['non', 'oui', 'non']
- med_allergy (non) : ['non', 'non', 'non']
- med_fever (oui) : ['oui', 'non', 'oui']
- med_fit (oui) : ['oui', 'oui', 'oui']

## Prédictions

- P1 (l'explication par phrase est fiable plus souvent que l'explication par mot) : [11, 5] — confirmée.
- P2 (la phrase citée n'est pas neutre dans plus de la moitié des décisions) : [24, 36] — confirmée.
- P3 (stabilité moyenne de l'explication par phrase > 0,5) : 0.5384615384615384 — confirmée.
- P4 (phrase citée non neutre : son rôle va dans le sens de la réponse dans plus de la moitié) : [21, 24] — confirmée.

## Critères

- 1_exactitude_et_decoupage : tenu
- 2_deux_explications_cinq_mesures : tenu
- 3_seuils_du_plan : tenu
- 4_non_fiables_signalees : tenu
- 5_jeu_versionne : tenu
- 6_rejeu_au_bit_pres : tenu
- 7_nombres_retrouves : tenu
- 8_predictions_et_code : tenu
