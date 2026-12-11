# Step 3 — causal validation: summary

Produced by `step_3/report.py` from the outputs of `verify.py`, `effects.py`, `conductance.py` and `circuits.py`. All shares are percentages of Δm = m(a) − m(b). D: denoising (compute on b and restore the value from a). N: noising (compute on a and impose the value from b). Summaries are medians over the pairs of the set.

## Pair sets

| set | pair | format | changes | L | m(a) | m(b) | Δm | inversion |
|---|---|---|---|---|---|---|---|---|
| selection | sky | text | context | 36 | +9.90 | +1.02 | +8.88 | no |
| selection | drink | text | context | 38 | +5.37 | -0.51 | +5.88 | yes |
| selection | fever | json | context | 51 | +7.86 | +6.72 | +1.15 | no |
| selection | door | text | context | 36 | +11.17 | +4.21 | +6.96 | no |
| selection | light | text | context | 38 | +10.79 | -2.33 | +13.11 | yes |
| selection | age | text | context | 38 | +2.80 | +2.87 | -0.07 | no |
| selection | order | json | context | 48 | +9.65 | -4.30 | +13.95 | yes |
| selection | city | text | context | 39 | +10.65 | +0.13 | +10.52 | no |
| selection | basket | text | context | 39 | -0.03 | +0.42 | -0.45 | yes |
| selection | ask_drink | text | question | 35 | +7.67 | -0.78 | +8.46 | yes |
| selection | ask_day | text | question | 39 | +3.95 | -0.50 | +4.46 | yes |
| selection | exam | text | context | 39 | +9.51 | -6.17 | +15.68 | yes |
| selection | subscribed | json | context | 47 | +0.06 | -4.48 | +4.54 | yes |
| selection | cancel | text | context | 38 | +8.26 | +0.35 | +7.92 | no |
| selection | payment | text | context | 36 | +7.56 | -7.98 | +15.53 | yes |
| selection | weight | text | context | 43 | -0.15 | +1.56 | -1.71 | yes |
| test | train | text | context | 36 | +10.11 | +1.22 | +8.89 | no |
| test | pet | text | context | 37 | +6.81 | +1.22 | +5.58 | no |
| test | rain | text | context | 40 | +8.20 | +6.53 | +1.67 | no |
| test | flight | json | context | 48 | +11.36 | -1.23 | +12.58 | yes |
| test | allergy | text | context | 40 | +9.21 | -4.19 | +13.40 | yes |
| test | charging | json | context | 43 | +5.33 | -4.09 | +9.41 | yes |
| test | test_result | text | context | 38 | +7.07 | -9.02 | +16.09 | yes |
| test | coin | text | context | 39 | +7.27 | +3.92 | +3.35 | no |
| test | login | json | context | 46 | +4.35 | -8.71 | +13.06 | yes |
| test | refund | text | context | 40 | +6.25 | -4.91 | +11.16 | yes |
| test | ask_color | text | question | 36 | +9.27 | +1.13 | +8.15 | no |
| test | ask_language | text | question | 36 | +7.71 | -6.05 | +13.76 | yes |
| test | ask_office | json | question | 50 | +3.63 | -1.17 | +4.80 | yes |
| test | locked | json | context | 45 | +2.26 | -1.10 | +3.37 | yes |
| test | water | text | context | 36 | +10.38 | -4.48 | +14.86 | yes |
| test | baby | text | context | 36 | +8.50 | -1.64 | +10.13 | yes |
| test | milk | text | context | 36 | +8.97 | +5.24 | +3.73 | no |
| test | price | text | context | 43 | +0.70 | -0.03 | +0.73 | yes |
| test | fridge | text | context | 38 | +4.85 | +6.45 | -1.60 | no |

## Predictions from step 2

**P1.** At the input of layers 9 and 10, restoring the question restores more of Δm than restoring the modified tokens (pairs where the context changes).

| set | pairs | medians | verdict |
|---|---|---|---|
| selection | 14 | trunk.9 (input): question +71%, modified tokens +4%; trunk.10 (input): question +71%, modified tokens +6% | confirmed |
| test | 16 | trunk.9 (input): question +80%, modified tokens -10%; trunk.10 (input): question +79%, modified tokens -11% | confirmed |

**P2.** At the input of layer 11, restoring the markers restores at least 50% of Δm.

| set | pairs | medians | verdict |
|---|---|---|---|
| selection | 16 | trunk.11 (input): +65% | confirmed |
| test | 19 | trunk.11 (input): +60% | confirmed |

**P3.** Among the 16 heads of attention 10, head 6 has the largest denoising effect at the markers.

| set | pairs | medians | verdict |
|---|---|---|---|
| selection | 16 | top three: trunk.10.attn.h6 +38%, trunk.10.attn.h3 +7%, trunk.10.attn.h14 +4% | confirmed |
| test | 19 | top three: trunk.10.attn.h6 +47%, trunk.10.attn.h11 +5%, trunk.10.attn.h3 +5% | confirmed |

