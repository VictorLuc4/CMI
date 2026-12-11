# Graphe — inv_strong_2

Phrase citée : « Its chief executive enjoys sailing on weekends. »

Δm = m(x) − m(x') = -0,62 − (+0,65) = -1,27. Les effets sont en part de Δm.

## Unités du circuit (24), dans l'ordre de la recherche

- `trunk.8.attn@marqueurs` : seule, D 32,8 %, N 28,5 %
- `head.0.mlp@marqueurs` : seule, D 90,3 %, N 94,0 %
- `trunk.0.conv@citée` : seule, D 62,0 %, N 94,5 %
- `trunk.12.attn@marqueurs` : seule, D 41,1 %, N 91,8 %
- `trunk.15.mlp@marqueurs` : seule, D 60,1 %, N 73,6 %
- `trunk.15.conv@marqueurs` : seule, D 1,2 %, N -17,5 %
- `head.1.mlp@marqueurs` : seule, D 19,1 %, N 21,8 %
- `trunk.10.mlp@marqueurs` : seule, D 102,9 %, N 138,2 %
- `trunk.13.mlp@marqueurs` : seule, D 125,0 %, N 113,4 %
- `trunk.13.conv@marqueurs` : seule, D 34,7 %, N 32,5 %
- `trunk.12.mlp@marqueurs` : seule, D 55,4 %, N 78,6 %
- `trunk.11.mlp@marqueurs` : seule, D 67,7 %, N 61,7 %
- `head.0.attn@marqueurs` : seule, D 8,6 %, N 10,3 %
- `trunk.10.attn@options` : seule, D 39,7 %, N 34,3 %
- `trunk.14.attn@marqueurs` : seule, D -33,6 %, N -31,6 %
- `trunk.10.mlp@options` : seule, D 30,1 %, N 28,7 %
- `trunk.8.attn@question` : seule, D 105,9 %, N 97,2 %
- `trunk.5.attn@question` : seule, D 50,4 %, N -28,8 %
- `trunk.11.mlp@options` : seule, D 19,4 %, N 3,2 %
- `trunk.14.mlp@marqueurs` : seule, D 45,3 %, N 58,3 %
- `trunk.4.mlp@citée` : seule, D -9,6 %, N 114,9 %
- `trunk.9.mlp@marqueurs` : seule, D 12,2 %, N 1,9 %
- `trunk.0.mlp@citée` : seule, D 9,2 %, N 101,9 %
- `trunk.5.attn@marqueurs` : seule, D 4,5 %, N 11,6 %

## Arêtes depuis la phrase citée

- `entrée@citée` → `trunk.0.conv@citée` : D 148,3 %, N 99,8 %
- `entrée@citée` → `trunk.0.mlp@citée` : D 5,5 %, N 83,6 %
- `entrée@citée` → `trunk.5.attn@marqueurs` : D -3,7 %, N -41,4 %
- `entrée@citée` → `trunk.5.attn@question` : D -3,9 %, N -32,5 %
- `entrée@citée` → `trunk.4.mlp@citée` : D -0,6 %, N -12,7 %
- `entrée@citée` → `trunk.8.attn@question` : D -5,2 %, N -4,2 %
- `entrée@citée` → `trunk.8.attn@marqueurs` : D -1,8 %, N -3,0 %
- `entrée@citée` → `trunk.9.mlp@marqueurs` : D -1,5 %, N -1,4 %
- `entrée@citée` → `trunk.10.attn@options` : D -0,2 %, N 1,3 %
- `entrée@citée` → `trunk.10.mlp@marqueurs` : D -0,5 %, N 1,3 %
- `entrée@citée` → `trunk.10.mlp@options` : D -0,5 %, N 1,3 %
- `entrée@citée` → `trunk.12.mlp@marqueurs` : D 0,4 %, N 0,7 %
- `entrée@citée` → `trunk.13.conv@marqueurs` : D 0,2 %, N 0,6 %
- `entrée@citée` → `trunk.14.attn@marqueurs` : D 0,1 %, N 0,4 %
- `entrée@citée` → `trunk.13.mlp@marqueurs` : D 0,1 %, N 0,3 %
- `entrée@citée` → `trunk.12.attn@marqueurs` : D 1,1 %, N 0,2 %
- `entrée@citée` → `trunk.11.mlp@marqueurs` : D 0,1 %, N 0,1 %
- `entrée@citée` → `trunk.11.mlp@options` : D 0,1 %, N 0,1 %
- `entrée@citée` → `trunk.15.conv@marqueurs` : D -0,0 %, N 0,0 %
- `entrée@citée` → `head.0.attn@marqueurs` : D 0,0 %, N 0,0 %
- `entrée@citée` → `trunk.15.mlp@marqueurs` : D 0,0 %, N 0,0 %
- `entrée@citée` → `trunk.14.mlp@marqueurs` : D -0,0 %, N 0,0 %
- `entrée@citée` → `head.0.mlp@marqueurs` : D 0,0 %, N 0,0 %
- `entrée@citée` → `head.1.mlp@marqueurs` : D -0,0 %, N -0,0 %

## Écritures directes vers la décision

- `head.0.mlp@marqueurs` → `décision` : D 69,7 %, N 73,0 %
- `head.1.mlp@marqueurs` → `décision` : D 19,1 %, N 21,8 %
- `trunk.15.mlp@marqueurs` → `décision` : D 2,7 %, N 4,7 %
- `trunk.14.mlp@marqueurs` → `décision` : D 0,5 %, N 1,4 %
- `trunk.12.mlp@marqueurs` → `décision` : D 0,7 %, N 0,9 %
- `head.0.attn@marqueurs` → `décision` : D 0,7 %, N 0,8 %
- `trunk.13.mlp@marqueurs` → `décision` : D 0,5 %, N 0,8 %
- `trunk.14.attn@marqueurs` → `décision` : D -0,5 %, N -0,7 %
- `trunk.15.conv@marqueurs` → `décision` : D -0,0 %, N -0,5 %
- `trunk.12.attn@marqueurs` → `décision` : D 0,1 %, N 0,2 %
- `trunk.11.mlp@marqueurs` → `décision` : D 0,1 %, N 0,2 %
- `trunk.10.mlp@marqueurs` → `décision` : D -0,1 %, N -0,2 %
- `trunk.8.attn@marqueurs` → `décision` : D 0,0 %, N 0,1 %
- `trunk.9.mlp@marqueurs` → `décision` : D 0,1 %, N 0,1 %
- `trunk.13.conv@marqueurs` → `décision` : D 0,0 %, N -0,0 %
- `trunk.5.attn@marqueurs` → `décision` : D 0,0 %, N 0,0 %
- `trunk.0.conv@citée` → `décision` : D -0,0 %, N -0,0 %
- `trunk.10.attn@options` → `décision` : D -0,0 %, N -0,0 %
- `trunk.10.mlp@options` → `décision` : D -0,0 %, N -0,0 %
- `trunk.8.attn@question` → `décision` : D -0,0 %, N -0,0 %
- `trunk.5.attn@question` → `décision` : D -0,0 %, N -0,0 %
- `trunk.11.mlp@options` → `décision` : D -0,0 %, N -0,0 %
- `trunk.4.mlp@citée` → `décision` : D -0,0 %, N -0,0 %
- `trunk.0.mlp@citée` → `décision` : D -0,0 %, N -0,0 %

## Arêtes entre unités, les dix plus fortes par |N|

- `trunk.13.mlp@marqueurs` → `trunk.14.attn@marqueurs` : D 120,8 %, N 110,9 %
- `trunk.5.attn@question` → `trunk.8.attn@question` : D 91,3 %, N 101,5 %
- `trunk.13.mlp@marqueurs` → `trunk.14.mlp@marqueurs` : D 86,9 %, N 97,5 %
- `trunk.0.conv@citée` → `trunk.0.mlp@citée` : D 62,0 %, N 94,5 %
- `trunk.10.mlp@marqueurs` → `trunk.11.mlp@marqueurs` : D 67,6 %, N 92,4 %
- `trunk.12.attn@marqueurs` → `trunk.12.mlp@marqueurs` : D 41,1 %, N 91,8 %
- `head.0.mlp@marqueurs` → `head.1.mlp@marqueurs` : D 89,7 %, N 90,1 %
- `trunk.0.conv@citée` → `trunk.5.attn@question` : D 94,0 %, N 87,7 %
- `trunk.10.mlp@marqueurs` → `trunk.11.mlp@options` : D 34,3 %, N 85,9 %
- `trunk.0.conv@citée` → `trunk.5.attn@marqueurs` : D 58,4 %, N 84,3 %
