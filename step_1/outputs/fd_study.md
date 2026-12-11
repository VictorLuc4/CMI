# Étude des différences finies

Généré par `uv run step_1/fd_study.py`. Ne pas modifier à la main.

Écart relatif |différence finie − ‖g‖| / ‖g‖ dans la direction du gradient, sur 8 cas × 145 points.

| Méthode | médiane | 90e centile | max | ≤ 1e-3 | ≤ 1e-2 |
|---|---|---|---|---|---|
| centrée, variation visée 0.001 | 2.0e-03 | 1.2e-02 | 5.0e-02 | 35.7% | 88.2% |
| centrée, variation visée 0.01 | 4.0e-04 | 1.6e-03 | 4.3e-01 | 78.8% | 99.8% |
| centrée, variation visée 0.1 | 1.2e-03 | 2.5e-03 | 6.9e-01 | 42.6% | 94.7% |
| centrée, variation visée 1 | 6.5e-03 | 2.3e-02 | 7.4e-01 | 11.3% | 64.8% |
| Richardson, variation visée 0.1 | 7.3e-04 | 2.1e-03 | 6.1e-01 | 62.8% | 99.4% |

## Pires points

| Méthode | écart max : point (cas, écart) | points au-dessus de 1e-2 dans les 8 cas |
|---|---|---|
| centrée, variation visée 0.001 | `trunk.7.mixer_out` (password, 5.0e-02) | — |
| centrée, variation visée 0.01 | `head.1.attn_in` (tea_not_coffee, 4.3e-01) | — |
| centrée, variation visée 0.1 | `head.1.attn_in` (tea_not_coffee, 6.9e-01) | `head.1.attn_in` |
| centrée, variation visée 1 | `head.1.attn_in` (tea_not_coffee, 7.4e-01) | `head.0.attn_in`, `head.1.attn_in` |
| Richardson, variation visée 0.1 | `head.1.attn_in` (tea_not_coffee, 6.1e-01) | — |