**P4.** Before attention 8 (input of layer 8), restoring the modified tokens restores at least 50% of Δm.

| set | pairs | medians | verdict |
|---|---|---|---|
| selection | 16 | trunk.8 (input): +77% | confirmed |
| test | 19 | trunk.8 (input): +65% | confirmed |

## Residual stream tracing

Share of Δm restored (D) or lost (N) when the residual stream is replaced, at one cut, at the positions of a single role only. Median over the pairs of the set.

### D, selection set

| cut | modifiés | contexte | question | options | marqueurs | délimiteurs |
|---|---|---|---|---|---|---|
| trunk.0 (input) | +100% | +0% | +0% | +0% | +0% | +0% |
| trunk.1 (input) | +99% | +0% | +0% | +0% | +0% | +0% |
| trunk.2 (input) | +99% | +1% | +0% | +0% | +0% | +0% |
| trunk.3 (input) | +100% | -1% | +1% | -0% | +0% | -0% |
| trunk.4 (input) | +98% | -2% | +2% | -0% | +0% | -0% |
| trunk.5 (input) | +98% | -2% | +2% | +0% | +0% | -1% |
| trunk.6 (input) | +82% | +4% | +27% | +1% | -0% | -1% |
| trunk.7 (input) | +83% | +3% | +28% | +1% | -0% | -1% |
| trunk.8 (input) | +77% | +9% | +35% | +1% | -0% | +1% |
| trunk.9 (input) | +8% | +2% | +62% | +8% | +1% | -0% |
| trunk.10 (input) | +11% | +3% | +62% | +8% | +2% | -0% |
| trunk.11 (input) | -2% | -1% | +13% | +31% | +65% | +8% |
| trunk.12 (input) | -2% | -1% | +12% | +30% | +70% | +6% |
| trunk.13 (input) | +0% | -1% | +3% | +5% | +84% | +6% |
| trunk.14 (input) | +0% | -1% | +4% | +1% | +87% | +4% |
| trunk.15 (input) | -0% | -0% | -0% | +0% | +98% | +0% |
| trunk output | -0% | -0% | -0% | -0% | +98% | -0% |

### N, selection set

| cut | modifiés | contexte | question | options | marqueurs | délimiteurs |
|---|---|---|---|---|---|---|
| trunk.0 (input) | +100% | +0% | +0% | +0% | +0% | +0% |
| trunk.1 (input) | +100% | +1% | +0% | +0% | +0% | +0% |
| trunk.2 (input) | +99% | +0% | +0% | +0% | +0% | +0% |
| trunk.3 (input) | +103% | -1% | +0% | -0% | +0% | -0% |
| trunk.4 (input) | +106% | -1% | +0% | -0% | +0% | -0% |
| trunk.5 (input) | +104% | -2% | -0% | -0% | -0% | -0% |
| trunk.6 (input) | +66% | +3% | +10% | +0% | +0% | +0% |
| trunk.7 (input) | +56% | +2% | +10% | +0% | +0% | +0% |
| trunk.8 (input) | +53% | +11% | +10% | +0% | +0% | +0% |
| trunk.9 (input) | +10% | +3% | +67% | +7% | -0% | -0% |
| trunk.10 (input) | +15% | +2% | +67% | +7% | -0% | -0% |
| trunk.11 (input) | +1% | +0% | +5% | +14% | +48% | +5% |
| trunk.12 (input) | +1% | +0% | +7% | +12% | +59% | +3% |
| trunk.13 (input) | -0% | -0% | +6% | -0% | +90% | +2% |
| trunk.14 (input) | +0% | -0% | +5% | +0% | +91% | -1% |
| trunk.15 (input) | -0% | +0% | -0% | -0% | +98% | +0% |
| trunk output | +0% | +0% | -0% | -0% | +101% | +0% |

### D, test set

| cut | modifiés | contexte | question | options | marqueurs | délimiteurs |
|---|---|---|---|---|---|---|
| trunk.0 (input) | +100% | +0% | +0% | +0% | +0% | +0% |
| trunk.1 (input) | +100% | +0% | +0% | +0% | +0% | +0% |
| trunk.2 (input) | +100% | +1% | +0% | +0% | +0% | +0% |
| trunk.3 (input) | +97% | +2% | +3% | -0% | -0% | -0% |
| trunk.4 (input) | +97% | -0% | +3% | -0% | -0% | -0% |
| trunk.5 (input) | +98% | +1% | +4% | -0% | -0% | +0% |
| trunk.6 (input) | +69% | +8% | +35% | +1% | +1% | +1% |
| trunk.7 (input) | +66% | +5% | +37% | +1% | +0% | +1% |
| trunk.8 (input) | +65% | +1% | +38% | +1% | +0% | +1% |
| trunk.9 (input) | -3% | +2% | +71% | +6% | +1% | +1% |
| trunk.10 (input) | -1% | +2% | +69% | +5% | +2% | +1% |
| trunk.11 (input) | -1% | -2% | +1% | +38% | +60% | +5% |
| trunk.12 (input) | -0% | -2% | +3% | +33% | +65% | +4% |
| trunk.13 (input) | -0% | -1% | -1% | +6% | +91% | +7% |
| trunk.14 (input) | -0% | -1% | -1% | +2% | +94% | +6% |
| trunk.15 (input) | -0% | -0% | -0% | +2% | +99% | +0% |
| trunk output | -0% | +0% | -0% | -0% | +100% | -0% |

