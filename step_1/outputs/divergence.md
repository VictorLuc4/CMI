# Divergences entre paires de cas

Généré par `uv run step_1/compare_pairs.py`. Ne pas modifier à la main.

Écart relatif maximal du flux résiduel entre les deux cas de chaque paire, par groupe de positions : ||a_p − b_p|| / ||a_p||. Mesure brute, sans interprétation.

## sky_blue / sky_green

- `sky_blue` : P(yes) = 0.9974, métrique = 9.904
- `sky_green` : P(yes) = 0.6486, métrique = 1.021

Tokens modifiés : `Ġblue` → `Ġgreen`

| État du flux résiduel | tokens modifiés | reste du contexte | question | marqueur false | marqueur true |
|---|---|---|---|---|---|
| tronc, entrée couche 0 | 1.049 | 0.000 | 0.000 | 0.000 | 0.000 |
| tronc, entrée couche 1 | 0.736 | 0.075 | 0.000 | 0.000 | 0.000 |
| tronc, entrée couche 2 | 0.708 | 0.071 | 0.000 | 0.000 | 0.000 |
| tronc, entrée couche 3 | 0.517 | 0.080 | 0.116 | 0.007 | 0.005 |
| tronc, entrée couche 4 | 0.513 | 0.097 | 0.141 | 0.006 | 0.004 |
| tronc, entrée couche 5 | 0.819 | 0.117 | 0.165 | 0.004 | 0.003 |
| tronc, entrée couche 6 | 0.652 | 0.113 | 0.178 | 0.021 | 0.014 |
| tronc, entrée couche 7 | 0.657 | 0.174 | 0.252 | 0.019 | 0.013 |
| tronc, entrée couche 8 | 0.644 | 0.264 | 0.327 | 0.017 | 0.011 |
| tronc, entrée couche 9 | 0.639 | 0.345 | 0.427 | 0.093 | 0.104 |
| tronc, entrée couche 10 | 0.642 | 0.821 | 0.592 | 0.108 | 0.107 |
| tronc, entrée couche 11 | 0.733 | 0.814 | 0.678 | 0.401 | 0.542 |
| tronc, entrée couche 12 | 0.837 | 0.771 | 0.898 | 0.438 | 0.730 |
| tronc, entrée couche 13 | 0.799 | 0.656 | 0.963 | 0.454 | 0.724 |
| tronc, entrée couche 14 | 0.994 | 0.624 | 1.104 | 0.550 | 0.832 |
| tronc, entrée couche 15 | 0.636 | 0.389 | 0.918 | 0.438 | 0.745 |
| tronc, sortie | 0.991 | 1.106 | 1.721 | 0.601 | 1.282 |
| tronc, sortie normalisée | 1.073 | 0.916 | 1.057 | 0.587 | 1.055 |
| tête, entrée | 1.016 | 0.813 | 0.987 | 0.556 | 0.999 |
| tête, sortie couche 0 | 0.472 | 0.503 | 0.759 | 0.362 | 0.900 |
| tête, sortie couche 1 | 0.334 | 0.497 | 0.965 | 0.251 | 0.849 |

## tea_not_coffee / coffee_not_tea

- `tea_not_coffee` : P(yes) = 0.4235, métrique = -0.514
- `coffee_not_tea` : P(yes) = 0.9617, métrique = 5.369

Tokens modifiés : `Ġtea` → `Ġcoffee`, `Ġcoffee` → `Ġtea`

