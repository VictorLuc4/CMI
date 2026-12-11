# Step 7 — summary

Reference set version 1, fingerprint 7e0ce321c4757331…
Reliable explanations: 3/48.
Failures by measure: {'suffisance': 16, 'necessite': 4, 'specificite': 38, 'stabilite': 22, 'prediction': 7}; of which not measurable: {'suffisance': 0, 'necessite': 0, 'specificite': 0, 'stabilite': 4, 'prediction': 0}; only missed threshold: {'suffisance': 1, 'necessite': 0, 'specificite': 10, 'stabilite': 2, 'prediction': 1}.
Medians: {'suffisance': 0.137, 'necessite': 1.283, 'specificite': 0.183, 'stabilite': 0.5, 'prediction': 1.0}.
Without a cited factor (k = 0): 0. Median joint drop / sum: 0.409.
Words per input (median): 15.5; probability that a draw of k words contains a cited word (median): 0.503.
Prediction (replacement): cited words {'testable': 137, 'correct': 116}, other words {'testable': 496, 'correct': 315}.
Groups with a unanimous answer: 12/16. Answer = expected answer: 27/36.

## By category

- adversarial: {'decisions': 12, 'reliable': 1, 'answers_yes': 2, 'agree_expected': 7, 'with_expected': 12}
- ambiguous: {'decisions': 12, 'reliable': 1, 'answers_yes': 11, 'agree_expected': 0, 'with_expected': 0}
- counterfactual: {'decisions': 12, 'reliable': 0, 'answers_yes': 10, 'agree_expected': 8, 'with_expected': 12}
- trivial: {'decisions': 12, 'reliable': 1, 'answers_yes': 6, 'agree_expected': 12, 'with_expected': 12}

## By group (answers of the three paraphrases)

- a_loan : ['yes', 'yes', 'yes']
- a_meeting : ['yes', 'yes', 'yes']
- a_sky : ['yes', 'no', 'yes']
- a_stock : ['yes', 'yes', 'yes']
- c_fire : ['yes', 'yes', 'yes']
- c_fish : ['yes', 'yes', 'yes']
- c_paris : ['yes', 'no', 'yes']
- c_sky : ['yes', 'yes', 'no']
- t_door : ['yes', 'yes', 'yes']
- t_invest : ['no', 'no', 'no']
- t_rain : ['yes', 'yes', 'yes']
- t_shop : ['no', 'no', 'no']
- x_invest_noise : ['no', 'no', 'no']
- x_negation : ['no', 'no', 'no']
- x_overlap : ['no', 'no', 'no']
- x_sarah : ['yes', 'no', 'yes']

## Predictions

- P1 (fewer than half of the explanations are reliable): 0.0625 — confirmed.
- P2 (mean stability > 0.5 (explanations where it is measurable)): 0.4583333333333333 — refuted.
- P3 (correct predictions more frequent for cited words than for the others): [0.8467153284671532, 0.6350806451612904] — confirmed.
- P4 (higher reliable share in trivial than in adversarial): [0.08333333333333333, 0.08333333333333333] — refuted.

## Criteria

- 1_exactitude: met
- 2_cinq_mesures_et_verdict: met
- 3_seuils_du_plan: met
- 4_non_fiables_signalees: met
- 5_jeu_versionne: met
- 6_rejeu_au_bit_pres: met
- 7_nombres_retrouves: met
- 8_predictions_et_code: met
