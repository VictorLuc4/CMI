# Graph — inv_strong_2

Cited sentence: "Its chief executive enjoys sailing on weekends."

Δm = m(x) − m(x') = -0.62 − (+0.65) = -1.27. Effects are shares of Δm.

## Circuit units (24), in search order

- `trunk.8.attn@marqueurs`: alone, D 32.8%, N 28.5%
- `head.0.mlp@marqueurs`: alone, D 90.3%, N 94.0%
- `trunk.0.conv@citée`: alone, D 62.0%, N 94.5%
- `trunk.12.attn@marqueurs`: alone, D 41.1%, N 91.8%
- `trunk.15.mlp@marqueurs`: alone, D 60.1%, N 73.6%
- `trunk.15.conv@marqueurs`: alone, D 1.2%, N -17.5%
- `head.1.mlp@marqueurs`: alone, D 19.1%, N 21.8%
- `trunk.10.mlp@marqueurs`: alone, D 102.9%, N 138.2%
- `trunk.13.mlp@marqueurs`: alone, D 125.0%, N 113.4%
- `trunk.13.conv@marqueurs`: alone, D 34.7%, N 32.5%
- `trunk.12.mlp@marqueurs`: alone, D 55.4%, N 78.6%
- `trunk.11.mlp@marqueurs`: alone, D 67.7%, N 61.7%
- `head.0.attn@marqueurs`: alone, D 8.6%, N 10.3%
- `trunk.10.attn@options`: alone, D 39.7%, N 34.3%
- `trunk.14.attn@marqueurs`: alone, D -33.6%, N -31.6%
- `trunk.10.mlp@options`: alone, D 30.1%, N 28.7%
- `trunk.8.attn@question`: alone, D 105.9%, N 97.2%
- `trunk.5.attn@question`: alone, D 50.4%, N -28.8%
- `trunk.11.mlp@options`: alone, D 19.4%, N 3.2%
- `trunk.14.mlp@marqueurs`: alone, D 45.3%, N 58.3%
- `trunk.4.mlp@citée`: alone, D -9.6%, N 114.9%
- `trunk.9.mlp@marqueurs`: alone, D 12.2%, N 1.9%
- `trunk.0.mlp@citée`: alone, D 9.2%, N 101.9%
- `trunk.5.attn@marqueurs`: alone, D 4.5%, N 11.6%

## Edges from the cited sentence

- `entrée@citée` → `trunk.0.conv@citée`: D 148.3%, N 99.8%
- `entrée@citée` → `trunk.0.mlp@citée`: D 5.5%, N 83.6%
- `entrée@citée` → `trunk.5.attn@marqueurs`: D -3.7%, N -41.4%
- `entrée@citée` → `trunk.5.attn@question`: D -3.9%, N -32.5%
- `entrée@citée` → `trunk.4.mlp@citée`: D -0.6%, N -12.7%
- `entrée@citée` → `trunk.8.attn@question`: D -5.2%, N -4.2%
- `entrée@citée` → `trunk.8.attn@marqueurs`: D -1.8%, N -3.0%
- `entrée@citée` → `trunk.9.mlp@marqueurs`: D -1.5%, N -1.4%
- `entrée@citée` → `trunk.10.attn@options`: D -0.2%, N 1.3%
- `entrée@citée` → `trunk.10.mlp@marqueurs`: D -0.5%, N 1.3%
- `entrée@citée` → `trunk.10.mlp@options`: D -0.5%, N 1.3%
- `entrée@citée` → `trunk.12.mlp@marqueurs`: D 0.4%, N 0.7%
- `entrée@citée` → `trunk.13.conv@marqueurs`: D 0.2%, N 0.6%
- `entrée@citée` → `trunk.14.attn@marqueurs`: D 0.1%, N 0.4%
- `entrée@citée` → `trunk.13.mlp@marqueurs`: D 0.1%, N 0.3%
- `entrée@citée` → `trunk.12.attn@marqueurs`: D 1.1%, N 0.2%
- `entrée@citée` → `trunk.11.mlp@marqueurs`: D 0.1%, N 0.1%
- `entrée@citée` → `trunk.11.mlp@options`: D 0.1%, N 0.1%
- `entrée@citée` → `trunk.15.conv@marqueurs`: D -0.0%, N 0.0%
- `entrée@citée` → `head.0.attn@marqueurs`: D 0.0%, N 0.0%
- `entrée@citée` → `trunk.15.mlp@marqueurs`: D 0.0%, N 0.0%
- `entrée@citée` → `trunk.14.mlp@marqueurs`: D -0.0%, N 0.0%
- `entrée@citée` → `head.0.mlp@marqueurs`: D 0.0%, N 0.0%
- `entrée@citée` → `head.1.mlp@marqueurs`: D -0.0%, N -0.0%

## Direct writes to the decision

- `head.0.mlp@marqueurs` → `décision`: D 69.7%, N 73.0%
- `head.1.mlp@marqueurs` → `décision`: D 19.1%, N 21.8%
- `trunk.15.mlp@marqueurs` → `décision`: D 2.7%, N 4.7%
- `trunk.14.mlp@marqueurs` → `décision`: D 0.5%, N 1.4%
- `trunk.12.mlp@marqueurs` → `décision`: D 0.7%, N 0.9%
- `head.0.attn@marqueurs` → `décision`: D 0.7%, N 0.8%
- `trunk.13.mlp@marqueurs` → `décision`: D 0.5%, N 0.8%
- `trunk.14.attn@marqueurs` → `décision`: D -0.5%, N -0.7%
- `trunk.15.conv@marqueurs` → `décision`: D -0.0%, N -0.5%
- `trunk.12.attn@marqueurs` → `décision`: D 0.1%, N 0.2%
- `trunk.11.mlp@marqueurs` → `décision`: D 0.1%, N 0.2%
- `trunk.10.mlp@marqueurs` → `décision`: D -0.1%, N -0.2%
- `trunk.8.attn@marqueurs` → `décision`: D 0.0%, N 0.1%
- `trunk.9.mlp@marqueurs` → `décision`: D 0.1%, N 0.1%
- `trunk.13.conv@marqueurs` → `décision`: D 0.0%, N -0.0%
- `trunk.5.attn@marqueurs` → `décision`: D 0.0%, N 0.0%
- `trunk.0.conv@citée` → `décision`: D -0.0%, N -0.0%
- `trunk.10.attn@options` → `décision`: D -0.0%, N -0.0%
- `trunk.10.mlp@options` → `décision`: D -0.0%, N -0.0%
- `trunk.8.attn@question` → `décision`: D -0.0%, N -0.0%
- `trunk.5.attn@question` → `décision`: D -0.0%, N -0.0%
- `trunk.11.mlp@options` → `décision`: D -0.0%, N -0.0%
- `trunk.4.mlp@citée` → `décision`: D -0.0%, N -0.0%
- `trunk.0.mlp@citée` → `décision`: D -0.0%, N -0.0%

## Edges between units, the ten strongest by |N|

- `trunk.13.mlp@marqueurs` → `trunk.14.attn@marqueurs`: D 120.8%, N 110.9%
- `trunk.5.attn@question` → `trunk.8.attn@question`: D 91.3%, N 101.5%
- `trunk.13.mlp@marqueurs` → `trunk.14.mlp@marqueurs`: D 86.9%, N 97.5%
- `trunk.0.conv@citée` → `trunk.0.mlp@citée`: D 62.0%, N 94.5%
- `trunk.10.mlp@marqueurs` → `trunk.11.mlp@marqueurs`: D 67.6%, N 92.4%
- `trunk.12.attn@marqueurs` → `trunk.12.mlp@marqueurs`: D 41.1%, N 91.8%
- `head.0.mlp@marqueurs` → `head.1.mlp@marqueurs`: D 89.7%, N 90.1%
- `trunk.0.conv@citée` → `trunk.5.attn@question`: D 94.0%, N 87.7%
- `trunk.10.mlp@marqueurs` → `trunk.11.mlp@options`: D 34.3%, N 85.9%
- `trunk.0.conv@citée` → `trunk.5.attn@marqueurs`: D 58.4%, N 84.3%
