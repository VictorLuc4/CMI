# Step 9 — summary

Decisions measured: 33; reliable: 11; with a circuit: 11; not analysed: {}.
Exactness: {'decisions': 33, 'without_cited_sentence': ['loan_debt_1', 'med_fever_1', 'log_delay_3'], 'loop_equals_api': 33, 'reading_neutral': 33, 'step8_equal': 33, 'replay_exact': 33, 'identity_exact': 33, 'direct_exact': 33, 'universe_exact': 33, 'analysable': 33, 'exact': 33}.

## Circuits

| Decision | Domain | Units | Share | S | N | p | Reproduces | Inverts | Search (s) |
|---|---|---|---|---|---|---|---|---|---|
| inv_strong_2 | investment | 24 | 4.6% | 0.817 | 0.997 | 0.21782178217821782 | yes | yes | 399 |
| inv_fraud_2 | investment | 66 | 31.2% | 0.806 | 1.000 | 0.2376237623762376 | yes | yes | 996 |
| inv_fraud_3 | investment | 169 | 78.5% | 0.863 | 1.000 | undefined | yes | yes | 1599 |
| med_fit_1 | medical | 168 | 74.6% | 0.803 | 1.000 | undefined | yes | yes | 1521 |
| med_fit_2 | medical | 83 | 35.7% | 0.891 | 1.000 | 0.009900990099009901 | yes | yes | 1162 |
| med_fit_3 | medical | 152 | 69.0% | 0.846 | 1.000 | undefined | yes | yes | 1682 |
| log_shipped_1 | logistics | 38 | 16.1% | 0.807 | 1.000 | 0.31683168316831684 | yes | yes | 628 |
| log_shipped_3 | logistics | 32 | 15.1% | 0.813 | 1.000 | 0.31683168316831684 | yes | yes | 608 |
| log_delay_1 | logistics | 28 | 7.6% | 0.842 | 0.993 | 0.4158415841584158 | yes | yes | 451 |
| log_stock_1 | logistics | 209 | 97.2% | 1.323 | 1.000 | undefined | yes | yes | 1651 |
| log_stock_3 | logistics | 56 | 27.8% | 0.835 | 1.000 | 0.3069306930693069 | yes | yes | 771 |

Median size: 66; median share: 0.31220657276995306; reproduce: 11/11; invert: 11/11.
Units present in all circuits: ['head.0.mlp@marqueurs', 'head.1.mlp@marqueurs', 'trunk.14.attn@marqueurs', 'trunk.14.mlp@marqueurs', 'trunk.15.mlp@marqueurs'].
Rank correlation between circuit size and |Δm|: 0.7818181818181819.
Main reader of the sentence: {'inv_strong_2': 'trunk.0.conv@citée', 'inv_fraud_2': 'trunk.0.conv@citée', 'inv_fraud_3': 'trunk.0.conv@citée', 'med_fit_1': 'trunk.0.conv@citée', 'med_fit_2': 'trunk.0.conv@citée', 'med_fit_3': 'trunk.0.conv@citée', 'log_shipped_1': 'trunk.0.conv@citée', 'log_shipped_3': 'trunk.0.conv@citée', 'log_delay_1': 'trunk.0.conv@délimiteurs', 'log_stock_1': 'trunk.0.conv@citée', 'log_stock_3': 'trunk.0.conv@citée'}.
Main direct writer: {'inv_strong_2': 'head.0.mlp@marqueurs', 'inv_fraud_2': 'head.0.mlp@marqueurs', 'inv_fraud_3': 'head.0.mlp@marqueurs', 'med_fit_1': 'head.0.mlp@marqueurs', 'med_fit_2': 'head.0.mlp@marqueurs', 'med_fit_3': 'head.0.mlp@marqueurs', 'log_shipped_1': 'head.0.mlp@marqueurs', 'log_shipped_3': 'head.0.mlp@marqueurs', 'log_delay_1': 'head.0.mlp@marqueurs', 'log_stock_1': 'head.0.mlp@marqueurs', 'log_stock_3': 'head.0.mlp@marqueurs'}.
Median within-domain Jaccard 0.2625427204374573 versus cross-domain 0.25333333333333335 (pairs [16, 39]).

## Comparison of effects by unit (33 decisions)

Unit with the largest N, counts: {'head.0.mlp@marqueurs': 2, 'trunk.0.conv@citée': 11, 'trunk.0.mlp@citée': 3, 'trunk.1.conv@citée': 1, 'trunk.10.attn@marqueurs': 1, 'trunk.2.attn@citée': 2, 'trunk.2.attn@délimiteurs': 1, 'trunk.2.mlp@délimiteurs': 1, 'trunk.4.conv@citée': 1, 'trunk.4.mlp@délimiteurs': 1, 'trunk.5.attn@citée': 2, 'trunk.5.mlp@citée': 1, 'trunk.6.mlp@citée': 1, 'trunk.8.attn@citée': 1, 'trunk.8.attn@question': 2, 'trunk.8.mlp@question': 2}.
Median N of head.0.mlp@marqueurs: {'fiables': 0.9472943385661545, 'autres': 0.9264126347146543}.
Units most often in the top 5 by N: {'trunk.0.conv@citée': {'fiables': 7, 'autres': 13}, 'head.0.mlp@marqueurs': {'fiables': 8, 'autres': 11}, 'trunk.8.attn@question': {'fiables': 6, 'autres': 8}, 'trunk.5.attn@citée': {'fiables': 5, 'autres': 8}, 'trunk.10.attn@marqueurs': {'fiables': 4, 'autres': 6}, 'trunk.2.attn@citée': {'fiables': 3, 'autres': 7}, 'trunk.0.mlp@citée': {'fiables': 2, 'autres': 5}, 'trunk.8.mlp@question': {'fiables': 2, 'autres': 5}, 'trunk.2.mlp@citée': {'fiables': 3, 'autres': 2}, 'trunk.15.mlp@marqueurs': {'fiables': 1, 'autres': 3}, 'trunk.2.mlp@délimiteurs': {'fiables': 1, 'autres': 3}, 'trunk.2.attn@délimiteurs': {'fiables': 1, 'autres': 3}, 'trunk.5.mlp@citée': {'fiables': 2, 'autres': 1}, 'trunk.9.mlp@citée': {'fiables': 1, 'autres': 2}, 'trunk.9.mlp@question': {'fiables': 0, 'autres': 3}}.

## Predictions

- P1 (the median share of the model covered by the circuits is at most 20%): 0.31220657276995306 — refuted.
- P2 (each circuit contains at least one unit with the citée role and one with the marqueurs role): [11, 11] — confirmed.
- P3 (head.0.mlp@marqueurs is in at least 2/3 of the circuits): [11, 11] — confirmed.
- P4 (the median Jaccard between circuits of the same domain exceeds that between different domains): [0.2625427204374573, 0.25333333333333335] — confirmed.
- P5 (where it is defined, specificity gives p ≤ 0.05 for at least 2/3 of the circuits): [1, 7] — refuted.

## Criteria

- 1_exactitude: met
- 2_effets_par_unite: met
- 3_circuits_mesures: met
- 4_aretes_et_graphes: met
- 5_justifications_et_nombres: met
- 6_rejeu_au_bit_pres: met
- 7_seuils_et_predictions: met
- 8_code: met