### N, test set

| cut | modifiés | contexte | question | options | marqueurs | délimiteurs |
|---|---|---|---|---|---|---|
| trunk.0 (input) | +100% | +0% | +0% | +0% | +0% | +0% |
| trunk.1 (input) | +100% | +0% | +0% | +0% | +0% | +0% |
| trunk.2 (input) | +99% | +0% | +0% | +0% | +0% | -0% |
| trunk.3 (input) | +92% | +1% | +0% | +0% | +0% | -0% |
| trunk.4 (input) | +93% | +2% | +0% | -0% | +0% | -0% |
| trunk.5 (input) | +88% | +2% | +0% | -0% | +0% | -0% |
| trunk.6 (input) | +45% | +7% | +13% | +0% | +0% | -0% |
| trunk.7 (input) | +42% | +6% | +13% | +1% | +0% | -0% |
| trunk.8 (input) | +61% | +5% | +13% | +1% | +0% | -0% |
| trunk.9 (input) | +16% | +1% | +79% | +4% | -1% | +1% |
| trunk.10 (input) | +17% | +3% | +79% | +3% | -1% | +1% |
| trunk.11 (input) | +0% | +1% | +3% | +20% | +39% | +7% |
| trunk.12 (input) | +0% | +0% | +4% | +22% | +52% | +6% |
| trunk.13 (input) | -0% | -1% | +6% | +1% | +91% | +5% |
| trunk.14 (input) | -0% | -1% | +6% | -2% | +98% | +4% |
| trunk.15 (input) | +0% | +0% | -1% | +1% | +97% | -1% |
| trunk output | -0% | +0% | -1% | +1% | +101% | +0% |

## Counterfactual localization

"Leaves": first cut where restoring the modified tokens alone restores less than 50% of Δm (intervention) or where they carry less than 50% of the conductance (attribution). "Reaches": first cut where the markers alone restore (or carry) at least 50% of it. The divergence difference therefore leaves the modified tokens in the layer preceding "leaves", and reaches the markers in the layer preceding "reaches". Gap: rank of the intervention cut minus rank of the attribution cut.

