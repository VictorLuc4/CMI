# Graph — log_shipped_3

Cited sentence: "The order was dispatched from the warehouse on Monday."

Δm = m(x) − m(x') = +7.31 − (-0.89) = +8.21. Effects are shares of Δm.

## Circuit units (32), in search order

- `trunk.10.attn@marqueurs`: alone, D 25.3%, N 15.2%
- `head.0.mlp@marqueurs`: alone, D 88.6%, N 92.9%
- `trunk.14.attn@marqueurs`: alone, D 62.3%, N 74.6%
- `trunk.14.mlp@marqueurs`: alone, D 41.7%, N 48.6%
- `trunk.15.mlp@marqueurs`: alone, D 58.0%, N 65.1%
- `head.1.mlp@marqueurs`: alone, D 27.0%, N 30.7%
- `trunk.8.attn@contexte`: alone, D 5.6%, N 23.8%
- `trunk.15.conv@marqueurs`: alone, D 9.2%, N -7.8%
- `trunk.12.mlp@marqueurs`: alone, D 0.7%, N 10.8%
- `trunk.10.mlp@contexte`: alone, D 3.8%, N 12.2%
- `trunk.13.mlp@marqueurs`: alone, D 27.7%, N 40.6%
- `trunk.13.mlp@contexte`: alone, D -11.5%, N 5.2%
- `head.0.attn@marqueurs`: alone, D 5.3%, N 13.8%
- `trunk.7.conv@contexte`: alone, D 9.7%, N 8.3%
- `trunk.12.mlp@contexte`: alone, D -18.9%, N 3.2%
- `trunk.0.conv@citée`: alone, D -1.9%, N 85.2%
- `trunk.6.conv@citée`: alone, D -4.5%, N 8.9%
- `trunk.9.mlp@citée`: alone, D -2.3%, N -2.1%
- `trunk.11.mlp@citée`: alone, D 6.3%, N 0.0%
- `trunk.13.mlp@citée`: alone, D -0.6%, N 3.4%
- `trunk.11.conv@citée`: alone, D -1.3%, N 4.7%
- `trunk.5.attn@contexte`: alone, D -11.0%, N 16.9%
- `trunk.9.mlp@contexte`: alone, D -13.6%, N 19.8%
- `trunk.4.mlp@citée`: alone, D 6.3%, N 89.8%
- `trunk.0.mlp@citée`: alone, D 6.6%, N 8.0%
- `trunk.13.conv@citée`: alone, D 1.1%, N -0.7%
- `trunk.1.conv@citée`: alone, D 3.5%, N 11.3%
- `trunk.12.attn@délimiteurs`: alone, D 19.4%, N 3.2%
- `trunk.11.mlp@marqueurs`: alone, D 2.2%, N 13.4%
- `trunk.11.conv@marqueurs`: alone, D 2.0%, N 12.3%
- `trunk.4.conv@contexte`: alone, D 4.6%, N 3.0%
- `trunk.11.mlp@contexte`: alone, D -24.6%, N 2.0%

## Edges from the cited sentence

- `entrée@citée` → `trunk.0.mlp@citée`: D 4.9%, N 129.2%
- `entrée@citée` → `trunk.1.conv@citée`: D 3.7%, N 99.5%
- `entrée@citée` → `trunk.0.conv@citée`: D 110.1%, N 88.2%
- `entrée@citée` → `trunk.6.conv@citée`: D 0.2%, N 3.3%
- `entrée@citée` → `trunk.7.conv@contexte`: D 0.4%, N -2.8%
- `entrée@citée` → `trunk.5.attn@contexte`: D -0.2%, N 2.8%
- `entrée@citée` → `trunk.9.mlp@contexte`: D 0.2%, N -1.8%
- `entrée@citée` → `trunk.8.attn@contexte`: D 1.7%, N -1.3%
- `entrée@citée` → `trunk.4.mlp@citée`: D 0.9%, N -1.2%
- `entrée@citée` → `trunk.4.conv@contexte`: D 0.8%, N -1.2%
- `entrée@citée` → `trunk.12.attn@délimiteurs`: D 0.1%, N -1.1%
- `entrée@citée` → `trunk.11.mlp@marqueurs`: D 0.1%, N -1.0%
- `entrée@citée` → `trunk.11.mlp@contexte`: D 0.1%, N -1.0%
- `entrée@citée` → `trunk.10.attn@marqueurs`: D 0.3%, N -0.9%
- `entrée@citée` → `trunk.11.conv@citée`: D 0.2%, N -0.8%
- `entrée@citée` → `trunk.10.mlp@contexte`: D 0.1%, N -0.8%
- `entrée@citée` → `trunk.11.mlp@citée`: D 0.2%, N -0.7%
- `entrée@citée` → `trunk.11.conv@marqueurs`: D 0.2%, N -0.7%
- `entrée@citée` → `trunk.9.mlp@citée`: D 0.4%, N -0.6%
- `entrée@citée` → `trunk.12.mlp@marqueurs`: D 0.2%, N -0.6%
- `entrée@citée` → `trunk.12.mlp@contexte`: D 0.2%, N -0.6%
- `entrée@citée` → `trunk.13.conv@citée`: D 0.1%, N -0.6%
- `entrée@citée` → `trunk.13.mlp@citée`: D 0.1%, N -0.5%
- `entrée@citée` → `trunk.15.conv@marqueurs`: D -0.0%, N -0.1%
- `entrée@citée` → `trunk.14.mlp@marqueurs`: D 0.0%, N 0.1%
- `entrée@citée` → `trunk.14.attn@marqueurs`: D 0.1%, N -0.0%
- `entrée@citée` → `trunk.13.mlp@marqueurs`: D 0.1%, N 0.0%
- `entrée@citée` → `trunk.13.mlp@contexte`: D 0.1%, N 0.0%
- `entrée@citée` → `trunk.15.mlp@marqueurs`: D -0.0%, N -0.0%
- `entrée@citée` → `head.0.attn@marqueurs`: D -0.0%, N -0.0%
- `entrée@citée` → `head.0.mlp@marqueurs`: D 0.0%, N 0.0%
- `entrée@citée` → `head.1.mlp@marqueurs`: D 0.0%, N 0.0%

## Direct writes to the decision

- `head.0.mlp@marqueurs` → `décision`: D 59.4%, N 64.5%
- `head.1.mlp@marqueurs` → `décision`: D 27.0%, N 30.7%
- `trunk.15.mlp@marqueurs` → `décision`: D 3.0%, N 4.3%
- `trunk.14.mlp@marqueurs` → `décision`: D 0.9%, N 1.0%
- `trunk.14.attn@marqueurs` → `décision`: D 0.4%, N 0.7%
- `head.0.attn@marqueurs` → `décision`: D 0.5%, N 0.5%
- `trunk.15.conv@marqueurs` → `décision`: D 0.2%, N 0.3%
- `trunk.13.mlp@marqueurs` → `décision`: D 0.4%, N 0.2%
- `trunk.12.mlp@marqueurs` → `décision`: D 0.2%, N 0.1%
- `trunk.11.mlp@marqueurs` → `décision`: D 0.0%, N 0.1%
- `trunk.10.attn@marqueurs` → `décision`: D 0.0%, N 0.0%
- `trunk.11.conv@marqueurs` → `décision`: D -0.0%, N -0.0%
- `trunk.8.attn@contexte` → `décision`: D 0.0%, N 0.0%
- `trunk.10.mlp@contexte` → `décision`: D 0.0%, N 0.0%
- `trunk.13.mlp@contexte` → `décision`: D 0.0%, N 0.0%
- `trunk.7.conv@contexte` → `décision`: D 0.0%, N 0.0%
- `trunk.12.mlp@contexte` → `décision`: D 0.0%, N 0.0%
- `trunk.0.conv@citée` → `décision`: D 0.0%, N 0.0%
- `trunk.6.conv@citée` → `décision`: D 0.0%, N 0.0%
- `trunk.9.mlp@citée` → `décision`: D 0.0%, N 0.0%
- `trunk.11.mlp@citée` → `décision`: D 0.0%, N 0.0%
- `trunk.13.mlp@citée` → `décision`: D 0.0%, N 0.0%
- `trunk.11.conv@citée` → `décision`: D 0.0%, N 0.0%
- `trunk.5.attn@contexte` → `décision`: D 0.0%, N 0.0%
- `trunk.9.mlp@contexte` → `décision`: D 0.0%, N 0.0%
- `trunk.4.mlp@citée` → `décision`: D 0.0%, N 0.0%
- `trunk.0.mlp@citée` → `décision`: D 0.0%, N 0.0%
- `trunk.13.conv@citée` → `décision`: D 0.0%, N 0.0%
- `trunk.1.conv@citée` → `décision`: D 0.0%, N 0.0%
- `trunk.12.attn@délimiteurs` → `décision`: D 0.0%, N 0.0%
- `trunk.4.conv@contexte` → `décision`: D 0.0%, N 0.0%
- `trunk.11.mlp@contexte` → `décision`: D 0.0%, N 0.0%

## Edges between units, the ten strongest by |N|

- `trunk.0.conv@citée` → `trunk.4.mlp@citée`: D 40.7%, N 107.4%
- `trunk.0.conv@citée` → `trunk.4.conv@contexte`: D 41.0%, N 104.9%
- `head.0.mlp@marqueurs` → `head.1.mlp@marqueurs`: D 87.6%, N 90.8%
- `trunk.0.conv@citée` → `trunk.0.mlp@citée`: D -1.9%, N 85.2%
- `trunk.0.conv@citée` → `trunk.1.conv@citée`: D -12.0%, N 85.1%
- `trunk.14.attn@marqueurs` → `trunk.14.mlp@marqueurs`: D 62.3%, N 74.6%
- `trunk.0.conv@citée` → `trunk.5.attn@contexte`: D -24.4%, N 73.6%
- `trunk.15.mlp@marqueurs` → `head.0.attn@marqueurs`: D 58.0%, N 65.1%
- `trunk.15.mlp@marqueurs` → `head.0.mlp@marqueurs`: D 51.4%, N 60.3%
- `trunk.0.conv@citée` → `trunk.7.conv@contexte`: D 32.0%, N 60.2%
