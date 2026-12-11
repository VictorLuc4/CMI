# Étape 9 — synthèse

Décisions mesurées : 33 ; fiables : 11 ; avec circuit : 11 ; non analysées : {}.
Exactitude : {'decisions': 33, 'without_cited_sentence': ['loan_debt_1', 'med_fever_1', 'log_delay_3'], 'loop_equals_api': 33, 'reading_neutral': 33, 'step8_equal': 33, 'replay_exact': 33, 'identity_exact': 33, 'direct_exact': 33, 'universe_exact': 33, 'analysable': 33, 'exact': 33}.

## Circuits

| Décision | Domaine | Unités | Part | S | N | p | Reproduit | Inverse | Recherche (s) |
|---|---|---|---|---|---|---|---|---|---|
| inv_strong_2 | investissement | 24 | 4.6 % | 0.817 | 0.997 | 0.21782178217821782 | oui | oui | 399 |
| inv_fraud_2 | investissement | 66 | 31.2 % | 0.806 | 1.000 | 0.2376237623762376 | oui | oui | 996 |
| inv_fraud_3 | investissement | 169 | 78.5 % | 0.863 | 1.000 | indéfinie | oui | oui | 1599 |
| med_fit_1 | médical | 168 | 74.6 % | 0.803 | 1.000 | indéfinie | oui | oui | 1521 |
| med_fit_2 | médical | 83 | 35.7 % | 0.891 | 1.000 | 0.009900990099009901 | oui | oui | 1162 |
| med_fit_3 | médical | 152 | 69.0 % | 0.846 | 1.000 | indéfinie | oui | oui | 1682 |
| log_shipped_1 | logistique | 38 | 16.1 % | 0.807 | 1.000 | 0.31683168316831684 | oui | oui | 628 |
| log_shipped_3 | logistique | 32 | 15.1 % | 0.813 | 1.000 | 0.31683168316831684 | oui | oui | 608 |
| log_delay_1 | logistique | 28 | 7.6 % | 0.842 | 0.993 | 0.4158415841584158 | oui | oui | 451 |
| log_stock_1 | logistique | 209 | 97.2 % | 1.323 | 1.000 | indéfinie | oui | oui | 1651 |
| log_stock_3 | logistique | 56 | 27.8 % | 0.835 | 1.000 | 0.3069306930693069 | oui | oui | 771 |

Taille médiane : 66 ; part médiane : 0.31220657276995306 ; reproduisent : 11/11 ; inversent : 11/11.
Unités présentes dans tous les circuits : ['head.0.mlp@marqueurs', 'head.1.mlp@marqueurs', 'trunk.14.attn@marqueurs', 'trunk.14.mlp@marqueurs', 'trunk.15.mlp@marqueurs'].
Corrélation de rang entre taille du circuit et |Δm| : 0.7818181818181819.
Lecteur principal de la phrase : {'inv_strong_2': 'trunk.0.conv@citée', 'inv_fraud_2': 'trunk.0.conv@citée', 'inv_fraud_3': 'trunk.0.conv@citée', 'med_fit_1': 'trunk.0.conv@citée', 'med_fit_2': 'trunk.0.conv@citée', 'med_fit_3': 'trunk.0.conv@citée', 'log_shipped_1': 'trunk.0.conv@citée', 'log_shipped_3': 'trunk.0.conv@citée', 'log_delay_1': 'trunk.0.conv@délimiteurs', 'log_stock_1': 'trunk.0.conv@citée', 'log_stock_3': 'trunk.0.conv@citée'}.
Écriture directe principale : {'inv_strong_2': 'head.0.mlp@marqueurs', 'inv_fraud_2': 'head.0.mlp@marqueurs', 'inv_fraud_3': 'head.0.mlp@marqueurs', 'med_fit_1': 'head.0.mlp@marqueurs', 'med_fit_2': 'head.0.mlp@marqueurs', 'med_fit_3': 'head.0.mlp@marqueurs', 'log_shipped_1': 'head.0.mlp@marqueurs', 'log_shipped_3': 'head.0.mlp@marqueurs', 'log_delay_1': 'head.0.mlp@marqueurs', 'log_stock_1': 'head.0.mlp@marqueurs', 'log_stock_3': 'head.0.mlp@marqueurs'}.
Jaccard médian intra-domaine 0.2625427204374573 contre inter-domaine 0.25333333333333335 (paires [16, 39]).

## Comparaison des effets par unité (33 décisions)

Unité de plus grand N, comptes : {'head.0.mlp@marqueurs': 2, 'trunk.0.conv@citée': 11, 'trunk.0.mlp@citée': 3, 'trunk.1.conv@citée': 1, 'trunk.10.attn@marqueurs': 1, 'trunk.2.attn@citée': 2, 'trunk.2.attn@délimiteurs': 1, 'trunk.2.mlp@délimiteurs': 1, 'trunk.4.conv@citée': 1, 'trunk.4.mlp@délimiteurs': 1, 'trunk.5.attn@citée': 2, 'trunk.5.mlp@citée': 1, 'trunk.6.mlp@citée': 1, 'trunk.8.attn@citée': 1, 'trunk.8.attn@question': 2, 'trunk.8.mlp@question': 2}.
N médian de head.0.mlp@marqueurs : {'fiables': 0.9472943385661545, 'autres': 0.9264126347146543}.
Unités les plus souvent dans les 5 premières par N : {'trunk.0.conv@citée': {'fiables': 7, 'autres': 13}, 'head.0.mlp@marqueurs': {'fiables': 8, 'autres': 11}, 'trunk.8.attn@question': {'fiables': 6, 'autres': 8}, 'trunk.5.attn@citée': {'fiables': 5, 'autres': 8}, 'trunk.10.attn@marqueurs': {'fiables': 4, 'autres': 6}, 'trunk.2.attn@citée': {'fiables': 3, 'autres': 7}, 'trunk.0.mlp@citée': {'fiables': 2, 'autres': 5}, 'trunk.8.mlp@question': {'fiables': 2, 'autres': 5}, 'trunk.2.mlp@citée': {'fiables': 3, 'autres': 2}, 'trunk.15.mlp@marqueurs': {'fiables': 1, 'autres': 3}, 'trunk.2.mlp@délimiteurs': {'fiables': 1, 'autres': 3}, 'trunk.2.attn@délimiteurs': {'fiables': 1, 'autres': 3}, 'trunk.5.mlp@citée': {'fiables': 2, 'autres': 1}, 'trunk.9.mlp@citée': {'fiables': 1, 'autres': 2}, 'trunk.9.mlp@question': {'fiables': 0, 'autres': 3}}.

## Prédictions

- P1 (la part médiane du modèle couverte par les circuits est au plus 20 %) : 0.31220657276995306 — réfutée.
- P2 (chaque circuit contient au moins une unité au rôle citée et une au rôle marqueurs) : [11, 11] — confirmée.
- P3 (head.0.mlp@marqueurs est dans au moins 2/3 des circuits) : [11, 11] — confirmée.
- P4 (le Jaccard médian entre circuits du même domaine dépasse celui entre domaines différents) : [0.2625427204374573, 0.25333333333333335] — confirmée.
- P5 (là où elle est définie, la spécificité donne p ≤ 0,05 pour au moins 2/3 des circuits) : [1, 7] — réfutée.

## Critères

- 1_exactitude : tenu
- 2_effets_par_unite : tenu
- 3_circuits_mesures : tenu
- 4_aretes_et_graphes : tenu
- 5_justifications_et_nombres : tenu
- 6_rejeu_au_bit_pres : tenu
- 7_seuils_et_predictions : tenu
- 8_code : tenu