| set | pair | leaves (interv.) | leaves (attrib.) | gap | reaches (interv.) | reaches (attrib.) | gap |
|---|---|---|---|---|---|---|---|
| selection | sky | trunk.11 (input) | trunk.6 (input) | 5 | trunk.11 (input) | trunk.11 (input) | 0 |
| selection | drink | trunk.9 (input) | trunk.8 (input) | 1 | trunk.11 (input) | trunk.11 (input) | 0 |
| selection | fever | trunk.9 (input) | trunk.9 (input) | 0 | trunk.11 (input) | trunk.11 (input) | 0 |
| selection | door | trunk.6 (input) | trunk.8 (input) | -2 | trunk.11 (input) | trunk.13 (input) | -2 |
| selection | light | trunk.9 (input) | trunk.9 (input) | 0 | trunk.11 (input) | trunk.13 (input) | -2 |
| selection | age | trunk.11 (input) | trunk.2 (input) | 9 | trunk.9 (input) | trunk.9 (input) | 0 |
| selection | order | trunk.9 (input) | trunk.9 (input) | 0 | trunk.11 (input) | trunk.12 (input) | -1 |
| selection | city | trunk.3 (input) | trunk.6 (input) | -3 | trunk.12 (input) | trunk.13 (input) | -1 |
| selection | basket | trunk.1 (input) | trunk.1 (input) | 0 | trunk.9 (input) | trunk.9 (input) | 0 |
| selection | ask_drink | trunk.11 (input) | trunk.11 (input) | 0 | trunk.11 (input) | trunk.13 (input) | -2 |
| selection | ask_day | trunk.10 (input) | trunk.8 (input) | 2 | trunk.13 (input) | trunk.13 (input) | 0 |
| selection | exam | trunk.9 (input) | trunk.9 (input) | 0 | trunk.11 (input) | trunk.12 (input) | -1 |
| selection | subscribed | trunk.9 (input) | trunk.6 (input) | 3 | trunk.15 (input) | trunk.11 (input) | 4 |
| selection | cancel | trunk.9 (input) | trunk.9 (input) | 0 | trunk.11 (input) | trunk.11 (input) | 0 |
| selection | payment | trunk.8 (input) | trunk.9 (input) | -1 | trunk.11 (input) | trunk.11 (input) | 0 |
| selection | weight | trunk.11 (input) | trunk.6 (input) | 5 | trunk.11 (input) | trunk.11 (input) | 0 |
| test | train | trunk.8 (input) | trunk.6 (input) | 2 | trunk.11 (input) | trunk.11 (input) | 0 |
| test | pet | trunk.6 (input) | trunk.9 (input) | -3 | trunk.11 (input) | trunk.13 (input) | -2 |
| test | rain | trunk.6 (input) | trunk.6 (input) | 0 | trunk.11 (input) | trunk.13 (input) | -2 |
| test | flight | trunk.9 (input) | trunk.9 (input) | 0 | trunk.13 (input) | trunk.13 (input) | 0 |
| test | allergy | trunk.9 (input) | trunk.6 (input) | 3 | trunk.11 (input) | trunk.13 (input) | -2 |
| test | charging | trunk.9 (input) | trunk.9 (input) | 0 | trunk.11 (input) | trunk.11 (input) | 0 |
| test | test_result | trunk.9 (input) | trunk.9 (input) | 0 | trunk.11 (input) | trunk.11 (input) | 0 |
| test | coin | trunk.9 (input) | trunk.9 (input) | 0 | trunk.13 (input) | trunk.13 (input) | 0 |
| test | login | trunk.11 (input) | trunk.11 (input) | 0 | trunk.11 (input) | trunk.11 (input) | 0 |
| test | refund | trunk.8 (input) | trunk.6 (input) | 2 | trunk.11 (input) | trunk.11 (input) | 0 |
| test | ask_color | trunk.11 (input) | trunk.11 (input) | 0 | trunk.11 (input) | trunk.12 (input) | -1 |
| test | ask_language | trunk.11 (input) | trunk.11 (input) | 0 | trunk.11 (input) | trunk.11 (input) | 0 |
| test | ask_office | trunk.10 (input) | trunk.11 (input) | -1 | trunk.14 (input) | trunk.15 (input) | -1 |
| test | locked | trunk.6 (input) | trunk.6 (input) | 0 | trunk.11 (input) | trunk.11 (input) | 0 |
| test | water | trunk.9 (input) | trunk.6 (input) | 3 | trunk.11 (input) | trunk.13 (input) | -2 |
| test | baby | trunk.9 (input) | trunk.6 (input) | 3 | trunk.11 (input) | trunk.11 (input) | 0 |
| test | milk | trunk.6 (input) | trunk.3 (input) | 3 | trunk.11 (input) | trunk.12 (input) | -1 |
| test | price | trunk.9 (input) | trunk.11 (input) | -2 | trunk.12 (input) | trunk.11 (input) | 1 |
| test | fridge | trunk.11 (input) | trunk.11 (input) | 0 | trunk.12 (input) | trunk.13 (input) | -1 |

- Selection set: "leaves" at the same cut in 7 pairs out of 16 (median gap 0.0); "reaches" at the same cut in 9 out of 16 (median gap 0.0).
- Test set: "leaves" at the same cut in 10 pairs out of 19 (median gap 0); "reaches" at the same cut in 10 out of 19 (median gap 0).

## Rankings

### Whole components

Effects of the component replaced at all its positions, and its conductance (C). Medians.

