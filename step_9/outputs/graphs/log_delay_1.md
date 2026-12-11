# Graphe — log_delay_1

Phrase citée : « The delivery truck broke down this morning. »

Δm = m(x) − m(x') = -2,86 − (-1,84) = -1,02. Les effets sont en part de Δm.

## Unités du circuit (28), dans l'ordre de la recherche

- `head.0.attn@marqueurs` : seule, D -1,1 %, N 5,2 %
- `head.0.mlp@marqueurs` : seule, D 76,9 %, N 95,2 %
- `trunk.15.mlp@citée` : seule, D -0,3 %, N 3,1 %
- `head.1.mlp@marqueurs` : seule, D 28,1 %, N 57,1 %
- `trunk.15.conv@citée` : seule, D -2,3 %, N 1,9 %
- `trunk.14.attn@citée` : seule, D -2,4 %, N -8,6 %
- `trunk.12.attn@citée` : seule, D 25,0 %, N -0,8 %
- `trunk.14.attn@marqueurs` : seule, D -63,2 %, N 9,4 %
- `trunk.14.mlp@marqueurs` : seule, D -32,8 %, N 21,4 %
- `trunk.15.mlp@marqueurs` : seule, D -9,5 %, N 1,1 %
- `trunk.6.mlp@citée` : seule, D 53,7 %, N -137,2 %
- `trunk.8.attn@citée` : seule, D 38,3 %, N 34,5 %
- `trunk.10.attn@citée` : seule, D -25,0 %, N -22,8 %
- `trunk.10.mlp@citée` : seule, D -25,6 %, N -4,8 %
- `trunk.15.conv@marqueurs` : seule, D -5,3 %, N 27,3 %
- `trunk.0.conv@contexte` : seule, D -80,4 %, N 39,6 %
- `trunk.10.attn@marqueurs` : seule, D -50,1 %, N 102,5 %
- `trunk.10.mlp@marqueurs` : seule, D -63,7 %, N 4,2 %
- `trunk.13.mlp@marqueurs` : seule, D -28,0 %, N 117,1 %
- `trunk.5.mlp@contexte` : seule, D -298,1 %, N -100,1 %
- `trunk.11.mlp@marqueurs` : seule, D -82,4 %, N 36,2 %
- `trunk.13.conv@marqueurs` : seule, D -110,4 %, N -62,2 %
- `trunk.12.mlp@marqueurs` : seule, D -87,6 %, N -96,5 %
- `trunk.0.conv@délimiteurs` : seule, D 16,5 %, N 261,7 %
- `trunk.5.attn@citée` : seule, D 63,7 %, N 87,1 %
- `trunk.4.mlp@délimiteurs` : seule, D -16,5 %, N 94,3 %
- `trunk.9.conv@question` : seule, D -136,1 %, N 34,8 %
- `trunk.9.mlp@question` : seule, D 45,4 %, N 63,5 %

## Arêtes depuis la phrase citée

- `entrée@citée` → `trunk.0.conv@délimiteurs` : D 41,1 %, N 258,1 %
- `entrée@citée` → `trunk.6.mlp@citée` : D 11,0 %, N 94,0 %
- `entrée@citée` → `trunk.0.conv@contexte` : D -73,7 %, N -83,8 %
- `entrée@citée` → `trunk.5.mlp@contexte` : D 10,1 %, N 46,4 %
- `entrée@citée` → `trunk.8.attn@citée` : D 4,9 %, N -45,7 %
- `entrée@citée` → `trunk.5.attn@citée` : D 8,0 %, N 32,9 %
- `entrée@citée` → `trunk.4.mlp@délimiteurs` : D 5,0 %, N -30,7 %
- `entrée@citée` → `trunk.9.mlp@question` : D -0,1 %, N -15,3 %
- `entrée@citée` → `trunk.10.attn@marqueurs` : D 1,8 %, N -10,7 %
- `entrée@citée` → `trunk.9.conv@question` : D 3,6 %, N -7,4 %
- `entrée@citée` → `trunk.10.mlp@marqueurs` : D -0,8 %, N -4,2 %
- `entrée@citée` → `trunk.10.mlp@citée` : D -0,8 %, N -3,5 %
- `entrée@citée` → `trunk.12.attn@citée` : D 0,5 %, N -2,7 %
- `entrée@citée` → `trunk.10.attn@citée` : D -1,5 %, N -2,5 %
- `entrée@citée` → `trunk.11.mlp@marqueurs` : D -0,4 %, N -2,3 %
- `entrée@citée` → `trunk.12.mlp@marqueurs` : D 0,4 %, N -2,0 %
- `entrée@citée` → `trunk.13.mlp@marqueurs` : D 0,3 %, N -1,8 %
- `entrée@citée` → `trunk.14.attn@marqueurs` : D 0,1 %, N -1,8 %
- `entrée@citée` → `trunk.13.conv@marqueurs` : D 0,4 %, N -1,7 %
- `entrée@citée` → `trunk.14.attn@citée` : D 0,2 %, N 0,1 %
- `entrée@citée` → `trunk.15.conv@citée` : D 0,1 %, N 0,1 %
- `entrée@citée` → `trunk.14.mlp@marqueurs` : D 0,1 %, N 0,0 %
- `entrée@citée` → `trunk.15.mlp@marqueurs` : D 0,0 %, N 0,0 %
- `entrée@citée` → `head.0.attn@marqueurs` : D 0,0 %, N 0,0 %
- `entrée@citée` → `trunk.15.mlp@citée` : D 0,1 %, N 0,0 %
- `entrée@citée` → `trunk.15.conv@marqueurs` : D 0,1 %, N 0,0 %
- `entrée@citée` → `head.0.mlp@marqueurs` : D 0,0 %, N 0,0 %
- `entrée@citée` → `head.1.mlp@marqueurs` : D -0,0 %, N -0,0 %

## Écritures directes vers la décision

- `head.0.mlp@marqueurs` → `décision` : D 38,0 %, N 72,1 %
- `head.1.mlp@marqueurs` → `décision` : D 28,1 %, N 57,1 %
- `trunk.14.mlp@marqueurs` → `décision` : D 1,7 %, N 4,3 %
- `trunk.15.mlp@marqueurs` → `décision` : D 0,2 %, N 2,1 %
- `trunk.13.mlp@marqueurs` → `décision` : D 1,2 %, N 1,9 %
- `trunk.13.conv@marqueurs` → `décision` : D 0,2 %, N 0,5 %
- `trunk.14.attn@marqueurs` → `décision` : D -0,4 %, N -0,4 %
- `head.0.attn@marqueurs` → `décision` : D 0,1 %, N 0,3 %
- `trunk.11.mlp@marqueurs` → `décision` : D 0,1 %, N -0,2 %
- `trunk.10.attn@marqueurs` → `décision` : D 0,0 %, N 0,2 %
- `trunk.10.mlp@marqueurs` → `décision` : D -0,1 %, N -0,1 %
- `trunk.12.mlp@marqueurs` → `décision` : D -0,5 %, N -0,1 %
- `trunk.15.conv@marqueurs` → `décision` : D -0,2 %, N -0,1 %
- `trunk.15.mlp@citée` → `décision` : D -0,0 %, N -0,0 %
- `trunk.15.conv@citée` → `décision` : D -0,0 %, N -0,0 %
- `trunk.14.attn@citée` → `décision` : D -0,0 %, N -0,0 %
- `trunk.12.attn@citée` → `décision` : D -0,0 %, N -0,0 %
- `trunk.6.mlp@citée` → `décision` : D -0,0 %, N -0,0 %
- `trunk.8.attn@citée` → `décision` : D -0,0 %, N -0,0 %
- `trunk.10.attn@citée` → `décision` : D -0,0 %, N -0,0 %
- `trunk.10.mlp@citée` → `décision` : D -0,0 %, N -0,0 %
- `trunk.0.conv@contexte` → `décision` : D -0,0 %, N -0,0 %
- `trunk.5.mlp@contexte` → `décision` : D -0,0 %, N -0,0 %
- `trunk.0.conv@délimiteurs` → `décision` : D -0,0 %, N -0,0 %
- `trunk.5.attn@citée` → `décision` : D -0,0 %, N -0,0 %
- `trunk.4.mlp@délimiteurs` → `décision` : D -0,0 %, N -0,0 %
- `trunk.9.conv@question` → `décision` : D -0,0 %, N -0,0 %
- `trunk.9.mlp@question` → `décision` : D -0,0 %, N -0,0 %

## Arêtes entre unités, les dix plus fortes par |N|

- `trunk.5.attn@citée` → `trunk.5.mlp@contexte` : D 59,4 %, N 191,5 %
- `trunk.8.attn@citée` → `trunk.9.conv@question` : D -49,9 %, N -187,1 %
- `trunk.13.mlp@marqueurs` → `trunk.14.attn@marqueurs` : D -27,3 %, N 113,5 %
- `trunk.12.mlp@marqueurs` → `trunk.14.attn@marqueurs` : D -72,9 %, N -106,7 %
- `trunk.8.attn@citée` → `trunk.9.mlp@question` : D -62,5 %, N -105,8 %
- `head.0.mlp@marqueurs` → `head.1.mlp@marqueurs` : D 78,2 %, N 103,8 %
- `trunk.10.attn@marqueurs` → `trunk.10.mlp@marqueurs` : D -50,1 %, N 102,5 %
- `trunk.11.mlp@marqueurs` → `trunk.13.conv@marqueurs` : D 83,9 %, N 97,7 %
- `trunk.12.mlp@marqueurs` → `trunk.13.conv@marqueurs` : D -87,2 %, N -95,4 %
- `trunk.4.mlp@délimiteurs` → `trunk.6.mlp@citée` : D 51,7 %, N 94,3 %
