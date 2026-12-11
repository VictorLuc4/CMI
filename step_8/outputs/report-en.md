# Step 8 — summary

Reference set version 2, fingerprint 5d995e873179453f…
Sentence-level explanation: reliable 11/36 ['inv_strong_2', 'inv_fraud_2', 'inv_fraud_3', 'med_fit_1', 'med_fit_2', 'med_fit_3', 'log_shipped_1', 'log_shipped_3', 'log_delay_1', 'log_stock_1', 'log_stock_3']; failures {'suffisance': 11, 'necessite': 12, 'specificite': 15, 'stabilite': 20, 'prediction': 7}; not measurable {'suffisance': 3, 'necessite': 3, 'specificite': 3, 'stabilite': 10, 'prediction': 3}; only missed threshold {'suffisance': 1, 'necessite': 2, 'specificite': 0, 'stabilite': 1, 'prediction': 0}; medians {'suffisance': 0.793, 'necessite': 0.907, 'specificite': 0.367, 'stabilite': 0.5, 'prediction': 1.0}; reliable by domain {'investissement': 3, 'logistique': 5, 'médical': 3, 'prêt': 0}.
Word-level explanation: reliable 5/36 ['loan_bad_2', 'med_allergy_1', 'med_fit_2', 'log_shipped_2', 'log_shipped_3']; failures {'suffisance': 16, 'necessite': 2, 'specificite': 17, 'stabilite': 21, 'prediction': 2}; not measurable {'suffisance': 0, 'necessite': 0, 'specificite': 0, 'stabilite': 8, 'prediction': 0}; only missed threshold {'suffisance': 5, 'necessite': 0, 'specificite': 2, 'stabilite': 4, 'prediction': 0}; medians {'suffisance': 0.113, 'necessite': 1.572, 'specificite': 0.045, 'stabilite': 0.5, 'prediction': 1.0}; reliable by domain {'investissement': 0, 'logistique': 2, 'médical': 2, 'prêt': 1}.
Role of the cited sentence: {'pour': 10, 'contre': 14, 'neutre': 9} out of 33; non-neutral and in the direction of the answer: 21/24.
Neutral sentences with an established weight: 45/72; median |w_R| by role: {'pour': 2.306, 'contre': 2.417, 'neutre': 1.633}.
Prediction by sentence replacement: cited [29, 33], others [56, 111].
Yes answers: 14/36; answer = expected answer: 27/36, by domain {'investissement': [5, 9], 'logistique': [8, 9], 'médical': [8, 9], 'prêt': [6, 9]}; the file flips the answer: 19; unanimous groups: 5/12.

## By group (expected answer: answers of the three paraphrases)

- inv_fraud (no) : ['yes', 'no', 'no']
- inv_loss (no) : ['yes', 'no', 'no']
- inv_strong (yes) : ['yes', 'no', 'no']
- loan_bad (no) : ['no', 'no', 'no']
- loan_debt (no) : ['no', 'no', 'yes']
- loan_good (yes) : ['yes', 'no', 'no']
- log_delay (no) : ['no', 'no', 'no']
- log_shipped (yes) : ['yes', 'yes', 'yes']
- log_stock (no) : ['no', 'yes', 'no']
- med_allergy (no) : ['no', 'no', 'no']
- med_fever (yes) : ['yes', 'no', 'yes']
- med_fit (yes) : ['yes', 'yes', 'yes']

## Predictions

- P1 (the sentence-level explanation is reliable more often than the word-level explanation): [11, 5] — confirmed.
- P2 (the cited sentence is not neutral in more than half of the decisions): [24, 36] — confirmed.
- P3 (mean stability of the sentence-level explanation > 0.5): 0.5384615384615384 — confirmed.
- P4 (non-neutral cited sentence: its role goes in the direction of the answer in more than half): [21, 24] — confirmed.

## Criteria

- 1_exactitude_et_decoupage: met
- 2_deux_explications_cinq_mesures: met
- 3_seuils_du_plan: met
- 4_non_fiables_signalees: met
- 5_jeu_versionne: met
- 6_rejeu_au_bit_pres: met
- 7_nombres_retrouves: met
- 8_predictions_et_code: met