| component | N sel. | D sel. | C sel. | N test | D test | C test |
|---|---|---|---|---|---|---|
| trunk.0.conv | +1% | +0% | +3% | +0% | +2% | -1% |
| trunk.0.mlp | +27% | +53% | +54% | +23% | +66% | +46% |
| trunk.1.conv | +1% | +0% | +1% | +0% | +1% | +2% |
| trunk.1.mlp | -1% | +2% | +24% | +1% | +3% | +14% |
| trunk.2.attn | +1% | -1% | -2% | +3% | +11% | +14% |
| trunk.2.mlp | +0% | +9% | +26% | +3% | +14% | +31% |
| trunk.3.conv | -1% | +1% | +2% | +2% | +1% | +1% |
| trunk.3.mlp | -2% | +5% | +14% | +1% | +6% | +24% |
| trunk.4.conv | +2% | +7% | +8% | -0% | +2% | +10% |
| trunk.4.mlp | +40% | +58% | +62% | +58% | +69% | +52% |
| trunk.5.attn | +13% | +27% | +23% | +27% | +40% | +49% |
| trunk.5.mlp | +8% | +22% | +13% | +6% | +15% | +9% |
| trunk.6.conv | -2% | +10% | +18% | +0% | -4% | +7% |
| trunk.6.mlp | +8% | +13% | +12% | +7% | +17% | +17% |
| trunk.7.conv | +4% | +12% | +19% | +4% | +10% | +6% |
| trunk.7.mlp | +17% | +42% | +38% | +13% | +26% | +21% |
| trunk.8.attn | +71% | +79% | +66% | +51% | +60% | +44% |
| trunk.8.mlp | +20% | +39% | +13% | +6% | +21% | +18% |
| trunk.9.conv | +18% | +29% | +24% | +14% | +10% | +11% |
| trunk.9.mlp | +25% | +50% | +51% | +34% | +44% | +42% |
| trunk.10.attn | +100% | +96% | +96% | +95% | +93% | +93% |
| trunk.10.mlp | +40% | +63% | +53% | +35% | +58% | +47% |
| trunk.11.conv | +7% | +18% | +9% | +6% | +10% | +9% |
| trunk.11.mlp | +20% | +34% | +24% | +23% | +41% | +29% |
| trunk.12.attn | +18% | +38% | +34% | +25% | +42% | +32% |
| trunk.12.mlp | +13% | +42% | +23% | +15% | +32% | +24% |
| trunk.13.conv | +6% | +13% | +6% | +6% | +12% | +7% |
| trunk.13.mlp | +19% | +30% | +26% | +19% | +36% | +26% |
| trunk.14.attn | +29% | +48% | +36% | +27% | +57% | +43% |
| trunk.14.mlp | +39% | +56% | +49% | +41% | +60% | +47% |
| trunk.15.conv | +2% | +7% | +4% | +4% | +8% | +8% |
| trunk.15.mlp | +51% | +80% | +62% | +48% | +83% | +64% |
| head.0.attn | +5% | +6% | +5% | +5% | +6% | +5% |
| head.0.mlp | +89% | +88% | +88% | +89% | +91% | +88% |
| head.1.attn | +1% | +0% | +0% | +1% | +0% | +1% |
| head.1.mlp | +26% | +19% | +27% | +20% | +18% | +26% |

### Component × role units: the top 20 of the H3 ranking

Ranking done on the selection set (descending median N, then median D).

| rank | unit | N sel. | D sel. | N test | D test | C sel. |
|---|---|---|---|---|---|---|
| 1 | head.0.mlp@marqueurs | +89% | +89% | +89% | +91% | +88% |
| 2 | trunk.4.mlp@modifiés | +57% | +55% | +44% | +70% | +57% |
| 3 | trunk.10.attn@marqueurs | +50% | +63% | +37% | +60% | +52% |
| 4 | trunk.15.mlp@marqueurs | +49% | +80% | +47% | +80% | +61% |
| 5 | trunk.14.mlp@marqueurs | +39% | +55% | +39% | +61% | +49% |
| 6 | trunk.8.attn@question | +38% | +75% | +31% | +61% | +49% |
| 7 | trunk.14.attn@marqueurs | +30% | +47% | +26% | +54% | +36% |
| 8 | head.1.mlp@marqueurs | +26% | +19% | +20% | +18% | +27% |
| 9 | trunk.0.mlp@modifiés | +25% | +39% | +23% | +65% | +50% |
| 10 | trunk.9.conv@question | +17% | +17% | +8% | +18% | +20% |
| 11 | trunk.10.mlp@marqueurs | +17% | +39% | +11% | +32% | +24% |
| 12 | trunk.9.mlp@question | +17% | +37% | +15% | +32% | +30% |
| 13 | trunk.13.mlp@marqueurs | +16% | +24% | +15% | +34% | +16% |
| 14 | trunk.12.attn@marqueurs | +15% | +32% | +24% | +39% | +25% |
| 15 | trunk.8.mlp@question | +14% | +20% | +5% | +26% | +16% |
| 16 | trunk.10.attn@options | +13% | +32% | +18% | +38% | +21% |
| 17 | trunk.11.mlp@marqueurs | +12% | +22% | +9% | +19% | +14% |
| 18 | trunk.10.mlp@question | +10% | +8% | +10% | +0% | +5% |
| 19 | trunk.10.mlp@options | +9% | +20% | +7% | +20% | +18% |
| 20 | trunk.12.mlp@marqueurs | +8% | +36% | +13% | +33% | +17% |

### Whole heads: the top 20 by median N on the selection