| État du flux résiduel | tokens modifiés | reste du contexte | question | marqueur false | marqueur true |
|---|---|---|---|---|---|
| tronc, entrée couche 0 | 1.059 | 0.000 | 0.000 | 0.000 | 0.000 |
| tronc, entrée couche 1 | 0.764 | 0.100 | 0.000 | 0.000 | 0.000 |
| tronc, entrée couche 2 | 0.742 | 0.054 | 0.000 | 0.000 | 0.000 |
| tronc, entrée couche 3 | 0.560 | 0.058 | 0.068 | 0.008 | 0.004 |
| tronc, entrée couche 4 | 0.551 | 0.078 | 0.074 | 0.006 | 0.003 |
| tronc, entrée couche 5 | 0.801 | 0.088 | 0.076 | 0.004 | 0.002 |
| tronc, entrée couche 6 | 0.660 | 0.091 | 0.137 | 0.018 | 0.011 |
| tronc, entrée couche 7 | 0.621 | 0.113 | 0.147 | 0.016 | 0.010 |
| tronc, entrée couche 8 | 0.571 | 0.204 | 0.158 | 0.014 | 0.008 |
| tronc, entrée couche 9 | 0.526 | 0.185 | 0.295 | 0.054 | 0.049 |
| tronc, entrée couche 10 | 0.526 | 0.239 | 0.375 | 0.093 | 0.057 |
| tronc, entrée couche 11 | 0.638 | 0.254 | 0.338 | 0.374 | 0.431 |
| tronc, entrée couche 12 | 0.625 | 0.254 | 0.561 | 0.387 | 0.507 |
| tronc, entrée couche 13 | 0.610 | 0.256 | 0.560 | 0.359 | 0.575 |
| tronc, entrée couche 14 | 0.842 | 0.302 | 0.665 | 0.400 | 0.767 |
| tronc, entrée couche 15 | 0.484 | 0.250 | 0.580 | 0.353 | 0.744 |
| tronc, sortie | 0.944 | 0.396 | 0.992 | 0.650 | 1.118 |
| tronc, sortie normalisée | 0.831 | 0.391 | 0.778 | 0.524 | 1.169 |
| tête, entrée | 0.782 | 0.371 | 0.728 | 0.493 | 1.065 |
| tête, sortie couche 0 | 0.567 | 0.275 | 0.919 | 0.356 | 1.381 |
| tête, sortie couche 1 | 0.298 | 0.154 | 0.437 | 0.272 | 0.722 |

## fever_high / fever_normal

- `fever_high` : P(yes) = 0.9912, métrique = 7.863
- `fever_normal` : P(yes) = 0.9826, métrique = 6.717

Tokens modifiés : `39` → `36`, `2` → `8`

| État du flux résiduel | tokens modifiés | reste du contexte | question | marqueur false | marqueur true |
|---|---|---|---|---|---|
| tronc, entrée couche 0 | 1.028 | 0.000 | 0.000 | 0.000 | 0.000 |
| tronc, entrée couche 1 | 0.783 | 0.192 | 0.000 | 0.000 | 0.000 |
| tronc, entrée couche 2 | 0.732 | 0.200 | 0.000 | 0.000 | 0.000 |
| tronc, entrée couche 3 | 0.595 | 0.188 | 0.012 | 0.007 | 0.004 |
| tronc, entrée couche 4 | 0.484 | 0.199 | 0.013 | 0.006 | 0.004 |
| tronc, entrée couche 5 | 0.721 | 0.172 | 0.013 | 0.004 | 0.002 |
| tronc, entrée couche 6 | 0.515 | 0.127 | 0.022 | 0.011 | 0.007 |
| tronc, entrée couche 7 | 0.490 | 0.132 | 0.020 | 0.010 | 0.006 |
| tronc, entrée couche 8 | 0.518 | 0.131 | 0.018 | 0.009 | 0.005 |
| tronc, entrée couche 9 | 0.497 | 0.132 | 0.064 | 0.017 | 0.021 |
| tronc, entrée couche 10 | 0.629 | 0.159 | 0.088 | 0.018 | 0.021 |
| tronc, entrée couche 11 | 0.516 | 0.154 | 0.114 | 0.058 | 0.118 |
| tronc, entrée couche 12 | 0.569 | 0.203 | 0.155 | 0.060 | 0.148 |
| tronc, entrée couche 13 | 0.574 | 0.352 | 0.174 | 0.085 | 0.154 |
| tronc, entrée couche 14 | 0.728 | 0.471 | 0.233 | 0.110 | 0.187 |
| tronc, entrée couche 15 | 0.677 | 0.410 | 0.282 | 0.154 | 0.207 |
| tronc, sortie | 0.971 | 0.630 | 0.365 | 0.226 | 0.323 |
| tronc, sortie normalisée | 0.880 | 0.582 | 0.400 | 0.236 | 0.334 |
| tête, entrée | 0.833 | 0.534 | 0.369 | 0.218 | 0.309 |
| tête, sortie couche 0 | 0.588 | 0.369 | 0.303 | 0.070 | 0.190 |
| tête, sortie couche 1 | 0.352 | 0.203 | 0.251 | 0.035 | 0.158 |