| head | N sel. | D sel. | N test | D test | D at markers sel. |
|---|---|---|---|---|---|
| trunk.10.attn.h6 | +58% | +54% | +70% | +74% | +38% |
| trunk.10.attn.h11 | +22% | +15% | +15% | +14% | +4% |
| trunk.8.attn.h13 | +17% | +12% | +10% | +9% | -0% |
| trunk.10.attn.h3 | +9% | +12% | +4% | +17% | +7% |
| trunk.12.attn.h12 | +9% | +21% | +10% | +23% | +21% |
| trunk.12.attn.h13 | +9% | +19% | +14% | +22% | +16% |
| trunk.8.attn.h7 | +8% | +2% | +7% | +0% | -0% |
| trunk.8.attn.h12 | +8% | +19% | +7% | +11% | -0% |
| trunk.8.attn.h6 | +7% | +9% | +3% | -0% | -0% |
| trunk.10.attn.h1 | +4% | -1% | +1% | -5% | +1% |
| trunk.14.attn.h9 | +4% | +7% | +3% | +7% | +8% |
| trunk.8.attn.h5 | +3% | +3% | +3% | +0% | -0% |
| trunk.14.attn.h5 | +3% | +4% | +4% | +7% | +4% |
| trunk.10.attn.h8 | +3% | +5% | +1% | +5% | +4% |
| trunk.10.attn.h10 | +3% | +3% | +3% | +3% | +1% |
| trunk.10.attn.h0 | +3% | -10% | +6% | -6% | -7% |
| trunk.10.attn.h2 | +3% | +8% | +3% | +11% | +4% |
| trunk.14.attn.h12 | +2% | +2% | +3% | +1% | +2% |
| trunk.5.attn.h2 | +2% | +10% | +3% | +3% | +0% |
| trunk.14.attn.h3 | +2% | +2% | +2% | +2% | +2% |

## Attribution versus intervention

For each pair, the conductance (share of Δm) is compared with the N or D effect of the same objects: sign agreement (on the elements whose two values both exceed 1e-4 in metric units), Spearman rank correlation, and top-10 recall (share of the 10 largest |effects| that are also among the 10 largest |conductances|). Medians over the pairs.

| objects | effect | set | sign agreement | Spearman | top-10 recall |
|---|---|---|---|---|---|
| component × role units (216) | N | selection | 70% | +0.54 | 60% |
| component × role units (216) | N | test | 68% | +0.50 | 70% |
| component × role units (216) | D | selection | 70% | +0.55 | 70% |
| component × role units (216) | D | test | 70% | +0.58 | 70% |
| whole components (36) | N | selection | 82% | +0.68 | 70% |
| whole components (36) | N | test | 83% | +0.70 | 70% |
| whole components (36) | D | selection | 82% | +0.74 | 80% |
| whole components (36) | D | test | 83% | +0.77 | 70% |
| heads × role (576) | N | selection | 67% | +0.44 | 50% |
| heads × role (576) | N | test | 65% | +0.40 | 50% |
| heads × role (576) | D | selection | 69% | +0.48 | 60% |
| heads × role (576) | D | test | 67% | +0.46 | 60% |
| whole heads (96) | N | selection | 67% | +0.58 | 60% |
| whole heads (96) | N | test | 68% | +0.56 | 60% |
| whole heads (96) | D | selection | 73% | +0.64 | 60% |
| whole heads (96) | D | test | 71% | +0.55 | 60% |
| residual stream cells | N | selection | 71% | +0.54 | 80% |
| residual stream cells | N | test | 70% | +0.51 | 90% |
| residual stream cells | D | selection | 69% | +0.51 | 80% |
| residual stream cells | D | test | 70% | +0.49 | 80% |

## H2 and H3 unit sets

H3 contains 77 units: the shortest prefix of the ranking whose median sufficiency on the selection reaches 80%.

| unit set | units | set | N | S | reproduction | inversion | median p | p ≤ 0.05 | random N | share of model |
|---|---|---|---|---|---|---|---|---|---|---|
| H2 | 8 | selection | +100% | +0% | 0% | 100% | 0.020 | 14/16 | +7% | 2.5% |
| H2 | 8 | test | +100% | +0% | 0% | 100% | 0.010 | 18/19 | +10% | 2.5% |
| H3 | 77 | selection | +100% | +80% | 90% | 100% | 0.010 | 15/16 | +5% | 31.4% |
| H3 | 77 | test | +100% | +72% | 83% | 100% | 0.010 | 18/19 | +12% | 31.4% |

Reproduction and inversion: on the pairs with an inversion. "Random N": median, over the pairs, of the median necessity of the 100 random unit sets of the same size.

### H2, pair by pair

| set | pair | inversion | N | S | reproduces | inverts | p | share |
|---|---|---|---|---|---|---|---|---|
| selection | sky | no | +100% | -0% | yes | yes | 0.010 | 2.5% |
| selection | drink | yes | +100% | +0% | no | yes | 0.020 | 2.4% |
| selection | fever | no | +95% | -0% | yes | yes | 0.020 | 1.9% |
| selection | door | no | +100% | +1% | yes | yes | 0.010 | 2.5% |
| selection | light | yes | +100% | +0% | no | yes | 0.010 | 2.5% |
| selection | age | no | +101% | +17% | yes | yes | 0.366 | 2.5% |
| selection | order | yes | +100% | -0% | no | yes | 0.010 | 2.0% |
| selection | city | no | +100% | +0% | yes | yes | 0.020 | 2.5% |
| selection | basket | yes | +97% | +1% | no | yes | 0.327 | 2.4% |
| selection | ask_drink | yes | +100% | +0% | no | yes | 0.020 | 2.5% |
| selection | ask_day | yes | +101% | -0% | no | yes | 0.010 | 2.4% |
| selection | exam | yes | +100% | +0% | no | yes | 0.010 | 2.5% |
| selection | subscribed | yes | +97% | +1% | no | yes | 0.050 | 2.0% |
| selection | cancel | no | +100% | +1% | yes | yes | 0.030 | 2.6% |
| selection | payment | yes | +101% | +0% | no | yes | 0.010 | 2.5% |
| selection | weight | yes | +101% | +0% | no | yes | 0.030 | 2.5% |
| test | train | no | +100% | +0% | yes | yes | 0.010 | 2.5% |
| test | pet | no | +100% | +0% | yes | yes | 0.010 | 2.6% |
| test | rain | no | +98% | +2% | yes | yes | 0.020 | 2.4% |
| test | flight | yes | +100% | -0% | no | yes | 0.020 | 1.9% |
| test | allergy | yes | +100% | -0% | no | yes | 0.010 | 2.4% |
| test | charging | yes | +99% | +0% | no | yes | 0.020 | 2.1% |
| test | test_result | yes | +102% | +0% | no | yes | 0.010 | 2.5% |
| test | coin | no | +100% | +0% | yes | yes | 0.010 | 2.5% |
| test | login | yes | +101% | +0% | no | yes | 0.010 | 2.0% |
| test | refund | yes | +101% | +0% | no | yes | 0.010 | 2.4% |
| test | ask_color | no | +100% | +0% | yes | yes | 0.010 | 2.5% |
| test | ask_language | yes | +100% | +0% | no | yes | 0.010 | 2.5% |
| test | ask_office | yes | +100% | -0% | no | yes | 0.050 | 1.8% |
| test | locked | yes | +99% | +0% | no | yes | 0.040 | 2.0% |
| test | water | yes | +101% | +0% | no | yes | 0.010 | 2.5% |
| test | baby | yes | +100% | -3% | no | yes | 0.010 | 2.5% |
| test | milk | no | +99% | +1% | yes | yes | 0.030 | 2.5% |
| test | price | yes | +101% | +0% | no | yes | 0.030 | 2.5% |
| test | fridge | no | +100% | -0% | yes | yes | 0.089 | 2.6% |

### H3, pair by pair

| set | pair | inversion | N | S | reproduces | inverts | p | share |
|---|---|---|---|---|---|---|---|---|
| selection | sky | no | +100% | +88% | yes | yes | 0.010 | 31.4% |
| selection | drink | yes | +100% | +80% | yes | yes | 0.010 | 31.4% |
| selection | fever | no | +100% | +81% | yes | yes | 0.010 | 29.7% |
| selection | door | no | +100% | +37% | yes | yes | 0.010 | 31.4% |
| selection | light | yes | +100% | +46% | yes | yes | 0.010 | 31.7% |
| selection | age | no | +100% | +816% | yes | yes | 0.178 | 31.7% |
| selection | order | yes | +100% | +34% | yes | yes | 0.010 | 29.6% |
| selection | city | no | +100% | +30% | yes | yes | 0.010 | 32.3% |
| selection | basket | yes | +100% | +319% | yes | yes | 0.040 | 30.5% |
| selection | ask_drink | yes | +100% | +65% | yes | yes | 0.010 | 30.7% |
| selection | ask_day | yes | +100% | +82% | yes | yes | 0.010 | 30.5% |
| selection | exam | yes | +100% | +50% | yes | yes | 0.010 | 32.3% |
| selection | subscribed | yes | +100% | +132% | yes | yes | 0.010 | 29.4% |
| selection | cancel | no | +100% | +134% | yes | yes | 0.010 | 32.7% |
| selection | payment | yes | +100% | +59% | yes | yes | 0.010 | 31.4% |
| selection | weight | yes | +100% | +91% | no | yes | 0.010 | 33.7% |
| test | train | no | +100% | +84% | yes | yes | 0.010 | 31.4% |
| test | pet | no | +100% | +66% | yes | yes | 0.010 | 32.1% |
| test | rain | no | +100% | +146% | yes | yes | 0.010 | 32.6% |
| test | flight | yes | +100% | +4% | no | yes | 0.040 | 28.9% |
| test | allergy | yes | +100% | +88% | yes | yes | 0.010 | 32.0% |
| test | charging | yes | +100% | +93% | yes | yes | 0.010 | 29.5% |
| test | test_result | yes | +100% | +113% | yes | yes | 0.010 | 31.7% |
| test | coin | no | +100% | +76% | yes | yes | 0.010 | 32.3% |
| test | login | yes | +100% | +74% | yes | yes | 0.010 | 28.8% |
| test | refund | yes | +100% | +53% | yes | yes | 0.010 | 32.0% |
| test | ask_color | no | +100% | +72% | yes | yes | 0.010 | 30.4% |
| test | ask_language | yes | +100% | +78% | yes | yes | 0.010 | 30.4% |
| test | ask_office | yes | +100% | +40% | yes | yes | 0.010 | 28.1% |
| test | locked | yes | +100% | +25% | no | yes | 0.040 | 29.0% |
| test | water | yes | +100% | +71% | yes | yes | 0.010 | 31.4% |
| test | baby | yes | +100% | +101% | yes | yes | 0.010 | 31.4% |
| test | milk | no | +100% | +70% | yes | yes | 0.010 | 31.4% |
| test | price | yes | +100% | +66% | yes | yes | 0.010 | 33.7% |
| test | fridge | no | +100% | +9% | yes | yes | 0.356 | 32.7% |

### Units of H3

`head.0.mlp@marqueurs`, `trunk.4.mlp@modifiés`, `trunk.10.attn@marqueurs`, `trunk.15.mlp@marqueurs`, `trunk.14.mlp@marqueurs`, `trunk.8.attn@question`, `trunk.14.attn@marqueurs`, `head.1.mlp@marqueurs`, `trunk.0.mlp@modifiés`, `trunk.9.conv@question`, `trunk.10.mlp@marqueurs`, `trunk.9.mlp@question`, `trunk.13.mlp@marqueurs`, `trunk.12.attn@marqueurs`, `trunk.8.mlp@question`, `trunk.10.attn@options`, `trunk.11.mlp@marqueurs`, `trunk.10.mlp@question`, `trunk.10.mlp@options`, `trunk.12.mlp@marqueurs`, `trunk.8.attn@modifiés`, `trunk.10.attn@question`, `trunk.7.mlp@modifiés`, `trunk.8.attn@options`, `trunk.11.conv@marqueurs`, `trunk.11.mlp@question`, `trunk.6.mlp@modifiés`, `trunk.10.attn@délimiteurs`, `head.0.attn@marqueurs`, `trunk.12.attn@question`, `trunk.5.attn@question`, `trunk.13.mlp@question`, `trunk.8.mlp@options`, `trunk.11.conv@question`, `trunk.5.attn@contexte`, `trunk.13.conv@marqueurs`, `trunk.7.conv@modifiés`, `trunk.6.mlp@question`, `trunk.7.mlp@question`, `trunk.9.mlp@options`, `trunk.7.mlp@contexte`, `trunk.5.mlp@question`, `trunk.10.mlp@délimiteurs`, `trunk.12.mlp@question`, `trunk.11.mlp@options`, `trunk.12.mlp@délimiteurs`, `trunk.9.mlp@contexte`, `trunk.9.mlp@modifiés`, `trunk.5.mlp@modifiés`, `trunk.13.mlp@délimiteurs`, `trunk.1.mlp@modifiés`, `trunk.15.conv@marqueurs`, `trunk.5.attn@modifiés`, `trunk.2.mlp@modifiés`, `trunk.9.conv@modifiés`, `trunk.4.mlp@question`, `trunk.8.mlp@contexte`, `trunk.8.attn@contexte`, `trunk.13.mlp@options`, `trunk.13.conv@question`, `trunk.7.conv@question`, `head.1.attn@marqueurs`, `trunk.11.conv@options`, `trunk.8.mlp@modifiés`, `trunk.2.attn@modifiés`, `trunk.11.mlp@délimiteurs`, `trunk.2.mlp@question`, `trunk.4.conv@question`, `trunk.14.attn@options`, `trunk.13.conv@délimiteurs`, `trunk.9.conv@délimiteurs`, `trunk.0.conv@contexte`, `trunk.3.conv@modifiés`, `trunk.5.mlp@délimiteurs`, `trunk.15.mlp@options`, `trunk.15.mlp@délimiteurs`, `trunk.1.mlp@contexte`

### N(k) and S(k) curves

Medians over the pairs, for the first k units of the ranking.

| k | N sel. | S sel. | N test | S test |
|---|---|---|---|---|
| 1 | +89% | +0% | +89% | +0% |
| 2 | +94% | +0% | +96% | +0% |
| 4 | +99% | -0% | +99% | -0% |
| 8 | +100% | -0% | +100% | +0% |
| 16 | +100% | +1% | +100% | +1% |
| 32 | +100% | +4% | +100% | +6% |
| 64 | +100% | +51% | +100% | +65% |
| 77 | +100% | +80% | +100% | +72% |
| 128 | +100% | +90% | +100% | +84% |
| 216 | +100% | +100% | +100% | +100% |

## Exit criteria

- [x] 1. test set (size, inversions, JSON, question only)
- [x] 2. copied loop = API bit for bit
- [x] 3. exact interventions (identity, complete cuts, universe)
- [x] 4. D and N measured everywhere
- [x] 5. conductance complete to within 1% and compared
- [x] 6. H2 and H3 measured on both sets
- [x] 7. predictions and localization evaluated
- Criterion 8 (each script runs end to end): this report is only written if all results exist; see `step_3/README.md` for the runs.
