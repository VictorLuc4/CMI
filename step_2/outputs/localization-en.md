# Step 2 — localization

Produced by `uv run step_2/localize.py` from `outputs/attributions/`. All shares are expressed as a percentage of Δm = m(a) - m(b); a negative share opposes the difference.

Pairs that could not be analyzed: none.

## Cross-pair summary

16 pairs analyzed, 10 of which flip the decision (in the table below, modifiés = modified tokens, marqueurs = markers).

### Where the difference reaches the markers

| Pair | Δm | flip | modifiés < 50% from | marqueurs ≥ 50% from | readout ≥ 50% from | candidates (layers / heads) |
|---|---|---|---|---|---|---|
| sky | +8.883 | no | trunk.6 (input) | trunk.11 (input) | trunk.15 (input) | 28 / 12 (out of 36 / 128) |
| drink | +5.883 | yes | trunk.8 (input) | trunk.11 (input) | trunk.15 (input) | 25 / 12 (out of 36 / 128) |
| fever | +1.145 | no | trunk.9 (input) | trunk.11 (input) | trunk.15 (input) | 27 / 21 (out of 36 / 128) |
| door | +6.960 | no | trunk.8 (input) | trunk.13 (input) | trunk.15 (input) | 26 / 10 (out of 36 / 128) |
| light | +13.114 | yes | trunk.9 (input) | trunk.13 (input) | trunk.15 (input) | 26 / 8 (out of 36 / 128) |
| age | -0.069 | no | trunk.2 (input) | trunk.9 (input) | trunk.12 (input) | 36 / 95 (out of 36 / 128) |
| order | +13.947 | yes | trunk.9 (input) | trunk.12 (input) | trunk output | 28 / 18 (out of 36 / 128) |
| city | +10.523 | no | trunk.6 (input) | trunk.13 (input) | trunk.15 (input) | 25 / 8 (out of 36 / 128) |
| basket | -0.452 | yes | trunk.1 (input) | trunk.9 (input) | trunk.11 (input) | 32 / 82 (out of 36 / 128) |
| ask_drink | +8.455 | yes | trunk.11 (input) | trunk.13 (input) | trunk.15 (input) | 28 / 8 (out of 36 / 128) |
| ask_day | +4.456 | yes | trunk.8 (input) | trunk.13 (input) | trunk.15 (input) | 24 / 17 (out of 36 / 128) |
| exam | +15.677 | yes | trunk.9 (input) | trunk.12 (input) | trunk.15 (input) | 24 / 13 (out of 36 / 128) |
| subscribed | +4.541 | yes | trunk.6 (input) | trunk.11 (input) | trunk output | 25 / 28 (out of 36 / 128) |
| cancel | +7.916 | no | trunk.9 (input) | trunk.11 (input) | trunk.15 (input) | 31 / 10 (out of 36 / 128) |
| payment | +15.534 | yes | trunk.9 (input) | trunk.11 (input) | trunk output | 26 / 11 (out of 36 / 128) |
| weight | -1.711 | yes | trunk.6 (input) | trunk.11 (input) | trunk.15 (input) | 29 / 17 (out of 36 / 128) |

### Median flow map across pairs

Median, over all analyzed pairs, of the share of Δm carried by each role (contexte = context, délimiteurs = delimiters).

| Cut | modifiés | contexte | question | options | marqueurs | délimiteurs |
|---|---|---|---|---|---|---|
| trunk.0.resid_pre | +100% | +0% | -0% | -0% | -0% | +0% |
| trunk.1.resid_pre | +101% | -1% | +0% | -0% | +0% | -0% |
| trunk.2.resid_pre | +99% | -0% | +0% | -0% | +0% | -0% |
| trunk.3.resid_pre | +96% | +1% | +2% | -0% | -0% | -0% |
| trunk.4.resid_pre | +96% | -0% | +2% | -0% | +0% | -0% |
| trunk.5.resid_pre | +94% | +3% | +2% | -0% | +0% | -0% |
| trunk.6.resid_pre | +81% | +3% | +14% | +1% | +0% | -0% |
| trunk.7.resid_pre | +83% | +5% | +13% | +1% | +0% | +0% |
| trunk.8.resid_pre | +74% | +15% | +12% | +1% | -0% | -0% |
| trunk.9.resid_pre | +13% | +1% | +63% | +8% | +1% | -0% |
| trunk.10.resid_pre | +16% | +2% | +62% | +8% | +1% | +0% |
| trunk.11.resid_pre | -1% | +1% | +11% | +22% | +52% | +7% |
| trunk.12.resid_pre | -1% | +1% | +10% | +21% | +57% | +3% |
| trunk.13.resid_pre | +0% | +1% | +11% | +3% | +83% | +2% |
| trunk.14.resid_pre | +1% | +0% | +10% | +3% | +83% | +0% |
| trunk.15.resid_pre | -0% | -0% | -1% | +2% | +99% | +0% |
| trunk.final_pre | -0% | -0% | -0% | +1% | +101% | +0% |
| head.0.resid_pre | -0% | -0% | -0% | +1% | +101% | +0% |
| head.0.resid_mid | +0% | -0% | -0% | +1% | +100% | -0% |
| head.1.resid_pre | +0% | -0% | -0% | +1% | +100% | -0% |
| head.1.resid_mid | +0% | +0% | +0% | +0% | +100% | +0% |
| head.1.resid_post | +0% | +0% | +0% | +0% | +100% | +0% |
| head.markers | +0% | +0% | +0% | +0% | +100% | +0% |

### Dominant position after each trunk attention

Position with the largest |conductance| just after each attention layer: role (and option, for a marker), token of a, share of Δm.

| Pair | after attn 2 | after attn 5 | after attn 8 | after attn 10 | after attn 12 | after attn 14 |
|---|---|---|---|---|---|---|
| sky | modifiés `Ġblue` +69% | question `Ġblue` +62% | modifiés `Ġblue` +48% | marqueurs true `<|mask|>` +53% | marqueurs true `<|mask|>` +70% | marqueurs true `<|mask|>` +86% |
| drink | modifiés `Ġcoffee` +102% | modifiés `Ġcoffee` +79% | question `Ġcoffee` +92% | marqueurs true `<|mask|>` +44% | marqueurs true `<|mask|>` +52% | marqueurs true `<|mask|>` +82% |
| fever | modifiés `39` +93% | modifiés `39` +109% | question `Ġfever` +119% | marqueurs true `<|mask|>` +63% | marqueurs true `<|mask|>` +55% | marqueurs true `<|mask|>` +95% |
| door | modifiés `Ġopen` +102% | modifiés `Ġopen` +53% | question `Ġopen` +56% | marqueurs true `<|mask|>` +29% | marqueurs true `<|mask|>` +46% | marqueurs true `<|mask|>` +71% |
| light | modifiés `Ġon` +103% | modifiés `Ġon` +82% | question `Ġon` +59% | marqueurs true `<|mask|>` +28% | marqueurs true `<|mask|>` +32% | marqueurs true `<|mask|>` +69% |
| age | question `Ġolder` -442% | modifiés `Ġolder` +1132% | modifiés `Ġolder` +1964% | marqueurs true `<|mask|>` +1372% | marqueurs true `<|mask|>` +1059% | marqueurs true `<|mask|>` +413% |
| order | modifiés `ipped` +90% | modifiés `ipped` +47% | question `Ġshipped` +59% | marqueurs true `<|mask|>` +35% | marqueurs true `<|mask|>` +45% | marqueurs true `<|mask|>` +75% |
| city | modifiés `ĠParis` +61% | question `ĠParis` +74% | question `ĠParis` +66% | marqueurs true `<|mask|>` +39% | marqueurs true `<|mask|>` +54% | marqueurs true `<|mask|>` +87% |
| basket | contexte `Ġapples` +134% | modifiés `Ġno` +223% | question `Ġempty` -801% | options `Ġtrue` -494% | marqueurs false `<|mask|>` +541% | marqueurs false `<|mask|>` +742% |
| ask_drink | modifiés `Ġtea` +96% | modifiés `Ġtea` +80% | modifiés `Ġtea` +88% | options `Ġtrue` +27% | marqueurs true `<|mask|>` +53% | marqueurs true `<|mask|>` +95% |
| ask_day | modifiés `ĠFriday` +93% | modifiés `ĠFriday` +58% | modifiés `ĠFriday` +71% | options `Ġtrue` +27% | marqueurs true `<|mask|>` +61% | marqueurs true `<|mask|>` +75% |
| exam | modifiés `Ġpassed` +101% | modifiés `Ġpassed` +87% | question `Ġpass` +95% | marqueurs true `<|mask|>` +42% | marqueurs true `<|mask|>` +74% | marqueurs true `<|mask|>` +84% |
| subscribed | modifiés `Ġtrue` +96% | modifiés `Ġtrue` +46% | options `Ġfalse` +54% | marqueurs false `<|mask|>` +45% | marqueurs true `<|mask|>` +41% | marqueurs false `<|mask|>` +37% |
| cancel | modifiés `Ġcancel` +112% | modifiés `Ġcancel` +105% | question `Ġcancel` +148% | marqueurs true `<|mask|>` +51% | marqueurs true `<|mask|>` +79% | marqueurs true `<|mask|>` +83% |
| payment | modifiés `Ġapproved` +103% | modifiés `Ġapproved` +83% | question `Ġapproved` +96% | marqueurs true `<|mask|>` +53% | marqueurs true `<|mask|>` +59% | marqueurs true `<|mask|>` +82% |
| weight | modifiés `30` +96% | question `10` +46% | question `Ġ` +54% | marqueurs true `<|mask|>` +48% | marqueurs false `<|mask|>` +75% | marqueurs false `<|mask|>` +91% |

### Share of Δm carried by the markers, at the input of each trunk layer

| Pair | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | end |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sky | -0 | 0 | 0 | 0 | 0 | -0 | 0 | 0 | 0 | -1 | -2 | 53 | 58 | 73 | 79 | 98 | 98 |
| drink | -0 | 0 | 0 | -0 | -0 | -0 | -1 | -1 | -1 | 1 | 1 | 63 | 66 | 85 | 90 | 100 | 101 |
| fever | -0 | 0 | 0 | -0 | -0 | -0 | -0 | -0 | -0 | -1 | -3 | 51 | 56 | 62 | 58 | 91 | 92 |
| door | -0 | -0 | -0 | -0 | -0 | 0 | -0 | -0 | -0 | 2 | 2 | 46 | 49 | 66 | 69 | 96 | 97 |
| light | -0 | 0 | 0 | 0 | 0 | -0 | 0 | -0 | -0 | -1 | -0 | 38 | 40 | 56 | 62 | 96 | 97 |
| age | 0 | 0 | 0 | 6 | 6 | 5 | 7 | 11 | 17 | 74 | 55 | 713 | 695 | 670 | 529 | 113 | 189 |
| order | 0 | 0 | -0 | 0 | 0 | -0 | -1 | -1 | -2 | -7 | -5 | 48 | 52 | 72 | 77 | 95 | 102 |
| city | -0 | 0 | 0 | -0 | -0 | -0 | 0 | -0 | -0 | 1 | 2 | 41 | 44 | 65 | 69 | 99 | 101 |
| basket | 0 | 0 | 0 | 2 | 2 | 0 | 3 | 7 | 15 | 53 | 60 | 459 | 215 | 228 | 134 | 142 | 78 |
| ask_drink | -0 | -0 | -0 | 0 | 0 | 0 | 0 | 0 | -0 | 1 | 0 | 28 | 42 | 70 | 72 | 100 | 102 |
| ask_day | 0 | 0 | 0 | -0 | -0 | 0 | 1 | 1 | 1 | 5 | 8 | 35 | 45 | 84 | 81 | 106 | 100 |
| exam | -0 | 0 | 0 | -0 | -0 | 0 | 0 | 0 | -0 | 3 | 6 | 49 | 55 | 91 | 98 | 103 | 102 |
| subscribed | -0 | 0 | -0 | -0 | -0 | 2 | 2 | -1 | -3 | -14 | -10 | 70 | 90 | 82 | 86 | 64 | 85 |
| cancel | -0 | 0 | 0 | -0 | 0 | 0 | 0 | 0 | 0 | -2 | -5 | 54 | 60 | 100 | 104 | 103 | 103 |
| payment | -0 | 0 | -0 | -0 | 0 | 0 | 0 | 0 | 0 | 1 | 2 | 72 | 68 | 87 | 85 | 98 | 102 |
| weight | 0 | 0 | 0 | 0 | 0 | 0 | -0 | 0 | 0 | 7 | 9 | 77 | 77 | 98 | 92 | 111 | 101 |

### Share of Δm carried by the modified tokens, at the input of each trunk layer

| Pair | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | end |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sky | 100 | 98 | 100 | 69 | 67 | 70 | 42 | 45 | 43 | 48 | 45 | -2 | -2 | 0 | 0 | -0 | -0 |
| drink | 100 | 102 | 102 | 93 | 95 | 93 | 75 | 60 | 49 | -7 | -8 | 3 | 3 | 3 | 3 | -0 | -0 |
| fever | 100 | 104 | 76 | 76 | 93 | 99 | 112 | 109 | 130 | -1 | 5 | 13 | 14 | 11 | 10 | 6 | 7 |
| door | 100 | 98 | 100 | 102 | 99 | 91 | 53 | 51 | 43 | 22 | 20 | -1 | -1 | 1 | 1 | 0 | 0 |
| light | 100 | 101 | 104 | 103 | 103 | 102 | 82 | 83 | 68 | 21 | 23 | 7 | 7 | 2 | 2 | 0 | 0 |
| age | 100 | 129 | -25 | 423 | 415 | 456 | 1132 | 1065 | 731 | 1964 | 1904 | -127 | -97 | -29 | -56 | -23 | -22 |
| order | 100 | 104 | 103 | 102 | 97 | 95 | 87 | 90 | 81 | 15 | 20 | -1 | -1 | 1 | 1 | 0 | 0 |
| city | 100 | 101 | 101 | 61 | 62 | 60 | 23 | 30 | 22 | 12 | 12 | -1 | -1 | -3 | -3 | -0 | -0 |
| basket | 100 | -92 | -82 | 27 | 77 | 56 | 223 | 235 | 351 | 579 | 582 | 179 | 174 | 22 | 11 | -0 | 0 |
| ask_drink | 100 | 101 | 99 | 96 | 94 | 94 | 80 | 83 | 87 | 88 | 70 | 1 | 2 | -1 | -1 | -0 | -0 |
| ask_day | 100 | 99 | 97 | 93 | 93 | 86 | 58 | 55 | 44 | 71 | 55 | -5 | -7 | -5 | -5 | -2 | -2 |
| exam | 100 | 102 | 104 | 101 | 102 | 101 | 87 | 89 | 93 | 1 | -0 | -0 | -0 | -3 | -3 | -0 | -0 |
| subscribed | 100 | 102 | 91 | 96 | 102 | 95 | 46 | 63 | 75 | 1 | 5 | -28 | -25 | -23 | -22 | -1 | -1 |
| cancel | 100 | 100 | 108 | 112 | 109 | 106 | 105 | 102 | 100 | -22 | -22 | -2 | -2 | 1 | 1 | 0 | 0 |
| payment | 100 | 98 | 99 | 103 | 104 | 98 | 83 | 86 | 72 | 3 | 3 | 0 | 0 | 1 | 1 | -1 | -1 |
| weight | 100 | 90 | 92 | 96 | 83 | 72 | 23 | 23 | -21 | -12 | -6 | -6 | -9 | -4 | -3 | 0 | 0 |

### Metric readout (gap as a share of Δm), at the input of each trunk layer

| Pair | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | end |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sky | 0 | -0 | -0 | 0 | 0 | -0 | -0 | 0 | -0 | 1 | 1 | 13 | 28 | 41 | 47 | 77 | 100 |
| drink | 0 | 0 | -0 | -0 | 0 | 0 | -0 | -0 | -0 | 1 | -0 | 10 | 12 | 30 | 48 | 58 | 100 |
| fever | 0 | 0 | -0 | -0 | -0 | -0 | -0 | -0 | -0 | 1 | 0 | 9 | 10 | 26 | 34 | 63 | 100 |
| door | 0 | 0 | 0 | -0 | -0 | -0 | 0 | 0 | 0 | 0 | 0 | 5 | 16 | 31 | 37 | 66 | 100 |
| light | 0 | 0 | 0 | -0 | -0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 15 | 29 | 38 | 61 | 100 |
| age | -0 | -2 | -1 | 6 | 1 | -4 | 10 | 8 | -9 | -49 | -115 | -310 | 341 | 301 | -21 | 512 | 100 |
| order | 0 | -0 | 0 | 0 | -0 | -0 | 0 | 0 | 0 | 0 | 1 | 8 | 13 | 24 | 32 | 46 | 100 |
| city | 0 | -0 | -0 | 0 | 0 | 0 | -0 | 0 | -0 | 1 | -0 | 7 | 9 | 22 | 30 | 51 | 100 |
| basket | -0 | -0 | 0 | -1 | 1 | 1 | 2 | 4 | 2 | 6 | 23 | 91 | 98 | 112 | 230 | -46 | 100 |
| ask_drink | 0 | -0 | 0 | 0 | -0 | 0 | -0 | -0 | -0 | 0 | 0 | 5 | 13 | 28 | 41 | 56 | 100 |
| ask_day | 0 | 0 | 0 | -0 | -0 | 0 | -0 | 0 | -0 | 0 | 1 | 9 | 23 | 40 | 46 | 70 | 100 |
| exam | 0 | 0 | -0 | 0 | 0 | -0 | 0 | 0 | -0 | 1 | 1 | 9 | 13 | 26 | 40 | 59 | 100 |
| subscribed | 0 | -0 | -0 | -0 | -1 | -1 | -1 | -0 | -1 | 1 | 4 | 20 | 25 | 31 | 40 | 45 | 100 |
| cancel | 0 | -0 | -0 | -0 | -0 | -0 | -0 | -0 | -0 | -0 | -0 | 0 | 7 | 21 | 26 | 54 | 100 |
| payment | 0 | 0 | -0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 6 | 9 | 16 | 29 | 48 | 100 |
| weight | -0 | 0 | -0 | 0 | -0 | 0 | 0 | -0 | -0 | 2 | 1 | 1 | 8 | 7 | 23 | 55 | 100 |

### Recurring candidates

Candidate components (|C| ≥ 10% of |Δm|) in at least one pair. The median, minimum and maximum shares are computed over all analyzed pairs.

| Component | pairs (out of 16) | of which flips (out of 10) | median share | min | max | same sign everywhere | main roles |
|---|---|---|---|---|---|---|---|
| trunk.10.attn | 16 | 10 | +96% | +86% | +1304% | yes | marqueurs, options |
| head.0.mlp | 16 | 10 | +88% | +45% | +109% | yes | marqueurs, options |
| trunk.15.mlp | 16 | 10 | +62% | +37% | +200% | yes | marqueurs |
| trunk.4.mlp | 16 | 10 | +62% | -235% | +103% | no | modifiés |
| trunk.10.attn.h6 | 16 | 10 | +56% | -45% | +97% | no | marqueurs, options |
| trunk.14.mlp | 16 | 10 | +49% | -30% | +234% | no | marqueurs, options |
| trunk.14.attn | 16 | 10 | +36% | -71% | +785% | no | marqueurs, options |
| trunk.12.attn | 16 | 10 | +34% | +18% | +163% | yes | marqueurs, options, question |
| head.1.mlp | 16 | 10 | +27% | -23% | +34% | no | marqueurs |
| trunk.8.attn | 15 | 10 | +66% | +8% | +1979% | yes | contexte, modifiés, options, question |
| trunk.0.mlp | 15 | 9 | +54% | -706% | +175% | no | contexte, modifiés |
| trunk.10.mlp | 15 | 9 | +53% | -239% | +440% | no | marqueurs, options, question |
| trunk.9.mlp | 15 | 9 | +51% | -46% | +1657% | no | modifiés, options, question |
| trunk.7.mlp | 15 | 10 | +38% | -72% | +1089% | no | contexte, modifiés, question |
| trunk.13.mlp | 15 | 9 | +26% | -10% | +578% | no | marqueurs, options, question |
| trunk.1.mlp | 15 | 9 | +24% | -87% | +46% | no | contexte, modifiés |
| trunk.11.mlp | 15 | 9 | +24% | -202% | +71% | no | marqueurs, modifiés, options, question |
| trunk.9.conv | 15 | 9 | +24% | -254% | +1284% | no | modifiés, question |
| trunk.12.mlp | 15 | 9 | +23% | -506% | +54% | no | marqueurs, question |
| trunk.5.attn | 15 | 9 | +23% | -786% | +73% | no | contexte, modifiés, question |
| trunk.2.mlp | 14 | 8 | +26% | -84% | +280% | no | contexte, modifiés, question |
| trunk.10.attn.h11 | 14 | 9 | +19% | -591% | +50% | no | délimiteurs, marqueurs, options, question |
| trunk.12.attn.h12 | 13 | 8 | +15% | -26% | +431% | no | marqueurs, options |
| trunk.3.mlp | 13 | 8 | +14% | -735% | +316% | no | contexte, modifiés, question |
| trunk.8.attn.h7 | 12 | 8 | +21% | -10% | +962% | no | modifiés, options, question |
| trunk.7.conv | 12 | 9 | +19% | -204% | +191% | no | contexte, modifiés, question |
| trunk.6.conv | 12 | 8 | +18% | -167% | +583% | no | contexte, modifiés, question |
| trunk.12.attn.h13 | 12 | 6 | +18% | -4% | +467% | no | marqueurs, question |
| trunk.8.attn.h13 | 12 | 8 | +13% | -285% | +259% | no | modifiés, question |
| trunk.8.mlp | 12 | 8 | +13% | -706% | +3973% | no | contexte, modifiés, question |
| trunk.6.mlp | 12 | 9 | +12% | -718% | +44% | no | contexte, modifiés, question |
| trunk.8.attn.h12 | 11 | 8 | +15% | -1% | +207% | no | contexte, modifiés, options, question |
| trunk.5.mlp | 11 | 7 | +13% | -35% | +674% | no | contexte, modifiés, options, question |
| trunk.10.attn.h3 | 11 | 8 | +12% | -269% | +178% | no | marqueurs, options |
| trunk.8.attn.h4 | 11 | 7 | +6% | -555% | +235% | no | modifiés, question |
| trunk.2.attn | 11 | 6 | -2% | -1268% | +74% | no | modifiés, question |
| trunk.4.conv | 10 | 6 | +8% | -324% | +49% | no | modifiés |
| trunk.8.attn.h6 | 10 | 6 | +7% | -275% | +561% | no | contexte, modifiés, options, question |
| trunk.11.conv | 9 | 4 | +9% | -559% | +51% | no | marqueurs, options, question |
| trunk.12.attn.h6 | 9 | 6 | -6% | -388% | +214% | no | marqueurs, options, question |
| trunk.5.attn.h2 | 8 | 4 | +12% | -4% | +747% | no | contexte, modifiés, question |
| trunk.10.attn.h0 | 8 | 5 | -4% | -155% | +59% | no | contexte, marqueurs, options |
| trunk.2.attn.h8 | 7 | 4 | -2% | -180% | +69% | no | modifiés, question |
| trunk.3.conv | 7 | 3 | +2% | -17% | +458% | no | contexte, modifiés, question |
| trunk.10.attn.h1 | 7 | 5 | -1% | -26% | +1013% | no | marqueurs, options, question |
| trunk.10.attn.h15 | 6 | 4 | -8% | -27% | +407% | no | marqueurs, options |
| trunk.13.conv | 6 | 3 | +6% | -260% | +18% | no | délimiteurs, marqueurs, question |
| trunk.15.conv | 6 | 2 | +4% | -466% | +17% | no | marqueurs |
| trunk.10.attn.h2 | 5 | 4 | +8% | -8% | +68% | no | marqueurs, options |
| trunk.0.conv | 5 | 2 | +3% | -105% | +200% | no | contexte, modifiés |
| trunk.8.attn.h11 | 5 | 3 | +1% | -230% | +47% | no | modifiés, question |
| trunk.8.attn.h5 | 5 | 3 | -1% | -252% | +92% | no | modifiés, question |
| trunk.10.attn.h8 | 5 | 2 | +1% | -87% | +306% | no | marqueurs, options |
| trunk.14.attn.h6 | 4 | 3 | +4% | -38% | +26% | no | marqueurs, options |
| trunk.14.attn.h14 | 4 | 2 | +4% | -13% | +187% | no | marqueurs |
| trunk.10.attn.h10 | 4 | 3 | +3% | -165% | +14% | no | contexte, options, question |
| trunk.10.attn.h14 | 4 | 2 | +2% | -312% | +16% | no | marqueurs, options, question |
| trunk.8.attn.h3 | 4 | 2 | -2% | -21% | +252% | no | modifiés, options, question |
| trunk.14.attn.h12 | 4 | 2 | +2% | -5% | +43% | no | marqueurs |
| trunk.5.attn.h11 | 4 | 2 | -2% | -962% | +14% | no | question |
| trunk.1.conv | 4 | 2 | +1% | -8% | +53% | no | contexte, modifiés |
| trunk.5.attn.h15 | 4 | 3 | +1% | -73% | +111% | no | contexte, modifiés |
| trunk.10.attn.h9 | 3 | 1 | +5% | -7% | +75% | no | marqueurs, options |
| trunk.14.attn.h11 | 3 | 3 | +3% | -18% | +13% | no | marqueurs |
| trunk.14.attn.h8 | 3 | 2 | +3% | -242% | +12% | no | marqueurs |
| trunk.8.attn.h15 | 3 | 2 | -3% | -11% | +167% | no | marqueurs, modifiés |
| trunk.14.attn.h7 | 3 | 2 | +3% | -11% | +79% | no | marqueurs |
| trunk.10.attn.h7 | 3 | 2 | -2% | -14% | +586% | no | marqueurs |
| trunk.5.attn.h13 | 3 | 2 | +2% | -8% | +29% | no | modifiés, question |
| trunk.5.attn.h4 | 3 | 2 | -2% | -207% | +10% | no | contexte, question |
| trunk.12.attn.h0 | 3 | 2 | -1% | -202% | +10% | no | marqueurs, options, question |
| trunk.12.attn.h4 | 3 | 1 | +1% | -176% | +13% | no | marqueurs, question |
| trunk.10.attn.h5 | 3 | 2 | +1% | -76% | +72% | no | délimiteurs, marqueurs, question |
| trunk.2.attn.h0 | 3 | 1 | +0% | -148% | +27% | no | modifiés |
| trunk.12.attn.h5 | 3 | 2 | +0% | -109% | +4% | no | marqueurs |
| trunk.5.attn.h14 | 3 | 2 | -0% | -44% | +58% | no | contexte, modifiés |
| trunk.2.attn.h3 | 3 | 2 | +0% | -11% | +26% | no | modifiés |
| trunk.14.attn.h4 | 3 | 2 | +0% | -47% | +26% | no | marqueurs |
| trunk.5.attn.h7 | 3 | 2 | +0% | -157% | +61% | no | contexte, modifiés |
| trunk.5.attn.h12 | 3 | 1 | +0% | -84% | +42% | no | modifiés |
| trunk.12.attn.h14 | 3 | 2 | -0% | -9% | +399% | no | marqueurs, options, question |
| trunk.5.attn.h9 | 3 | 2 | -0% | -15% | +17% | no | contexte, modifiés |
| trunk.14.attn.h9 | 2 | 1 | +6% | -7% | +247% | no | marqueurs |
| head.0.attn | 2 | 1 | +5% | -76% | +16% | no | marqueurs |
| trunk.14.attn.h5 | 2 | 1 | +5% | -135% | +17% | no | marqueurs |
| trunk.14.attn.h10 | 2 | 1 | +4% | -7% | +200% | no | marqueurs |
| trunk.8.attn.h10 | 2 | 1 | -3% | -19% | +354% | no | modifiés, question |
| trunk.12.attn.h7 | 2 | 1 | +3% | -257% | +65% | no | marqueurs, options |
| trunk.14.attn.h15 | 2 | 1 | +2% | -167% | +18% | no | marqueurs, question |
| trunk.14.attn.h3 | 2 | 1 | +2% | -1% | +259% | no | marqueurs |
| trunk.8.attn.h0 | 2 | 1 | -2% | -31% | +17% | no | contexte, modifiés |
| trunk.14.attn.h1 | 2 | 1 | +2% | -1% | +77% | no | marqueurs |
| trunk.12.attn.h10 | 2 | 2 | +2% | -3% | +27% | no | délimiteurs, question |
| trunk.2.attn.h7 | 2 | 1 | +2% | -257% | +35% | no | contexte, modifiés |
| trunk.12.attn.h2 | 2 | 1 | +1% | -33% | +52% | no | marqueurs |
| trunk.14.attn.h13 | 2 | 1 | -1% | -137% | +28% | no | marqueurs, options |
| trunk.5.attn.h5 | 2 | 1 | +1% | -37% | +84% | no | modifiés |
| trunk.12.attn.h3 | 2 | 1 | +1% | -3% | +23% | no | options, question |
| trunk.8.attn.h2 | 2 | 1 | +1% | -6% | +39% | no | options, question |
| trunk.10.attn.h12 | 2 | 1 | +1% | -34% | +100% | no | contexte, options |
| trunk.5.attn.h3 | 2 | 1 | +1% | -16% | +173% | no | contexte, modifiés |
| trunk.8.attn.h8 | 2 | 1 | +1% | -8% | +239% | no | modifiés |
| trunk.2.attn.h5 | 2 | 1 | -1% | -165% | +10% | no | modifiés, question |
| trunk.2.attn.h9 | 2 | 1 | -1% | -60% | +1% | no | modifiés, question |
| trunk.14.attn.h0 | 2 | 1 | -0% | -48% | +190% | no | marqueurs |
| trunk.5.attn.h8 | 2 | 1 | +0% | -118% | +90% | no | modifiés, question |
| trunk.5.attn.h1 | 2 | 1 | +0% | -256% | +6% | no | question |
| trunk.8.attn.h9 | 2 | 1 | -0% | -135% | +43% | no | contexte, question |
| trunk.2.attn.h2 | 2 | 1 | -0% | -41% | +2% | no | modifiés |
| trunk.8.attn.h14 | 2 | 1 | -0% | -461% | +69% | no | modifiés, question |
| trunk.5.attn.h10 | 2 | 1 | +0% | -97% | +16% | no | contexte, modifiés |
| trunk.10.attn.h4 | 2 | 1 | -0% | -18% | +1% | no | marqueurs, options |
| trunk.2.attn.h12 | 2 | 1 | -0% | -80% | +6% | no | modifiés |
| trunk.2.attn.h11 | 2 | 1 | +0% | -18% | +26% | no | délimiteurs, modifiés |
| trunk.12.attn.h1 | 2 | 2 | -0% | -36% | +15% | no | marqueurs, options |
| trunk.5.attn.h0 | 2 | 1 | -0% | -81% | +21% | no | contexte, modifiés |
| trunk.2.attn.h4 | 2 | 0 | +0% | -437% | +7% | no | modifiés |
| trunk.12.attn.h8 | 1 | 0 | -2% | -19% | +4% | no | options |
| head.0.attn.h14 | 1 | 0 | +2% | -18% | +6% | no | marqueurs |
| trunk.10.attn.h13 | 1 | 0 | +1% | -3% | +134% | no | délimiteurs |
| trunk.5.attn.h6 | 1 | 1 | +1% | -2% | +40% | no | contexte |
| head.0.attn.h15 | 1 | 0 | +1% | -45% | +3% | no | marqueurs |
| trunk.12.attn.h11 | 1 | 0 | +1% | -6% | +45% | no | marqueurs |
| trunk.14.attn.h2 | 1 | 0 | +1% | -2% | +101% | no | marqueurs |
| head.0.attn.h2 | 1 | 0 | +1% | -27% | +2% | no | marqueurs |
| trunk.12.attn.h9 | 1 | 1 | -0% | -11% | +4% | no | délimiteurs |
| head.0.attn.h11 | 1 | 0 | +0% | -0% | +10% | no | marqueurs |
| trunk.12.attn.h15 | 1 | 0 | -0% | -148% | +9% | no | question |
| head.0.attn.h8 | 1 | 0 | +0% | -34% | +2% | no | marqueurs |
| head.1.attn.h4 | 1 | 0 | +0% | -0% | +26% | no | marqueurs |
| head.1.attn | 1 | 0 | +0% | -3% | +27% | no | marqueurs |
| trunk.2.attn.h10 | 1 | 0 | -0% | -12% | +8% | no | contexte |
| trunk.2.attn.h13 | 1 | 0 | +0% | -57% | +2% | no | modifiés |
| head.0.attn.h0 | 1 | 0 | +0% | -3% | +10% | no | marqueurs |
| head.0.attn.h6 | 1 | 1 | +0% | -6% | +15% | no | marqueurs |
| head.0.attn.h10 | 1 | 0 | +0% | -22% | +5% | no | marqueurs |
| trunk.2.attn.h14 | 1 | 1 | +0% | -5% | +65% | no | modifiés |
| trunk.2.attn.h15 | 1 | 1 | -0% | -9% | +33% | no | modifiés |
| trunk.2.attn.h6 | 1 | 0 | -0% | -3% | +12% | no | contexte |
| trunk.8.attn.h1 | 1 | 0 | +0% | -3% | +102% | no | modifiés |
| head.0.attn.h12 | 1 | 0 | +0% | -1% | +39% | no | marqueurs |

### First order versus conductance

Recall: share of the candidates found among the components with the largest |first order|; in parentheses, the mean recall of a random draw. The last three columns give the sum of the first order over a complete cut, as a share of Δm: the linear approximation of Δm made from that state (100% if it were exact).

| Pair | signs, layers | Spearman, layers | recall, layers | signs, heads | Spearman, heads | recall, heads | Σ embed | Σ trunk output | Σ marqueurs |
|---|---|---|---|---|---|---|---|---|---|
| sky | 67% | 0.30 | 82% (78%) | 71% | 0.45 | 50% (9%) | +3% | +16% | +55% |
| drink | 86% | 0.80 | 84% (69%) | 77% | 0.72 | 67% (9%) | +9% | +47% | +94% |
| fever | 89% | 0.82 | 85% (75%) | 91% | 0.96 | 86% (16%) | -173% | +57% | +91% |
| door | 83% | 0.63 | 88% (72%) | 75% | 0.61 | 70% (8%) | +4% | +45% | +105% |
| light | 56% | 0.31 | 73% (72%) | 67% | 0.50 | 75% (6%) | +4% | +31% | +89% |
| age | 78% | 0.62 | 100% (100%) | 78% | 0.56 | 92% (74%) | +1633% | +483% | +181% |
| order | 64% | 0.43 | 79% (78%) | 61% | 0.23 | 61% (14%) | +32% | +2% | +48% |
| city | 83% | 0.60 | 80% (69%) | 78% | 0.61 | 62% (6%) | +7% | +30% | +109% |
| basket | 67% | 0.33 | 94% (89%) | 66% | 0.46 | 87% (64%) | -266% | +602% | +437% |
| ask_drink | 83% | 0.61 | 86% (78%) | 66% | 0.47 | 62% (6%) | +16% | +30% | +100% |
| ask_day | 67% | 0.69 | 79% (67%) | 76% | 0.61 | 71% (13%) | +2% | +65% | +92% |
| exam | 56% | 0.31 | 83% (67%) | 67% | 0.45 | 77% (10%) | -11% | +17% | +46% |
| subscribed | 67% | 0.48 | 80% (69%) | 68% | 0.41 | 68% (22%) | -25% | +80% | +70% |
| cancel | 53% | 0.16 | 84% (86%) | 70% | 0.49 | 30% (8%) | -20% | +31% | +100% |
| payment | 53% | 0.21 | 81% (72%) | 61% | 0.36 | 45% (9%) | -11% | +3% | +32% |
| weight | 83% | 0.66 | 86% (81%) | 72% | 0.45 | 59% (13%) | +54% | +72% | +82% |

## sky (text, changed: contexte)

- a: contexte `"The sky is blue."`, question `Is the sky blue?`; m = +9.9037
- b: contexte `"The sky is green."`, question `Is the sky blue?`; m = +1.0211
- modified positions (b → a): 5: `Ġgreen` → `Ġblue`
- Δm = +8.8826; decision flip: no
- N = 128 steps; completeness 4.9e-04; heads 6.6e-07; conservation 7.1e-04 (maximum gaps, as a share of |Δm|)

Flow map (share of Δm carried by each role), dominant position (position, token of a, share of Δm) and metric readout (gap m(a) - m(b) read at this state, as a share of Δm):

| Cut | modifiés | contexte | question | options | marqueurs | délimiteurs | dominant position | readout |
|---|---|---|---|---|---|---|---|---|
| trunk.0.resid_pre | +100% | +0% | +0% | -0% | -0% | +0% | 5 `Ġblue` +100% | +0% |
| trunk.1.resid_pre | +98% | +2% | +0% | -0% | +0% | -0% | 5 `Ġblue` +98% | -0% |
| trunk.2.resid_pre | +100% | -1% | -0% | +0% | +0% | +0% | 5 `Ġblue` +100% | -0% |
| trunk.3.resid_pre | +69% | -2% | +33% | +0% | +0% | +1% | 5 `Ġblue` +69% | +0% |
| trunk.4.resid_pre | +67% | -1% | +33% | +0% | +0% | +1% | 5 `Ġblue` +67% | +0% |
| trunk.5.resid_pre | +70% | -3% | +33% | +0% | -0% | +1% | 5 `Ġblue` +70% | -0% |
| trunk.6.resid_pre | +42% | -3% | +60% | -1% | +0% | +1% | 11 `Ġblue` +62% | -0% |
| trunk.7.resid_pre | +45% | -5% | +60% | -0% | +0% | +0% | 11 `Ġblue` +62% | +0% |
| trunk.8.resid_pre | +43% | -3% | +62% | -1% | +0% | -1% | 11 `Ġblue` +59% | -0% |
| trunk.9.resid_pre | +48% | -2% | +46% | +9% | -1% | +0% | 5 `Ġblue` +48% | +1% |
| trunk.10.resid_pre | +45% | +1% | +45% | +9% | -2% | +2% | 5 `Ġblue` +45% | +1% |
| trunk.11.resid_pre | -2% | -1% | +4% | +30% | +53% | +16% | 26 `<|mask|>` +53% | +13% |
| trunk.12.resid_pre | -2% | -1% | +6% | +25% | +58% | +15% | 26 `<|mask|>` +59% | +28% |
| trunk.13.resid_pre | +0% | -0% | +5% | +2% | +73% | +20% | 26 `<|mask|>` +70% | +41% |
| trunk.14.resid_pre | +0% | -0% | +5% | -1% | +79% | +17% | 26 `<|mask|>` +75% | +47% |
| trunk.15.resid_pre | -0% | -1% | +1% | -0% | +98% | +2% | 26 `<|mask|>` +86% | +77% |
| trunk.final_pre | -0% | -1% | +1% | +1% | +98% | +1% | 26 `<|mask|>` +86% | +100% |
| head.0.resid_pre | -0% | -1% | +1% | +1% | +98% | +1% | 26 `<|mask|>` +86% | — |
| head.0.resid_mid | -0% | +0% | +0% | +1% | +98% | +1% | 26 `<|mask|>` +85% | — |
| head.1.resid_pre | -0% | +0% | +0% | +1% | +98% | +1% | 26 `<|mask|>` +85% | — |
| head.1.resid_mid | +0% | +0% | +0% | +0% | +100% | +0% | 26 `<|mask|>` +87% | — |
| head.1.resid_post | +0% | +0% | +0% | +0% | +100% | +0% | 26 `<|mask|>` +87% | — |
| head.markers | +0% | +0% | +0% | +0% | +100% | +0% | — | — |

Layer ranking (by decreasing |C|):

| Component | C / Δm | first order / Δm | main role | share of this role |
|---|---|---|---|---|
| trunk.10.attn | +97% | +23% | marqueurs | +54% |
| head.0.mlp | +88% | +36% | marqueurs | +86% |
| trunk.4.mlp | +60% | -3% | modifiés | +46% |
| trunk.15.mlp | +56% | +11% | marqueurs | +56% |
| trunk.10.mlp | +54% | +12% | options | +24% |
| trunk.0.mlp | +51% | -2% | modifiés | +53% |
| trunk.9.mlp | +50% | +2% | modifiés | +25% |
| trunk.5.mlp | +50% | -1% | question | +30% |
| trunk.14.mlp | +49% | +15% | marqueurs | +50% |
| trunk.8.attn | +49% | +1% | question | +21% |

Head ranking (by decreasing |C|):

| Component | C / Δm | first order / Δm | main role | share of this role |
|---|---|---|---|---|
| trunk.10.attn.h6 | +65% | +15% | marqueurs | +38% |
| trunk.2.attn.h8 | +30% | +1% | question | +29% |
| trunk.12.attn.h13 | +21% | +7% | marqueurs | +13% |
| trunk.12.attn.h12 | +17% | +3% | marqueurs | +12% |
| trunk.8.attn.h4 | +14% | -3% | modifiés | +18% |
| trunk.5.attn.h2 | +14% | +1% | question | +7% |
| trunk.12.attn.h6 | -14% | -4% | marqueurs | -10% |
| trunk.5.attn.h11 | +13% | +0% | question | +17% |
| trunk.10.attn.h2 | +13% | +1% | marqueurs | +7% |
| trunk.8.attn.h6 | +12% | +6% | options | +4% |

Candidates (|C| ≥ 10% of |Δm|): trunk.10.attn (+97%), head.0.mlp (+88%), trunk.10.attn.h6 (+65%), trunk.4.mlp (+60%), trunk.15.mlp (+56%), trunk.10.mlp (+54%), trunk.0.mlp (+51%), trunk.9.mlp (+50%), trunk.5.mlp (+50%), trunk.14.mlp (+49%), trunk.8.attn (+49%), trunk.2.attn (+40%), trunk.2.mlp (+39%), trunk.14.attn (+34%), trunk.12.attn (+34%), trunk.2.attn.h8 (+30%), trunk.13.mlp (+27%), head.1.mlp (+27%), trunk.5.attn (+26%), trunk.9.conv (+26%), trunk.12.mlp (+23%), trunk.11.mlp (+23%), trunk.12.attn.h13 (+21%), trunk.6.conv (+17%), trunk.12.attn.h12 (+17%), trunk.11.conv (+16%), trunk.8.attn.h4 (+14%), trunk.3.conv (+14%), trunk.5.attn.h2 (+14%), trunk.12.attn.h6 (-14%), trunk.13.conv (+13%), trunk.7.mlp (+13%), trunk.5.attn.h11 (+13%), trunk.10.attn.h2 (+13%), trunk.8.mlp (+13%), trunk.1.mlp (+13%), trunk.15.conv (+12%), trunk.8.attn.h6 (+12%), trunk.10.attn.h3 (+11%), trunk.10.attn.h11 (+10%)

First order, layers: sign agreement 67% over 36 significant components; Spearman 0.30; candidate recall 82%
First order, heads: sign agreement 71% over 128 significant components; Spearman 0.45; candidate recall 50%
First order summed over a cut (share of Δm): embed +3%, trunk.final_pre +16%, head.markers +55%

## drink (text, changed: contexte)

- a: contexte `"Anna ordered coffee, not tea."`, question `Did Anna order coffee?`; m = +5.3689
- b: contexte `"Anna ordered tea, not coffee."`, question `Did Anna order coffee?`; m = -0.5143
- modified positions (b → a): 4: `Ġtea` → `Ġcoffee`, 7: `Ġcoffee` → `Ġtea`
- Δm = +5.8831; decision flip: yes
- N = 128 steps; completeness 9.6e-05; heads 8.1e-07; conservation 6.2e-05 (maximum gaps, as a share of |Δm|)

Flow map (share of Δm carried by each role), dominant position (position, token of a, share of Δm) and metric readout (gap m(a) - m(b) read at this state, as a share of Δm):

| Cut | modifiés | contexte | question | options | marqueurs | délimiteurs | dominant position | readout |
|---|---|---|---|---|---|---|---|---|
| trunk.0.resid_pre | +100% | -0% | +0% | -0% | -0% | +0% | 4 `Ġcoffee` +107% | +0% |
| trunk.1.resid_pre | +102% | -2% | +0% | -0% | +0% | +0% | 4 `Ġcoffee` +107% | +0% |
| trunk.2.resid_pre | +102% | -3% | +0% | -0% | +0% | +1% | 4 `Ġcoffee` +107% | -0% |
| trunk.3.resid_pre | +93% | -1% | +7% | +0% | -0% | -0% | 4 `Ġcoffee` +102% | -0% |
| trunk.4.resid_pre | +95% | -3% | +7% | +0% | -0% | +0% | 4 `Ġcoffee` +101% | +0% |
| trunk.5.resid_pre | +93% | +1% | +7% | +0% | -0% | -1% | 4 `Ġcoffee` +103% | +0% |
| trunk.6.resid_pre | +75% | +0% | +26% | -1% | -1% | +0% | 4 `Ġcoffee` +79% | -0% |
| trunk.7.resid_pre | +60% | +15% | +27% | -1% | -1% | +0% | 4 `Ġcoffee` +70% | -0% |
| trunk.8.resid_pre | +49% | +26% | +26% | -1% | -1% | +0% | 4 `Ġcoffee` +70% | -0% |
| trunk.9.resid_pre | -7% | -1% | +99% | +9% | +1% | -1% | 13 `Ġcoffee` +92% | +1% |
| trunk.10.resid_pre | -8% | -0% | +99% | +9% | +1% | -1% | 13 `Ġcoffee` +94% | -0% |
| trunk.11.resid_pre | +3% | -1% | +16% | +17% | +63% | +2% | 28 `<|mask|>` +44% | +10% |
| trunk.12.resid_pre | +3% | -1% | +15% | +16% | +66% | +1% | 28 `<|mask|>` +47% | +12% |
| trunk.13.resid_pre | +3% | -1% | +10% | +5% | +85% | -2% | 28 `<|mask|>` +52% | +30% |
| trunk.14.resid_pre | +3% | -1% | +10% | +1% | +90% | -4% | 28 `<|mask|>` +57% | +48% |
| trunk.15.resid_pre | -0% | -1% | -0% | +2% | +100% | -1% | 28 `<|mask|>` +82% | +58% |
| trunk.final_pre | -0% | -1% | -0% | +1% | +101% | -1% | 28 `<|mask|>` +82% | +100% |
| head.0.resid_pre | -0% | -1% | -0% | +1% | +101% | -1% | 28 `<|mask|>` +82% | — |
| head.0.resid_mid | -0% | -0% | +0% | +1% | +99% | +0% | 28 `<|mask|>` +77% | — |
| head.1.resid_pre | -0% | -0% | +0% | +1% | +99% | +0% | 28 `<|mask|>` +77% | — |
| head.1.resid_mid | +0% | +0% | +0% | +0% | +100% | +0% | 28 `<|mask|>` +78% | — |
| head.1.resid_post | +0% | +0% | +0% | +0% | +100% | +0% | 28 `<|mask|>` +78% | — |
| head.markers | +0% | +0% | +0% | +0% | +100% | +0% | — | — |

Layer ranking (by decreasing |C|):

| Component | C / Δm | first order / Δm | main role | share of this role |
|---|---|---|---|---|
| trunk.10.attn | +93% | +49% | marqueurs | +61% |
| head.0.mlp | +88% | +71% | marqueurs | +88% |
| trunk.8.attn | +84% | +42% | question | +78% |
| trunk.4.mlp | +80% | +21% | modifiés | +73% |
| trunk.0.mlp | +79% | +0% | modifiés | +76% |
| trunk.15.mlp | +65% | +35% | marqueurs | +65% |
| trunk.10.mlp | +59% | +36% | marqueurs | +32% |
| trunk.14.mlp | +55% | +31% | marqueurs | +54% |
| trunk.7.mlp | +54% | +17% | modifiés | +31% |
| trunk.12.mlp | +37% | +26% | marqueurs | +32% |

Head ranking (by decreasing |C|):

| Component | C / Δm | first order / Δm | main role | share of this role |
|---|---|---|---|---|
| trunk.10.attn.h6 | +74% | +29% | marqueurs | +53% |
| trunk.5.attn.h2 | +40% | +10% | modifiés | +34% |
| trunk.8.attn.h4 | +38% | +5% | question | +30% |
| trunk.2.attn.h8 | -27% | -3% | modifiés | -24% |
| trunk.8.attn.h13 | +20% | +19% | question | +14% |
| trunk.12.attn.h6 | -17% | -12% | marqueurs | -13% |
| trunk.10.attn.h11 | +16% | +19% | options | +6% |
| trunk.12.attn.h12 | +16% | +6% | marqueurs | +16% |
| trunk.8.attn.h12 | +15% | +5% | question | +16% |
| trunk.10.attn.h3 | +12% | +6% | marqueurs | +6% |

Candidates (|C| ≥ 10% of |Δm|): trunk.10.attn (+93%), head.0.mlp (+88%), trunk.8.attn (+84%), trunk.4.mlp (+80%), trunk.0.mlp (+79%), trunk.10.attn.h6 (+74%), trunk.15.mlp (+65%), trunk.10.mlp (+59%), trunk.14.mlp (+55%), trunk.7.mlp (+54%), trunk.5.attn.h2 (+40%), trunk.8.attn.h4 (+38%), trunk.12.mlp (+37%), trunk.5.attn (+30%), trunk.2.attn.h8 (-27%), trunk.11.mlp (+27%), trunk.9.mlp (+27%), trunk.13.mlp (+26%), trunk.14.attn (+26%), head.1.mlp (+25%), trunk.1.mlp (+25%), trunk.9.conv (+25%), trunk.7.conv (+23%), trunk.8.attn.h13 (+20%), trunk.12.attn (+18%), trunk.3.conv (-17%), trunk.12.attn.h6 (-17%), trunk.8.mlp (+17%), trunk.10.attn.h11 (+16%), trunk.12.attn.h12 (+16%), trunk.6.mlp (+16%), trunk.11.conv (+16%), trunk.8.attn.h12 (+15%), trunk.10.attn.h3 (+12%), trunk.2.attn (-12%), trunk.8.attn.h7 (+11%), trunk.10.attn.h0 (-10%)

First order, layers: sign agreement 86% over 36 significant components; Spearman 0.80; candidate recall 84%
First order, heads: sign agreement 77% over 127 significant components; Spearman 0.72; candidate recall 67%
First order summed over a cut (share of Δm): embed +9%, trunk.final_pre +47%, head.markers +94%

## fever (json, changed: contexte)

- a: contexte `{"patient": "P-102", "temperature_c": 39.2}`, question `Does the patient have a fever?`; m = +7.8626
- b: contexte `{"patient": "P-102", "temperature_c": 36.8}`, question `Does the patient have a fever?`; m = +6.7172
- modified positions (b → a): 16: `36` → `39`, 18: `8` → `2`
- Δm = +1.1455; decision flip: no
- N = 128 steps; completeness 8.8e-05; heads 2.8e-06; conservation 5.5e-05 (maximum gaps, as a share of |Δm|)

Flow map (share of Δm carried by each role), dominant position (position, token of a, share of Δm) and metric readout (gap m(a) - m(b) read at this state, as a share of Δm):

| Cut | modifiés | contexte | question | options | marqueurs | délimiteurs | dominant position | readout |
|---|---|---|---|---|---|---|---|---|
| trunk.0.resid_pre | +100% | -0% | +0% | +0% | -0% | -0% | 16 `39` +113% | +0% |
| trunk.1.resid_pre | +104% | -4% | -0% | -0% | +0% | +0% | 16 `39` +107% | +0% |
| trunk.2.resid_pre | +76% | +27% | -0% | +0% | +0% | -3% | 16 `39` +83% | -0% |
| trunk.3.resid_pre | +76% | +16% | +11% | +1% | -0% | -4% | 16 `39` +93% | -0% |
| trunk.4.resid_pre | +93% | -2% | +9% | +1% | -0% | -1% | 16 `39` +104% | -0% |
| trunk.5.resid_pre | +99% | -8% | +9% | +1% | -0% | -1% | 16 `39` +110% | -0% |
| trunk.6.resid_pre | +112% | -29% | +16% | +2% | -0% | +0% | 16 `39` +109% | -0% |
| trunk.7.resid_pre | +109% | -25% | +15% | +1% | -0% | +0% | 16 `39` +101% | -0% |
| trunk.8.resid_pre | +130% | -47% | +13% | +1% | -0% | +3% | 16 `39` +121% | -0% |
| trunk.9.resid_pre | -1% | -7% | +111% | +0% | -1% | -2% | 26 `Ġfever` +119% | +1% |
| trunk.10.resid_pre | +5% | -8% | +114% | +1% | -3% | -9% | 26 `Ġfever` +87% | +0% |
| trunk.11.resid_pre | +13% | -7% | +41% | -0% | +51% | +3% | 41 `<|mask|>` +63% | +9% |
| trunk.12.resid_pre | +14% | -8% | +39% | -6% | +56% | +5% | 41 `<|mask|>` +69% | +10% |
| trunk.13.resid_pre | +11% | -1% | +25% | -0% | +62% | +3% | 41 `<|mask|>` +55% | +26% |
| trunk.14.resid_pre | +10% | -1% | +26% | +6% | +58% | +0% | 41 `<|mask|>` +53% | +34% |
| trunk.15.resid_pre | +6% | +1% | -1% | +1% | +91% | +1% | 41 `<|mask|>` +95% | +63% |
| trunk.final_pre | +7% | +1% | -0% | +1% | +92% | -0% | 41 `<|mask|>` +94% | +100% |
| head.0.resid_pre | +7% | +1% | -0% | +1% | +92% | -0% | 41 `<|mask|>` +94% | — |
| head.0.resid_mid | +1% | +0% | -1% | +3% | +96% | +1% | 41 `<|mask|>` +89% | — |
| head.1.resid_pre | +1% | +0% | -1% | +3% | +96% | +1% | 41 `<|mask|>` +89% | — |
| head.1.resid_mid | +0% | +0% | +0% | +0% | +100% | +0% | 41 `<|mask|>` +94% | — |
| head.1.resid_post | +0% | +0% | +0% | +0% | +100% | +0% | 41 `<|mask|>` +94% | — |
| head.markers | +0% | +0% | +0% | +0% | +100% | +0% | — | — |

Layer ranking (by decreasing |C|):

| Component | C / Δm | first order / Δm | main role | share of this role |
|---|---|---|---|---|
| trunk.2.attn | -177% | -115% | modifiés | -174% |
| trunk.8.attn | +90% | +56% | question | +103% |
| trunk.10.attn | +89% | +56% | marqueurs | +53% |
| trunk.2.mlp | -84% | -79% | modifiés | -56% |
| trunk.0.mlp | +83% | +27% | modifiés | +67% |
| head.0.mlp | +83% | +70% | marqueurs | +79% |
| trunk.15.mlp | +70% | +43% | marqueurs | +71% |
| trunk.9.conv | +67% | +45% | question | +91% |
| trunk.10.mlp | +57% | +29% | marqueurs | +24% |
| trunk.3.mlp | -56% | -65% | modifiés | -40% |

Head ranking (by decreasing |C|):

| Component | C / Δm | first order / Δm | main role | share of this role |
|---|---|---|---|---|
| trunk.2.attn.h0 | -148% | -84% | modifiés | -146% |
| trunk.8.attn.h13 | +98% | +77% | question | +94% |
| trunk.8.attn.h12 | +83% | +61% | question | +83% |
| trunk.8.attn.h4 | -46% | -34% | question | -43% |
| trunk.10.attn.h11 | +42% | +23% | question | +39% |
| trunk.10.attn.h6 | +32% | +31% | marqueurs | +27% |
| trunk.5.attn.h2 | +29% | +26% | contexte | +11% |
| trunk.2.attn.h4 | -19% | -12% | modifiés | -19% |
| trunk.5.attn.h3 | -16% | -13% | modifiés | -14% |
| trunk.10.attn.h8 | +16% | +14% | marqueurs | +12% |

Candidates (|C| ≥ 10% of |Δm|): trunk.2.attn (-177%), trunk.2.attn.h0 (-148%), trunk.8.attn.h13 (+98%), trunk.8.attn (+90%), trunk.10.attn (+89%), trunk.2.mlp (-84%), trunk.0.mlp (+83%), head.0.mlp (+83%), trunk.8.attn.h12 (+83%), trunk.15.mlp (+70%), trunk.9.conv (+67%), trunk.10.mlp (+57%), trunk.3.mlp (-56%), trunk.14.mlp (+53%), trunk.8.attn.h4 (-46%), trunk.14.attn (+43%), trunk.10.attn.h11 (+42%), trunk.4.conv (+39%), trunk.5.attn (-37%), trunk.4.mlp (+32%), trunk.10.attn.h6 (+32%), trunk.0.conv (+30%), head.1.mlp (+30%), trunk.5.attn.h2 (+29%), trunk.12.attn (+26%), trunk.11.mlp (+22%), trunk.2.attn.h4 (-19%), trunk.13.mlp (+19%), trunk.1.mlp (-16%), trunk.5.attn.h3 (-16%), trunk.10.attn.h8 (+16%), trunk.5.attn.h12 (-16%), trunk.3.conv (+15%), trunk.9.mlp (+15%), trunk.15.conv (+15%), trunk.10.attn.h1 (-15%), trunk.12.attn.h4 (+13%), trunk.14.attn.h14 (+12%), trunk.1.conv (+12%), trunk.6.conv (+12%), trunk.10.attn.h14 (-12%), trunk.12.mlp (+11%), trunk.10.attn.h9 (+11%), trunk.12.attn.h13 (+11%), trunk.14.attn.h12 (+11%), trunk.8.attn.h3 (-11%), trunk.10.attn.h0 (+11%), trunk.8.attn.h7 (-10%)

First order, layers: sign agreement 89% over 36 significant components; Spearman 0.82; candidate recall 85%
First order, heads: sign agreement 91% over 127 significant components; Spearman 0.96; candidate recall 86%
First order summed over a cut (share of Δm): embed -173%, trunk.final_pre +57%, head.markers +91%

## door (text, changed: contexte)

- a: contexte `"The door is open."`, question `Is the door open?`; m = +11.1678
- b: contexte `"The door is closed."`, question `Is the door open?`; m = +4.2082
- modified positions (b → a): 5: `Ġclosed` → `Ġopen`
- Δm = +6.9596; decision flip: no
- N = 128 steps; completeness 9.9e-05; heads 2.4e-07; conservation 4.8e-05 (maximum gaps, as a share of |Δm|)

Flow map (share of Δm carried by each role), dominant position (position, token of a, share of Δm) and metric readout (gap m(a) - m(b) read at this state, as a share of Δm):

| Cut | modifiés | contexte | question | options | marqueurs | délimiteurs | dominant position | readout |
|---|---|---|---|---|---|---|---|---|
| trunk.0.resid_pre | +100% | +0% | -0% | -0% | -0% | +0% | 5 `Ġopen` +100% | +0% |
| trunk.1.resid_pre | +98% | +2% | +0% | +0% | -0% | -0% | 5 `Ġopen` +98% | +0% |
| trunk.2.resid_pre | +100% | +0% | +0% | -0% | -0% | -0% | 5 `Ġopen` +100% | +0% |
| trunk.3.resid_pre | +102% | -3% | +0% | +0% | -0% | +0% | 5 `Ġopen` +102% | -0% |
| trunk.4.resid_pre | +99% | -0% | +0% | +0% | -0% | +0% | 5 `Ġopen` +99% | -0% |
| trunk.5.resid_pre | +91% | +8% | +0% | +0% | +0% | +0% | 5 `Ġopen` +91% | -0% |
| trunk.6.resid_pre | +53% | +23% | +23% | +1% | -0% | -1% | 5 `Ġopen` +53% | +0% |
| trunk.7.resid_pre | +51% | +26% | +23% | +1% | -0% | -1% | 5 `Ġopen` +51% | +0% |
| trunk.8.resid_pre | +43% | +33% | +23% | +1% | -0% | -0% | 5 `Ġopen` +43% | +0% |
| trunk.9.resid_pre | +22% | +5% | +60% | +13% | +2% | -2% | 11 `Ġopen` +56% | +0% |
| trunk.10.resid_pre | +20% | +6% | +59% | +13% | +2% | -0% | 11 `Ġopen` +49% | +0% |
| trunk.11.resid_pre | -1% | +3% | +13% | +22% | +46% | +18% | 26 `<|mask|>` +29% | +5% |
| trunk.12.resid_pre | -1% | +2% | +12% | +21% | +49% | +17% | 26 `<|mask|>` +32% | +16% |
| trunk.13.resid_pre | +1% | +5% | +15% | +5% | +66% | +8% | 26 `<|mask|>` +46% | +31% |
| trunk.14.resid_pre | +1% | +4% | +15% | +4% | +69% | +7% | 26 `<|mask|>` +50% | +37% |
| trunk.15.resid_pre | +0% | -0% | +1% | +2% | +96% | +2% | 26 `<|mask|>` +71% | +66% |
| trunk.final_pre | +0% | -0% | +1% | +1% | +97% | +1% | 26 `<|mask|>` +73% | +100% |
| head.0.resid_pre | +0% | -0% | +1% | +1% | +97% | +1% | 26 `<|mask|>` +73% | — |
| head.0.resid_mid | +0% | +0% | -1% | +1% | +100% | -0% | 26 `<|mask|>` +72% | — |
| head.1.resid_pre | +0% | +0% | -1% | +1% | +100% | -0% | 26 `<|mask|>` +72% | — |
| head.1.resid_mid | +0% | +0% | +0% | +0% | +100% | +0% | 26 `<|mask|>` +72% | — |
| head.1.resid_post | +0% | +0% | +0% | +0% | +100% | +0% | 26 `<|mask|>` +72% | — |
| head.markers | +0% | +0% | +0% | +0% | +100% | +0% | — | — |

Layer ranking (by decreasing |C|):

| Component | C / Δm | first order / Δm | main role | share of this role |
|---|---|---|---|---|
| trunk.10.attn | +94% | +30% | marqueurs | +44% |
| head.0.mlp | +87% | +88% | marqueurs | +88% |
| trunk.4.mlp | +73% | +5% | modifiés | +68% |
| trunk.15.mlp | +67% | +32% | marqueurs | +68% |
| trunk.8.mlp | +57% | +11% | question | +36% |
| trunk.8.attn | +53% | +37% | question | +40% |
| trunk.14.mlp | +48% | +27% | marqueurs | +47% |
| trunk.14.attn | +48% | +30% | marqueurs | +46% |
| trunk.10.mlp | +46% | +22% | options | +24% |
| trunk.0.mlp | +39% | +3% | modifiés | +39% |

Head ranking (by decreasing |C|):

| Component | C / Δm | first order / Δm | main role | share of this role |
|---|---|---|---|---|
| trunk.10.attn.h6 | +57% | -0% | marqueurs | +22% |
| trunk.12.attn.h13 | +26% | +15% | marqueurs | +17% |
| trunk.8.attn.h7 | +21% | +10% | question | +14% |
| trunk.8.attn.h6 | +21% | +12% | question | +7% |
| trunk.10.attn.h11 | +18% | +9% | délimiteurs | +5% |
| trunk.12.attn.h12 | +18% | +6% | marqueurs | +16% |
| trunk.10.attn.h3 | +16% | +9% | marqueurs | +8% |
| trunk.12.attn.h6 | -15% | -13% | marqueurs | -11% |
| trunk.10.attn.h15 | -12% | -8% | options | -7% |
| trunk.8.attn.h13 | +10% | +9% | question | +6% |

Candidates (|C| ≥ 10% of |Δm|): trunk.10.attn (+94%), head.0.mlp (+87%), trunk.4.mlp (+73%), trunk.15.mlp (+67%), trunk.8.mlp (+57%), trunk.10.attn.h6 (+57%), trunk.8.attn (+53%), trunk.14.mlp (+48%), trunk.14.attn (+48%), trunk.10.mlp (+46%), trunk.0.mlp (+39%), trunk.11.mlp (+36%), trunk.12.attn (+32%), trunk.7.mlp (+32%), trunk.9.mlp (+29%), trunk.13.mlp (+29%), trunk.6.conv (+26%), trunk.12.attn.h13 (+26%), trunk.2.mlp (+26%), head.1.mlp (+25%), trunk.12.mlp (+23%), trunk.4.conv (+22%), trunk.8.attn.h7 (+21%), trunk.11.conv (+21%), trunk.8.attn.h6 (+21%), trunk.6.mlp (+20%), trunk.1.mlp (+19%), trunk.10.attn.h11 (+18%), trunk.12.attn.h12 (+18%), trunk.9.conv (+16%), trunk.10.attn.h3 (+16%), trunk.12.attn.h6 (-15%), trunk.5.attn (+15%), trunk.3.mlp (+13%), trunk.10.attn.h15 (-12%), trunk.8.attn.h13 (+10%)

First order, layers: sign agreement 83% over 36 significant components; Spearman 0.63; candidate recall 88%
First order, heads: sign agreement 75% over 127 significant components; Spearman 0.61; candidate recall 70%
First order summed over a cut (share of Δm): embed +4%, trunk.final_pre +45%, head.markers +105%

## light (text, changed: contexte)

- a: contexte `"The kitchen light is on."`, question `Is the kitchen light on?`; m = +10.7881
- b: contexte `"The kitchen light is off."`, question `Is the kitchen light on?`; m = -2.3260
- modified positions (b → a): 6: `Ġoff` → `Ġon`
- Δm = +13.1141; decision flip: yes
- N = 128 steps; completeness 2.8e-03; heads 3.2e-07; conservation 5.6e-04 (maximum gaps, as a share of |Δm|)

Flow map (share of Δm carried by each role), dominant position (position, token of a, share of Δm) and metric readout (gap m(a) - m(b) read at this state, as a share of Δm):

| Cut | modifiés | contexte | question | options | marqueurs | délimiteurs | dominant position | readout |
|---|---|---|---|---|---|---|---|---|
| trunk.0.resid_pre | +100% | +0% | -0% | -0% | -0% | -0% | 6 `Ġon` +100% | +0% |
| trunk.1.resid_pre | +101% | -1% | +0% | +0% | +0% | -0% | 6 `Ġon` +101% | +0% |
| trunk.2.resid_pre | +104% | -3% | -0% | -0% | +0% | -0% | 6 `Ġon` +104% | +0% |
| trunk.3.resid_pre | +103% | -6% | +2% | +0% | +0% | +1% | 6 `Ġon` +103% | -0% |
| trunk.4.resid_pre | +103% | -6% | +2% | +0% | +0% | +1% | 6 `Ġon` +103% | -0% |
| trunk.5.resid_pre | +102% | -6% | +2% | +0% | -0% | +1% | 6 `Ġon` +102% | +0% |
| trunk.6.resid_pre | +82% | +6% | +12% | -1% | +0% | +0% | 6 `Ġon` +82% | +0% |
| trunk.7.resid_pre | +83% | +5% | +12% | -1% | -0% | +1% | 6 `Ġon` +83% | +0% |
| trunk.8.resid_pre | +68% | +19% | +12% | -1% | -0% | +1% | 6 `Ġon` +68% | +0% |
| trunk.9.resid_pre | +21% | +11% | +57% | +8% | -1% | +3% | 13 `Ġon` +59% | +0% |
| trunk.10.resid_pre | +23% | +9% | +58% | +7% | -0% | +3% | 13 `Ġon` +54% | +0% |
| trunk.11.resid_pre | +7% | +12% | +2% | +21% | +38% | +19% | 28 `<|mask|>` +28% | +8% |
| trunk.12.resid_pre | +7% | +12% | +2% | +19% | +40% | +20% | 28 `<|mask|>` +29% | +15% |
| trunk.13.resid_pre | +2% | +14% | +6% | +3% | +56% | +19% | 28 `<|mask|>` +32% | +29% |
| trunk.14.resid_pre | +2% | +14% | +6% | +1% | +62% | +16% | 28 `<|mask|>` +38% | +38% |
| trunk.15.resid_pre | +0% | +1% | +0% | +2% | +96% | +0% | 28 `<|mask|>` +69% | +61% |
| trunk.final_pre | +0% | +1% | +0% | +1% | +97% | +1% | 28 `<|mask|>` +70% | +100% |
| head.0.resid_pre | +0% | +1% | +0% | +1% | +97% | +1% | 28 `<|mask|>` +70% | — |
| head.0.resid_mid | +0% | +0% | -0% | +1% | +99% | +0% | 28 `<|mask|>` +70% | — |
| head.1.resid_pre | +0% | +0% | -0% | +1% | +99% | +0% | 28 `<|mask|>` +70% | — |
| head.1.resid_mid | +0% | +0% | +0% | +0% | +100% | +0% | 28 `<|mask|>` +71% | — |
| head.1.resid_post | +0% | +0% | +0% | +0% | +100% | +0% | 28 `<|mask|>` +71% | — |
| head.markers | +0% | +0% | +0% | +0% | +100% | +0% | — | — |

Layer ranking (by decreasing |C|):

| Component | C / Δm | first order / Δm | main role | share of this role |
|---|---|---|---|---|
| trunk.10.attn | +92% | +28% | marqueurs | +39% |
| head.0.mlp | +88% | +65% | marqueurs | +87% |
| trunk.8.attn | +70% | +17% | question | +51% |
| trunk.4.mlp | +68% | -1% | modifiés | +68% |
| trunk.15.mlp | +61% | +22% | marqueurs | +60% |
| trunk.8.mlp | +60% | -9% | modifiés | +31% |
| trunk.14.attn | +57% | +17% | marqueurs | +54% |
| trunk.9.mlp | +51% | -6% | question | +39% |
| trunk.12.attn | +44% | +6% | marqueurs | +26% |
| trunk.14.mlp | +43% | +15% | marqueurs | +43% |

Head ranking (by decreasing |C|):

| Component | C / Δm | first order / Δm | main role | share of this role |
|---|---|---|---|---|
| trunk.10.attn.h6 | +74% | +12% | marqueurs | +33% |
| trunk.12.attn.h13 | +26% | +9% | marqueurs | +9% |
| trunk.8.attn.h13 | +21% | +9% | question | +15% |
| trunk.8.attn.h7 | +20% | +8% | question | +14% |
| trunk.12.attn.h12 | +20% | +7% | marqueurs | +10% |
| trunk.8.attn.h12 | +15% | +2% | question | +8% |
| trunk.8.attn.h4 | +14% | -2% | question | +17% |
| trunk.10.attn.h11 | +13% | +12% | options | +4% |
| trunk.14.attn.h5 | +9% | +4% | marqueurs | +8% |
| trunk.10.attn.h15 | -9% | -5% | options | -5% |

Candidates (|C| ≥ 10% of |Δm|): trunk.10.attn (+92%), head.0.mlp (+88%), trunk.10.attn.h6 (+74%), trunk.8.attn (+70%), trunk.4.mlp (+68%), trunk.15.mlp (+61%), trunk.8.mlp (+60%), trunk.14.attn (+57%), trunk.9.mlp (+51%), trunk.12.attn (+44%), trunk.14.mlp (+43%), trunk.10.mlp (+41%), trunk.3.mlp (+33%), trunk.1.mlp (+30%), trunk.6.mlp (+29%), trunk.2.mlp (+29%), trunk.12.attn.h13 (+26%), trunk.12.mlp (+25%), head.1.mlp (+25%), trunk.11.mlp (+25%), trunk.7.conv (+25%), trunk.13.mlp (+21%), trunk.8.attn.h13 (+21%), trunk.8.attn.h7 (+20%), trunk.12.attn.h12 (+20%), trunk.0.mlp (+16%), trunk.6.conv (+15%), trunk.8.attn.h12 (+15%), trunk.8.attn.h4 (+14%), trunk.5.mlp (+14%), trunk.10.attn.h11 (+13%), trunk.7.mlp (+12%), trunk.13.conv (+11%), trunk.9.conv (+11%)

First order, layers: sign agreement 56% over 36 significant components; Spearman 0.31; candidate recall 73%
First order, heads: sign agreement 67% over 126 significant components; Spearman 0.50; candidate recall 75%
First order summed over a cut (share of Δm): embed +4%, trunk.final_pre +31%, head.markers +89%

## age (text, changed: contexte)

- a: contexte `"Paul is older than Marie."`, question `Is Paul older than Marie?`; m = +2.7980
- b: contexte `"Paul is younger than Marie."`, question `Is Paul older than Marie?`; m = +2.8670
- modified positions (b → a): 4: `Ġyounger` → `Ġolder`
- Δm = -0.0690; decision flip: no
- N = 128 steps; completeness 6.9e-03; heads 3.7e-05; conservation 5.2e-03 (maximum gaps, as a share of |Δm|)

Flow map (share of Δm carried by each role), dominant position (position, token of a, share of Δm) and metric readout (gap m(a) - m(b) read at this state, as a share of Δm):

| Cut | modifiés | contexte | question | options | marqueurs | délimiteurs | dominant position | readout |
|---|---|---|---|---|---|---|---|---|
| trunk.0.resid_pre | +100% | +0% | -0% | +0% | +0% | -0% | 4 `Ġolder` +100% | -0% |
| trunk.1.resid_pre | +129% | -28% | +0% | -0% | +0% | -0% | 4 `Ġolder` +129% | -2% |
| trunk.2.resid_pre | -25% | +126% | +0% | +0% | +0% | -0% | 5 `Ġthan` +88% | -1% |
| trunk.3.resid_pre | +423% | +68% | -350% | -8% | +6% | -38% | 11 `Ġolder` -442% | +6% |
| trunk.4.resid_pre | +415% | +57% | -350% | -9% | +6% | -18% | 4 `Ġolder` +415% | +1% |
| trunk.5.resid_pre | +456% | +15% | -350% | -5% | +5% | -20% | 4 `Ġolder` +456% | -4% |
| trunk.6.resid_pre | +1132% | -6% | -874% | -58% | +7% | -101% | 4 `Ġolder` +1132% | +10% |
| trunk.7.resid_pre | +1065% | +68% | -852% | -65% | +11% | -127% | 4 `Ġolder` +1065% | +8% |
| trunk.8.resid_pre | +731% | +393% | -842% | -73% | +17% | -126% | 11 `Ġolder` -881% | -9% |
| trunk.9.resid_pre | +1964% | +90% | -885% | -993% | +74% | -150% | 4 `Ġolder` +1964% | -49% |
| trunk.10.resid_pre | +1904% | +179% | -842% | -1004% | +55% | -192% | 4 `Ġolder` +1904% | -115% |
| trunk.11.resid_pre | -127% | +137% | -150% | -678% | +713% | +205% | 28 `<|mask|>` +1372% | -310% |
| trunk.12.resid_pre | -97% | +88% | -43% | -681% | +695% | +139% | 28 `<|mask|>` +1198% | +341% |
| trunk.13.resid_pre | -29% | -79% | -494% | -157% | +670% | +189% | 28 `<|mask|>` +1059% | +301% |
| trunk.14.resid_pre | -56% | -106% | -479% | +67% | +529% | +145% | 28 `<|mask|>` +1033% | -21% |
| trunk.15.resid_pre | -23% | +14% | -91% | +37% | +113% | +50% | 28 `<|mask|>` +413% | +512% |
| trunk.final_pre | -22% | +11% | -111% | +17% | +189% | +16% | 28 `<|mask|>` +445% | +100% |
| head.0.resid_pre | -22% | +11% | -111% | +17% | +189% | +16% | 28 `<|mask|>` +445% | — |
| head.0.resid_mid | -0% | -3% | -4% | +45% | +63% | -1% | 28 `<|mask|>` +292% | — |
| head.1.resid_pre | -0% | -3% | -4% | +45% | +62% | -1% | 28 `<|mask|>` +292% | — |
| head.1.resid_mid | -0% | -0% | -0% | -0% | +100% | -0% | 28 `<|mask|>` +332% | — |
| head.1.resid_post | -0% | -0% | -0% | -0% | +100% | -0% | 28 `<|mask|>` +332% | — |
| head.markers | +0% | +0% | +0% | +0% | +100% | +0% | — | — |

Layer ranking (by decreasing |C|):

| Component | C / Δm | first order / Δm | main role | share of this role |
|---|---|---|---|---|
| trunk.8.mlp | +3973% | +8680% | modifiés | +2553% |
| trunk.8.attn | +1979% | -3922% | modifiés | +3425% |
| trunk.10.attn | +1304% | +2410% | marqueurs | +972% |
| trunk.2.attn | -1268% | -1201% | modifiés | -794% |
| trunk.5.attn | -786% | -1369% | question | -763% |
| trunk.14.attn | +785% | +913% | marqueurs | +686% |
| trunk.3.mlp | -735% | -1270% | modifiés | -564% |
| trunk.7.mlp | +717% | +596% | modifiés | +1118% |
| trunk.0.mlp | -706% | -390% | modifiés | -741% |
| trunk.5.mlp | +674% | +2278% | modifiés | +832% |

Head ranking (by decreasing |C|):

| Component | C / Δm | first order / Δm | main role | share of this role |
|---|---|---|---|---|
| trunk.10.attn.h1 | +1013% | -398% | marqueurs | +878% |
| trunk.5.attn.h11 | -962% | -1050% | question | -498% |
| trunk.5.attn.h2 | +747% | +540% | modifiés | +469% |
| trunk.8.attn.h7 | +594% | -882% | modifiés | +896% |
| trunk.10.attn.h11 | -591% | -844% | marqueurs | -382% |
| trunk.10.attn.h7 | +586% | +210% | marqueurs | +412% |
| trunk.8.attn.h6 | +561% | +76% | modifiés | +250% |
| trunk.12.attn.h13 | +467% | -48% | marqueurs | +326% |
| trunk.8.attn.h14 | -461% | -757% | question | -236% |
| trunk.2.attn.h4 | -437% | -368% | modifiés | -367% |

Candidates (|C| ≥ 10% of |Δm|): trunk.8.mlp (+3973%), trunk.8.attn (+1979%), trunk.10.attn (+1304%), trunk.2.attn (-1268%), trunk.10.attn.h1 (+1013%), trunk.5.attn.h11 (-962%), trunk.5.attn (-786%), trunk.14.attn (+785%), trunk.5.attn.h2 (+747%), trunk.3.mlp (-735%), trunk.7.mlp (+717%), trunk.0.mlp (-706%), trunk.5.mlp (+674%), trunk.8.attn.h7 (+594%), trunk.10.attn.h11 (-591%), trunk.10.attn.h7 (+586%), trunk.6.conv (+583%), trunk.13.mlp (+578%), trunk.8.attn.h6 (+561%), trunk.12.mlp (-506%), trunk.12.attn.h13 (+467%), trunk.15.conv (-466%), trunk.8.attn.h14 (-461%), trunk.9.mlp (+460%), trunk.3.conv (+458%), trunk.10.mlp (+440%), trunk.2.attn.h4 (-437%), trunk.12.attn.h12 (+431%), trunk.10.attn.h15 (+407%), trunk.12.attn.h14 (+399%), trunk.12.attn.h6 (-388%), trunk.11.conv (-339%), trunk.10.attn.h14 (-312%), trunk.2.mlp (+280%), trunk.13.conv (-260%), trunk.8.attn.h13 (+259%), trunk.14.attn.h3 (+259%), trunk.12.attn.h7 (-257%), trunk.2.attn.h7 (-257%), trunk.5.attn.h1 (-256%), trunk.9.conv (-254%), trunk.8.attn.h3 (+252%), trunk.14.attn.h9 (+247%), trunk.14.attn.h8 (-242%), trunk.8.attn.h8 (+239%), trunk.8.attn.h4 (+235%), trunk.14.mlp (+234%), trunk.5.attn.h4 (-207%), trunk.8.attn.h12 (+207%), trunk.7.conv (-204%), trunk.11.mlp (-202%), trunk.12.attn.h0 (-202%), trunk.14.attn.h10 (+200%), trunk.15.mlp (+200%), trunk.14.attn.h0 (+190%), trunk.6.mlp (-190%), trunk.14.attn.h14 (+187%), trunk.2.attn.h8 (-180%), trunk.10.attn.h3 (+178%), trunk.12.attn.h4 (-176%), trunk.8.attn.h15 (+167%), trunk.2.attn.h5 (-165%), trunk.10.attn.h0 (-155%), trunk.12.attn.h15 (-148%), trunk.14.attn.h13 (-137%), trunk.8.attn.h9 (-135%), trunk.14.attn.h5 (-135%), trunk.10.attn.h13 (+134%), trunk.8.attn.h11 (-122%), trunk.4.conv (-118%), trunk.12.attn.h5 (-109%), trunk.0.conv (-105%), trunk.8.attn.h1 (+102%), trunk.14.attn.h2 (+101%), trunk.10.attn.h12 (+100%), trunk.12.attn (+94%), trunk.8.attn.h5 (+92%), trunk.5.attn.h8 (+90%), trunk.10.attn.h8 (-87%), trunk.5.attn.h12 (-84%), trunk.5.attn.h0 (-81%), trunk.2.attn.h12 (-80%), trunk.14.attn.h7 (+79%), trunk.14.attn.h1 (+77%), head.0.attn (-76%), trunk.4.mlp (+76%), trunk.5.attn.h15 (-73%), trunk.10.attn.h5 (+72%), trunk.5.attn.h7 (+61%), trunk.2.attn.h13 (-57%), trunk.2.attn.h9 (-56%), trunk.1.conv (+53%), trunk.10.attn.h9 (+52%), trunk.12.attn.h2 (+52%), trunk.14.attn.h4 (-47%), trunk.1.mlp (+46%), trunk.10.attn.h6 (-45%), head.0.attn.h15 (-45%), head.0.mlp (+45%), trunk.12.attn.h11 (+45%), trunk.5.attn.h14 (-44%), trunk.10.attn.h10 (-39%), head.0.attn.h12 (+39%), trunk.8.attn.h2 (+39%), trunk.14.attn.h6 (-38%), trunk.5.attn.h5 (-37%), head.0.attn.h8 (-34%), trunk.2.attn.h2 (-33%), trunk.8.attn.h0 (-31%), trunk.5.attn.h13 (+29%), head.0.attn.h2 (-27%), head.1.attn (+27%), trunk.2.attn.h0 (+27%), head.1.attn.h4 (+26%), trunk.14.attn.h12 (+25%), head.1.mlp (-23%), head.0.attn.h10 (-22%), trunk.12.attn.h3 (+19%), trunk.12.attn.h8 (-19%), trunk.8.attn.h10 (-19%), trunk.10.attn.h4 (-18%), head.0.attn.h14 (-18%), trunk.2.attn.h11 (-18%), trunk.14.attn.h15 (+18%), trunk.5.attn.h9 (+17%), trunk.5.attn.h10 (+16%), trunk.2.attn.h10 (-12%), trunk.2.attn.h6 (+12%), trunk.2.attn.h3 (-11%), head.0.attn.h0 (+10%), head.0.attn.h11 (+10%)

First order, layers: sign agreement 78% over 36 significant components; Spearman 0.62; candidate recall 100%
First order, heads: sign agreement 78% over 128 significant components; Spearman 0.56; candidate recall 92%
First order summed over a cut (share of Δm): embed +1633%, trunk.final_pre +483%, head.markers +181%

## order (json, changed: contexte)

- a: contexte `{"order": "A-17", "status": "shipped"}`, question `Has the order been shipped?`; m = +9.6482
- b: contexte `{"order": "A-17", "status": "returned"}`, question `Has the order been shipped?`; m = -4.2987
- modified positions (b → a): 14: `return` → `sh`, 15: `ed` → `ipped`
- Δm = +13.9470; decision flip: yes
- N = 128 steps; completeness 1.2e-03; heads 1.1e-06; conservation 1.0e-03 (maximum gaps, as a share of |Δm|)

Flow map (share of Δm carried by each role), dominant position (position, token of a, share of Δm) and metric readout (gap m(a) - m(b) read at this state, as a share of Δm):

| Cut | modifiés | contexte | question | options | marqueurs | délimiteurs | dominant position | readout |
|---|---|---|---|---|---|---|---|---|
| trunk.0.resid_pre | +100% | -0% | +0% | -0% | +0% | +0% | 15 `ipped` +53% | +0% |
| trunk.1.resid_pre | +104% | -4% | -0% | -0% | +0% | -0% | 15 `ipped` +94% | -0% |
| trunk.2.resid_pre | +103% | -3% | -0% | -0% | -0% | -0% | 15 `ipped` +96% | +0% |
| trunk.3.resid_pre | +102% | -0% | -2% | -2% | +0% | +2% | 15 `ipped` +90% | +0% |
| trunk.4.resid_pre | +97% | +6% | -2% | -2% | +0% | +1% | 15 `ipped` +83% | -0% |
| trunk.5.resid_pre | +95% | +7% | -2% | -2% | -0% | +2% | 15 `ipped` +89% | -0% |
| trunk.6.resid_pre | +87% | +4% | +15% | +1% | -1% | -7% | 15 `ipped` +47% | +0% |
| trunk.7.resid_pre | +90% | +1% | +18% | +1% | -1% | -8% | 15 `ipped` +53% | +0% |
| trunk.8.resid_pre | +81% | +8% | +16% | +2% | -2% | -7% | 14 `sh` +47% | +0% |
| trunk.9.resid_pre | +15% | +8% | +66% | +21% | -7% | -1% | 23 `Ġshipped` +59% | +0% |
| trunk.10.resid_pre | +20% | +3% | +65% | +20% | -5% | -2% | 22 `Ġbeen` +36% | +1% |
| trunk.11.resid_pre | -1% | +2% | +9% | +49% | +48% | -7% | 38 `<|mask|>` +35% | +8% |
| trunk.12.resid_pre | -1% | +1% | +9% | +46% | +52% | -7% | 38 `<|mask|>` +36% | +13% |
| trunk.13.resid_pre | +1% | -0% | +19% | +13% | +72% | -4% | 38 `<|mask|>` +45% | +24% |
| trunk.14.resid_pre | +1% | -0% | +18% | +11% | +77% | -7% | 38 `<|mask|>` +52% | +32% |
| trunk.15.resid_pre | +0% | -1% | -1% | +8% | +95% | -2% | 38 `<|mask|>` +75% | +46% |
| trunk.final_pre | +0% | -1% | -1% | -1% | +102% | -1% | 38 `<|mask|>` +75% | +100% |
| head.0.resid_pre | +0% | -1% | -1% | -1% | +102% | -1% | 38 `<|mask|>` +75% | — |
| head.0.resid_mid | +0% | -0% | -1% | +0% | +101% | -1% | 38 `<|mask|>` +73% | — |
| head.1.resid_pre | +0% | -0% | -1% | +0% | +101% | -1% | 38 `<|mask|>` +73% | — |
| head.1.resid_mid | +0% | +0% | +0% | +0% | +100% | +0% | 38 `<|mask|>` +72% | — |
| head.1.resid_post | +0% | +0% | +0% | +0% | +100% | +0% | 38 `<|mask|>` +72% | — |
| head.markers | +0% | +0% | +0% | +0% | +100% | +0% | — | — |

Layer ranking (by decreasing |C|):

| Component | C / Δm | first order / Δm | main role | share of this role |
|---|---|---|---|---|
| trunk.4.mlp | +94% | -8% | modifiés | +83% |
| head.0.mlp | +89% | +42% | marqueurs | +90% |
| trunk.10.attn | +87% | +59% | marqueurs | +49% |
| trunk.7.mlp | +79% | +20% | modifiés | +73% |
| trunk.0.mlp | +67% | +2% | modifiés | +72% |
| trunk.5.attn | +66% | -29% | modifiés | +56% |
| trunk.10.mlp | +59% | +12% | options | +34% |
| trunk.0.conv | +55% | -14% | modifiés | +59% |
| trunk.8.attn | +53% | +80% | question | +50% |
| trunk.15.mlp | +48% | +0% | marqueurs | +50% |

Head ranking (by decreasing |C|):

| Component | C / Δm | first order / Δm | main role | share of this role |
|---|---|---|---|---|
| trunk.8.attn.h12 | +34% | +22% | modifiés | +15% |
| trunk.8.attn.h7 | +31% | +29% | question | +25% |
| trunk.10.attn.h6 | +30% | +12% | marqueurs | +20% |
| trunk.8.attn.h13 | +30% | +32% | question | +16% |
| trunk.10.attn.h3 | +30% | +2% | marqueurs | +22% |
| trunk.12.attn.h13 | +25% | +18% | marqueurs | +18% |
| trunk.5.attn.h15 | +25% | -5% | modifiés | +26% |
| trunk.8.attn.h3 | -21% | -4% | question | -14% |
| trunk.12.attn.h12 | +20% | +19% | marqueurs | +18% |
| trunk.12.attn.h6 | -20% | -6% | marqueurs | -18% |

Candidates (|C| ≥ 10% of |Δm|): trunk.4.mlp (+94%), head.0.mlp (+89%), trunk.10.attn (+87%), trunk.7.mlp (+79%), trunk.0.mlp (+67%), trunk.5.attn (+66%), trunk.10.mlp (+59%), trunk.0.conv (+55%), trunk.8.attn (+53%), trunk.15.mlp (+48%), trunk.3.mlp (+47%), trunk.4.conv (+47%), trunk.14.mlp (+42%), trunk.11.mlp (+40%), trunk.9.mlp (+39%), trunk.12.attn (+34%), trunk.8.attn.h12 (+34%), head.1.mlp (+33%), trunk.14.attn (+31%), trunk.8.attn.h7 (+31%), trunk.10.attn.h6 (+30%), trunk.8.attn.h13 (+30%), trunk.10.attn.h3 (+30%), trunk.7.conv (+28%), trunk.1.mlp (+28%), trunk.12.attn.h13 (+25%), trunk.5.attn.h15 (+25%), trunk.6.conv (+24%), trunk.2.mlp (+24%), trunk.12.mlp (+23%), trunk.8.attn.h3 (-21%), trunk.12.attn.h12 (+20%), trunk.12.attn.h6 (-20%), trunk.3.conv (+18%), trunk.1.conv (+15%), trunk.10.attn.h11 (+15%), trunk.8.attn.h6 (+14%), trunk.11.conv (+13%), trunk.5.mlp (+13%), trunk.8.attn.h5 (-13%), trunk.9.conv (+11%), trunk.10.attn.h1 (+11%), trunk.2.attn.h3 (+11%), trunk.5.attn.h4 (+10%), trunk.8.attn.h4 (-10%), trunk.5.attn.h13 (+10%)

First order, layers: sign agreement 64% over 36 significant components; Spearman 0.43; candidate recall 79%
First order, heads: sign agreement 61% over 127 significant components; Spearman 0.23; candidate recall 61%
First order summed over a cut (share of Δm): embed +32%, trunk.final_pre +2%, head.markers +48%

## city (text, changed: contexte)

- a: contexte `"Lena lives in Paris."`, question `Does Lena live in Paris?`; m = +10.6537
- b: contexte `"Lena lives in Rome."`, question `Does Lena live in Paris?`; m = +0.1306
- modified positions (b → a): 6: `ĠRome` → `ĠParis`
- Δm = +10.5231; decision flip: no
- N = 128 steps; completeness 7.1e-04; heads 2.4e-07; conservation 4.2e-04 (maximum gaps, as a share of |Δm|)

Flow map (share of Δm carried by each role), dominant position (position, token of a, share of Δm) and metric readout (gap m(a) - m(b) read at this state, as a share of Δm):

| Cut | modifiés | contexte | question | options | marqueurs | délimiteurs | dominant position | readout |
|---|---|---|---|---|---|---|---|---|
| trunk.0.resid_pre | +100% | -0% | -0% | +0% | -0% | +0% | 6 `ĠParis` +100% | +0% |
| trunk.1.resid_pre | +101% | -1% | -0% | -0% | +0% | -0% | 6 `ĠParis` +101% | -0% |
| trunk.2.resid_pre | +101% | -1% | +0% | -0% | +0% | -0% | 6 `ĠParis` +101% | -0% |
| trunk.3.resid_pre | +61% | +1% | +39% | -0% | -0% | +0% | 6 `ĠParis` +61% | +0% |
| trunk.4.resid_pre | +62% | -1% | +39% | -0% | -0% | -0% | 6 `ĠParis` +62% | +0% |
| trunk.5.resid_pre | +60% | +2% | +39% | -0% | -0% | -1% | 6 `ĠParis` +60% | +0% |
| trunk.6.resid_pre | +23% | +3% | +75% | +1% | +0% | -2% | 14 `ĠParis` +74% | -0% |
| trunk.7.resid_pre | +30% | -4% | +75% | +1% | -0% | -1% | 14 `ĠParis` +74% | +0% |
| trunk.8.resid_pre | +22% | +3% | +75% | +1% | -0% | -0% | 14 `ĠParis` +72% | -0% |
| trunk.9.resid_pre | +12% | +4% | +73% | +8% | +1% | +2% | 14 `ĠParis` +66% | +1% |
| trunk.10.resid_pre | +12% | +4% | +73% | +7% | +2% | +1% | 14 `ĠParis` +50% | -0% |
| trunk.11.resid_pre | -1% | +1% | +34% | +22% | +41% | +3% | 29 `<|mask|>` +39% | +7% |
| trunk.12.resid_pre | -1% | +1% | +35% | +20% | +44% | +0% | 29 `<|mask|>` +44% | +9% |
| trunk.13.resid_pre | -3% | +2% | +33% | +2% | +65% | +2% | 29 `<|mask|>` +54% | +22% |
| trunk.14.resid_pre | -3% | +2% | +33% | -0% | +69% | +0% | 29 `<|mask|>` +58% | +30% |
| trunk.15.resid_pre | -0% | +0% | -1% | +1% | +99% | +2% | 29 `<|mask|>` +87% | +51% |
| trunk.final_pre | -0% | +0% | -1% | +1% | +101% | +0% | 29 `<|mask|>` +88% | +100% |
| head.0.resid_pre | -0% | +0% | -1% | +1% | +101% | +0% | 29 `<|mask|>` +88% | — |
| head.0.resid_mid | +0% | -0% | -0% | +0% | +100% | -0% | 29 `<|mask|>` +85% | — |
| head.1.resid_pre | +0% | -0% | -0% | +0% | +100% | -0% | 29 `<|mask|>` +85% | — |
| head.1.resid_mid | +0% | +0% | +0% | +0% | +100% | +0% | 29 `<|mask|>` +85% | — |
| head.1.resid_post | +0% | +0% | +0% | +0% | +100% | +0% | 29 `<|mask|>` +85% | — |
| head.markers | +0% | +0% | +0% | +0% | +100% | +0% | — | — |

Layer ranking (by decreasing |C|):

| Component | C / Δm | first order / Δm | main role | share of this role |
|---|---|---|---|---|
| trunk.10.attn | +97% | +37% | marqueurs | +41% |
| head.0.mlp | +88% | +74% | marqueurs | +88% |
| trunk.15.mlp | +70% | +25% | marqueurs | +69% |
| trunk.9.mlp | +68% | +19% | question | +46% |
| trunk.0.mlp | +67% | +3% | modifiés | +66% |
| trunk.14.mlp | +50% | +32% | marqueurs | +50% |
| trunk.14.attn | +47% | +27% | marqueurs | +46% |
| trunk.4.mlp | +47% | +19% | modifiés | +35% |
| trunk.10.mlp | +45% | +21% | marqueurs | +25% |
| trunk.2.attn | +42% | +8% | question | +39% |

Head ranking (by decreasing |C|):

| Component | C / Δm | first order / Δm | main role | share of this role |
|---|---|---|---|---|
| trunk.10.attn.h6 | +52% | +17% | marqueurs | +24% |
| trunk.2.attn.h8 | +29% | +2% | question | +28% |
| trunk.5.attn.h2 | +25% | +6% | question | +18% |
| trunk.12.attn.h13 | +24% | +8% | question | +16% |
| trunk.10.attn.h11 | +20% | +10% | question | +9% |
| trunk.8.attn.h5 | -12% | -4% | question | -10% |
| trunk.8.attn.h12 | +12% | +2% | question | +8% |
| trunk.12.attn.h12 | +11% | +6% | marqueurs | +8% |
| trunk.12.attn.h6 | -9% | -8% | marqueurs | -5% |
| trunk.10.attn.h8 | +9% | +5% | marqueurs | +6% |

Candidates (|C| ≥ 10% of |Δm|): trunk.10.attn (+97%), head.0.mlp (+88%), trunk.15.mlp (+70%), trunk.9.mlp (+68%), trunk.0.mlp (+67%), trunk.10.attn.h6 (+52%), trunk.14.mlp (+50%), trunk.14.attn (+47%), trunk.4.mlp (+47%), trunk.10.mlp (+45%), trunk.2.attn (+42%), trunk.5.attn (+38%), trunk.2.mlp (+32%), trunk.9.conv (+32%), trunk.12.attn (+31%), trunk.1.mlp (+30%), trunk.2.attn.h8 (+29%), trunk.5.mlp (+29%), head.1.mlp (+27%), trunk.12.mlp (+26%), trunk.5.attn.h2 (+25%), trunk.11.conv (+25%), trunk.12.attn.h13 (+24%), trunk.13.mlp (+21%), trunk.10.attn.h11 (+20%), trunk.3.conv (+16%), trunk.7.conv (+15%), trunk.11.mlp (+13%), trunk.8.attn.h5 (-12%), trunk.8.attn.h12 (+12%), trunk.3.mlp (+11%), trunk.7.mlp (+11%), trunk.12.attn.h12 (+11%)

First order, layers: sign agreement 83% over 36 significant components; Spearman 0.60; candidate recall 80%
First order, heads: sign agreement 78% over 126 significant components; Spearman 0.61; candidate recall 62%
First order summed over a cut (share of Δm): embed +7%, trunk.final_pre +30%, head.markers +109%

## basket (text, changed: contexte)

- a: contexte `"There are no apples in the basket."`, question `Is the basket empty?`; m = -0.0344
- b: contexte `"There are three apples in the basket."`, question `Is the basket empty?`; m = +0.4172
- modified positions (b → a): 4: `Ġthree` → `Ġno`
- Δm = -0.4516; decision flip: yes
- N = 1024 steps; completeness 5.2e-03; heads 5.4e-06; conservation 3.2e-03 (maximum gaps, as a share of |Δm|)

Flow map (share of Δm carried by each role), dominant position (position, token of a, share of Δm) and metric readout (gap m(a) - m(b) read at this state, as a share of Δm):

| Cut | modifiés | contexte | question | options | marqueurs | délimiteurs | dominant position | readout |
|---|---|---|---|---|---|---|---|---|
| trunk.0.resid_pre | +100% | +0% | +0% | -0% | +0% | -0% | 4 `Ġno` +100% | -0% |
| trunk.1.resid_pre | -92% | +192% | +0% | +0% | +0% | -0% | 5 `Ġapples` +209% | -0% |
| trunk.2.resid_pre | -82% | +182% | +0% | +0% | +0% | +0% | 5 `Ġapples` +173% | +0% |
| trunk.3.resid_pre | +27% | +90% | +15% | -17% | +2% | -17% | 5 `Ġapples` +134% | -1% |
| trunk.4.resid_pre | +77% | +73% | +19% | -16% | +2% | -54% | 4 `Ġno` +77% | +1% |
| trunk.5.resid_pre | +56% | +86% | +16% | -15% | +0% | -42% | 5 `Ġapples` +150% | +1% |
| trunk.6.resid_pre | +223% | -44% | -100% | +77% | +3% | -59% | 4 `Ġno` +223% | +2% |
| trunk.7.resid_pre | +235% | -67% | -100% | +79% | +7% | -53% | 4 `Ġno` +235% | +4% |
| trunk.8.resid_pre | +351% | -173% | -111% | +77% | +15% | -59% | 4 `Ġno` +351% | +2% |
| trunk.9.resid_pre | +579% | -46% | -784% | +352% | +53% | -54% | 14 `Ġempty` -801% | +6% |
| trunk.10.resid_pre | +582% | -63% | -797% | +339% | +60% | -21% | 14 `Ġempty` -769% | +23% |
| trunk.11.resid_pre | +179% | -81% | -3% | -302% | +459% | -151% | 30 `Ġtrue` -494% | +91% |
| trunk.12.resid_pre | +174% | -59% | -4% | -49% | +215% | -177% | 17 `<|mask|>` +428% | +98% |
| trunk.13.resid_pre | +22% | -40% | +59% | -23% | +228% | -145% | 17 `<|mask|>` +541% | +112% |
| trunk.14.resid_pre | +11% | -38% | +49% | +55% | +134% | -110% | 17 `<|mask|>` +562% | +230% |
| trunk.15.resid_pre | -0% | -8% | +8% | -49% | +142% | +7% | 17 `<|mask|>` +742% | -46% |
| trunk.final_pre | +0% | -8% | +8% | +9% | +78% | +12% | 17 `<|mask|>` +729% | +100% |
| head.0.resid_pre | +0% | -8% | +8% | +9% | +78% | +12% | 17 `<|mask|>` +729% | — |
| head.0.resid_mid | -1% | -5% | -0% | +5% | +101% | -0% | 17 `<|mask|>` +691% | — |
| head.1.resid_pre | -1% | -5% | -0% | +5% | +100% | -0% | 17 `<|mask|>` +691% | — |
| head.1.resid_mid | -0% | -0% | -0% | -0% | +100% | -0% | 17 `<|mask|>` +687% | — |
| head.1.resid_post | -0% | -0% | -0% | -0% | +100% | -0% | 17 `<|mask|>` +687% | — |
| head.markers | +0% | +0% | +0% | +0% | +100% | +0% | — | — |

Layer ranking (by decreasing |C|):

| Component | C / Δm | first order / Δm | main role | share of this role |
|---|---|---|---|---|
| trunk.9.mlp | +1657% | +750% | modifiés | +1205% |
| trunk.9.conv | +1284% | +576% | modifiés | +816% |
| trunk.7.mlp | +1089% | +178% | modifiés | +1023% |
| trunk.6.mlp | -718% | -121% | modifiés | -645% |
| trunk.8.mlp | -706% | +1072% | modifiés | -1353% |
| trunk.11.conv | -559% | +100% | marqueurs | -286% |
| trunk.4.conv | -324% | -8% | modifiés | -307% |
| trunk.3.mlp | +316% | -220% | contexte | +187% |
| trunk.8.attn | +271% | +980% | question | -388% |
| trunk.10.mlp | -239% | +693% | options | -343% |

Head ranking (by decreasing |C|):

| Component | C / Δm | first order / Δm | main role | share of this role |
|---|---|---|---|---|
| trunk.8.attn.h7 | +962% | +240% | question | +551% |
| trunk.8.attn.h4 | -555% | -98% | question | -341% |
| trunk.8.attn.h10 | +354% | +184% | modifiés | +450% |
| trunk.10.attn.h8 | +306% | +55% | options | +187% |
| trunk.8.attn.h13 | -285% | -134% | question | -304% |
| trunk.8.attn.h6 | -275% | +414% | question | -314% |
| trunk.10.attn.h3 | -269% | +39% | options | -161% |
| trunk.8.attn.h5 | -252% | -124% | modifiés | -315% |
| trunk.8.attn.h11 | -230% | +140% | modifiés | -187% |
| trunk.12.attn.h6 | +214% | -17% | marqueurs | +95% |

Candidates (|C| ≥ 10% of |Δm|): trunk.9.mlp (+1657%), trunk.9.conv (+1284%), trunk.7.mlp (+1089%), trunk.8.attn.h7 (+962%), trunk.6.mlp (-718%), trunk.8.mlp (-706%), trunk.11.conv (-559%), trunk.8.attn.h4 (-555%), trunk.8.attn.h10 (+354%), trunk.4.conv (-324%), trunk.3.mlp (+316%), trunk.10.attn.h8 (+306%), trunk.8.attn.h13 (-285%), trunk.8.attn.h6 (-275%), trunk.8.attn (+271%), trunk.10.attn.h3 (-269%), trunk.8.attn.h5 (-252%), trunk.10.mlp (-239%), trunk.4.mlp (-235%), trunk.8.attn.h11 (-230%), trunk.12.attn.h6 (+214%), trunk.10.attn (+201%), trunk.0.conv (+200%), trunk.10.attn.h1 (+193%), trunk.7.conv (+191%), trunk.15.conv (-177%), trunk.0.mlp (+175%), trunk.5.attn.h3 (+173%), trunk.5.attn.h2 (+170%), trunk.6.conv (-167%), trunk.14.attn.h15 (-167%), trunk.10.attn.h10 (-165%), trunk.5.mlp (+165%), trunk.12.attn (+163%), trunk.5.attn.h7 (-157%), trunk.5.attn.h11 (-157%), trunk.15.mlp (+156%), trunk.8.attn.h12 (+155%), trunk.8.attn.h15 (+132%), trunk.5.attn.h8 (-118%), trunk.5.attn.h15 (+111%), head.0.mlp (+109%), trunk.5.attn.h10 (-97%), trunk.1.mlp (-87%), trunk.14.attn.h8 (-86%), trunk.13.conv (-86%), trunk.5.attn.h5 (+84%), trunk.10.attn.h5 (-76%), trunk.10.attn.h9 (+75%), trunk.2.attn (+74%), trunk.8.attn.h3 (+73%), trunk.14.attn (-71%), trunk.14.attn.h1 (+71%), trunk.2.attn.h8 (+69%), trunk.8.attn.h14 (+69%), trunk.10.attn.h2 (+68%), trunk.2.attn.h14 (+65%), trunk.12.attn.h7 (+65%), trunk.2.mlp (+65%), trunk.5.attn.h4 (-64%), trunk.2.attn.h12 (-60%), trunk.2.attn.h9 (-60%), trunk.10.attn.h0 (+59%), trunk.10.attn.h6 (+56%), trunk.12.mlp (+54%), trunk.11.mlp (-49%), trunk.14.attn.h9 (+49%), trunk.14.attn.h0 (-48%), trunk.10.attn.h14 (-47%), trunk.14.attn.h12 (+43%), trunk.14.attn.h4 (-43%), trunk.8.attn.h9 (+43%), trunk.5.attn.h12 (+42%), trunk.2.attn.h2 (-41%), trunk.5.attn.h6 (+40%), trunk.14.attn.h3 (+40%), trunk.5.attn.h14 (-39%), trunk.12.attn.h1 (-36%), trunk.2.attn.h7 (+35%), trunk.10.attn.h12 (-34%), trunk.12.attn.h2 (-33%), trunk.8.attn.h8 (+33%), trunk.12.attn.h5 (-33%), trunk.2.attn.h15 (+33%), trunk.5.attn.h1 (-32%), trunk.12.attn.h0 (-32%), head.1.mlp (+31%), trunk.14.mlp (-30%), trunk.8.attn.h2 (+28%), trunk.14.attn.h13 (+28%), trunk.10.attn.h7 (+27%), trunk.12.attn.h10 (+27%), trunk.5.attn (-27%), trunk.2.attn.h11 (+26%), trunk.2.attn.h3 (+26%), trunk.10.attn.h11 (+26%), trunk.12.attn.h12 (-26%), trunk.14.attn.h6 (+26%), trunk.12.attn.h3 (+23%), trunk.14.attn.h14 (+23%), trunk.2.attn.h0 (-22%), trunk.5.attn.h0 (+21%), trunk.12.attn.h14 (+20%), trunk.8.attn.h0 (+17%), trunk.14.attn.h5 (+17%), trunk.5.attn.h9 (-15%), trunk.14.attn.h11 (-13%), trunk.12.attn.h4 (-12%), trunk.13.mlp (+12%), trunk.5.attn.h13 (+12%), trunk.14.attn.h7 (-11%), trunk.12.attn.h9 (-11%), trunk.10.attn.h15 (-10%), trunk.10.attn.h4 (-10%)

First order, layers: sign agreement 67% over 36 significant components; Spearman 0.33; candidate recall 94%
First order, heads: sign agreement 66% over 128 significant components; Spearman 0.46; candidate recall 87%
First order summed over a cut (share of Δm): embed -266%, trunk.final_pre +602%, head.markers +437%

## ask_drink (text, changed: question)

- a: contexte `"Anna ordered tea."`, question `Did Anna order tea?`; m = +7.6720
- b: contexte `"Anna ordered tea."`, question `Did Anna order coffee?`; m = -0.7831
- modified positions (b → a): 10: `Ġcoffee` → `Ġtea`
- Δm = +8.4551; decision flip: yes
- N = 128 steps; completeness 2.3e-04; heads 2.7e-07; conservation 2.3e-04 (maximum gaps, as a share of |Δm|)

Flow map (share of Δm carried by each role), dominant position (position, token of a, share of Δm) and metric readout (gap m(a) - m(b) read at this state, as a share of Δm):

| Cut | modifiés | contexte | question | options | marqueurs | délimiteurs | dominant position | readout |
|---|---|---|---|---|---|---|---|---|
| trunk.0.resid_pre | +100% | +0% | +0% | -0% | -0% | +0% | 10 `Ġtea` +100% | +0% |
| trunk.1.resid_pre | +101% | +0% | -1% | -0% | -0% | -0% | 10 `Ġtea` +101% | -0% |
| trunk.2.resid_pre | +99% | -0% | +1% | -0% | -0% | +0% | 10 `Ġtea` +99% | +0% |
| trunk.3.resid_pre | +96% | +3% | +2% | -0% | +0% | -0% | 10 `Ġtea` +96% | +0% |
| trunk.4.resid_pre | +94% | +3% | +3% | -0% | +0% | -0% | 10 `Ġtea` +94% | -0% |
| trunk.5.resid_pre | +94% | +3% | +4% | -0% | +0% | -0% | 10 `Ġtea` +94% | +0% |
| trunk.6.resid_pre | +80% | +16% | +2% | +0% | +0% | +1% | 10 `Ġtea` +80% | -0% |
| trunk.7.resid_pre | +83% | +16% | -1% | +1% | +0% | +1% | 10 `Ġtea` +83% | -0% |
| trunk.8.resid_pre | +87% | +16% | -4% | +1% | -0% | +1% | 10 `Ġtea` +87% | -0% |
| trunk.9.resid_pre | +88% | +3% | +4% | +4% | +1% | +0% | 10 `Ġtea` +88% | +0% |
| trunk.10.resid_pre | +70% | +3% | +22% | +5% | +0% | +0% | 10 `Ġtea` +70% | +0% |
| trunk.11.resid_pre | +1% | +2% | +29% | +31% | +28% | +10% | 26 `Ġtrue` +27% | +5% |
| trunk.12.resid_pre | +2% | +2% | +28% | +22% | +42% | +4% | 25 `<|mask|>` +40% | +13% |
| trunk.13.resid_pre | -1% | +2% | +20% | +9% | +70% | +0% | 25 `<|mask|>` +53% | +28% |
| trunk.14.resid_pre | -1% | +2% | +19% | +7% | +72% | -0% | 25 `<|mask|>` +54% | +41% |
| trunk.15.resid_pre | -0% | -0% | -1% | +4% | +100% | -3% | 25 `<|mask|>` +95% | +56% |
| trunk.final_pre | -0% | -0% | -1% | +1% | +102% | -1% | 25 `<|mask|>` +97% | +100% |
| head.0.resid_pre | -0% | -0% | -1% | +1% | +102% | -1% | 25 `<|mask|>` +97% | — |
| head.0.resid_mid | +0% | -0% | -0% | -0% | +101% | -0% | 25 `<|mask|>` +91% | — |
| head.1.resid_pre | +0% | -0% | -0% | -0% | +101% | -0% | 25 `<|mask|>` +91% | — |
| head.1.resid_mid | +0% | +0% | +0% | +0% | +100% | +0% | 25 `<|mask|>` +90% | — |
| head.1.resid_post | +0% | +0% | +0% | +0% | +100% | +0% | 25 `<|mask|>` +90% | — |
| head.markers | +0% | +0% | +0% | +0% | +100% | +0% | — | — |

Layer ranking (by decreasing |C|):

| Component | C / Δm | first order / Δm | main role | share of this role |
|---|---|---|---|---|
| trunk.10.attn | +100% | +62% | options | +31% |
| head.0.mlp | +86% | +66% | marqueurs | +87% |
| trunk.15.mlp | +71% | +28% | marqueurs | +72% |
| trunk.0.mlp | +63% | +16% | modifiés | +68% |
| trunk.4.mlp | +61% | +10% | modifiés | +56% |
| trunk.9.mlp | +54% | +50% | modifiés | +40% |
| trunk.14.mlp | +49% | +21% | marqueurs | +49% |
| trunk.9.conv | +46% | +35% | modifiés | +34% |
| trunk.7.mlp | +45% | -8% | modifiés | +38% |
| trunk.10.mlp | +43% | +26% | question | +14% |

Head ranking (by decreasing |C|):

| Component | C / Δm | first order / Δm | main role | share of this role |
|---|---|---|---|---|
| trunk.10.attn.h6 | +53% | +26% | marqueurs | +23% |
| trunk.5.attn.h2 | +39% | +10% | modifiés | +24% |
| trunk.10.attn.h11 | +32% | +22% | question | +13% |
| trunk.2.attn.h8 | +31% | +2% | modifiés | +32% |
| trunk.8.attn.h12 | +19% | +20% | modifiés | +21% |
| trunk.10.attn.h3 | +12% | +11% | marqueurs | +6% |
| trunk.12.attn.h12 | +11% | -2% | marqueurs | +10% |
| trunk.8.attn.h4 | -10% | -2% | modifiés | -12% |
| trunk.10.attn.h2 | +10% | +5% | marqueurs | +5% |
| trunk.8.attn.h11 | +9% | +9% | modifiés | +8% |

Candidates (|C| ≥ 10% of |Δm|): trunk.10.attn (+100%), head.0.mlp (+86%), trunk.15.mlp (+71%), trunk.0.mlp (+63%), trunk.4.mlp (+61%), trunk.9.mlp (+54%), trunk.10.attn.h6 (+53%), trunk.14.mlp (+49%), trunk.9.conv (+46%), trunk.7.mlp (+45%), trunk.10.mlp (+43%), trunk.5.attn.h2 (+39%), trunk.2.attn (+39%), trunk.14.attn (+36%), trunk.12.attn (+33%), trunk.10.attn.h11 (+32%), trunk.2.attn.h8 (+31%), trunk.6.mlp (+31%), head.1.mlp (+29%), trunk.5.attn (+28%), trunk.2.mlp (+26%), trunk.6.conv (+19%), trunk.8.attn.h12 (+19%), trunk.11.mlp (+17%), trunk.3.mlp (+16%), trunk.5.mlp (+15%), trunk.1.mlp (+14%), trunk.12.mlp (+13%), trunk.8.mlp (+13%), trunk.8.attn (+12%), trunk.10.attn.h3 (+12%), trunk.3.conv (+12%), trunk.13.mlp (+11%), trunk.7.conv (+11%), trunk.12.attn.h12 (+11%), trunk.8.attn.h4 (-10%)

First order, layers: sign agreement 83% over 36 significant components; Spearman 0.61; candidate recall 86%
First order, heads: sign agreement 66% over 124 significant components; Spearman 0.47; candidate recall 62%
First order summed over a cut (share of Δm): embed +16%, trunk.final_pre +30%, head.markers +100%

## ask_day (text, changed: question)

- a: contexte `"The meeting was moved to Friday."`, question `Is the meeting on Friday?`; m = +3.9523
- b: contexte `"The meeting was moved to Friday."`, question `Is the meeting on Monday?`; m = -0.5041
- modified positions (b → a): 14: `ĠMonday` → `ĠFriday`
- Δm = +4.4563; decision flip: yes
- N = 128 steps; completeness 4.9e-04; heads 1.2e-06; conservation 2.8e-04 (maximum gaps, as a share of |Δm|)

Flow map (share of Δm carried by each role), dominant position (position, token of a, share of Δm) and metric readout (gap m(a) - m(b) read at this state, as a share of Δm):

| Cut | modifiés | contexte | question | options | marqueurs | délimiteurs | dominant position | readout |
|---|---|---|---|---|---|---|---|---|
| trunk.0.resid_pre | +100% | -0% | -0% | -0% | +0% | +0% | 14 `ĠFriday` +100% | +0% |
| trunk.1.resid_pre | +99% | +0% | +1% | -0% | +0% | -0% | 14 `ĠFriday` +99% | +0% |
| trunk.2.resid_pre | +97% | -0% | +3% | -0% | +0% | +0% | 14 `ĠFriday` +97% | +0% |
| trunk.3.resid_pre | +93% | +7% | -1% | +0% | -0% | +1% | 14 `ĠFriday` +93% | -0% |
| trunk.4.resid_pre | +93% | +7% | -0% | +0% | -0% | +1% | 14 `ĠFriday` +93% | -0% |
| trunk.5.resid_pre | +86% | +7% | +6% | -0% | +0% | +1% | 14 `ĠFriday` +86% | +0% |
| trunk.6.resid_pre | +58% | +41% | -5% | +2% | +1% | +2% | 14 `ĠFriday` +58% | -0% |
| trunk.7.resid_pre | +55% | +41% | -1% | +3% | +1% | +2% | 14 `ĠFriday` +55% | +0% |
| trunk.8.resid_pre | +44% | +41% | +10% | +2% | +1% | +2% | 14 `ĠFriday` +44% | -0% |
| trunk.9.resid_pre | +71% | +24% | -22% | +15% | +5% | +5% | 14 `ĠFriday` +71% | +0% |
| trunk.10.resid_pre | +55% | +23% | -3% | +11% | +8% | +6% | 14 `ĠFriday` +55% | +1% |
| trunk.11.resid_pre | -5% | +4% | +19% | +35% | +35% | +13% | 30 `Ġtrue` +27% | +9% |
| trunk.12.resid_pre | -7% | +5% | +20% | +25% | +45% | +13% | 29 `<|mask|>` +23% | +23% |
| trunk.13.resid_pre | -5% | +3% | +12% | -8% | +84% | +15% | 29 `<|mask|>` +61% | +40% |
| trunk.14.resid_pre | -5% | +3% | +10% | -3% | +81% | +15% | 29 `<|mask|>` +58% | +46% |
| trunk.15.resid_pre | -2% | +1% | -1% | -6% | +106% | +2% | 29 `<|mask|>` +75% | +70% |
| trunk.final_pre | -2% | +1% | -1% | -1% | +100% | +3% | 29 `<|mask|>` +70% | +100% |
| head.0.resid_pre | -2% | +1% | -1% | -1% | +100% | +3% | 29 `<|mask|>` +70% | — |
| head.0.resid_mid | -1% | -0% | +0% | -2% | +101% | +2% | 29 `<|mask|>` +70% | — |
| head.1.resid_pre | -1% | -0% | +0% | -2% | +101% | +2% | 29 `<|mask|>` +70% | — |
| head.1.resid_mid | +0% | +0% | +0% | +0% | +100% | +0% | 29 `<|mask|>` +68% | — |
| head.1.resid_post | +0% | +0% | +0% | +0% | +100% | +0% | 29 `<|mask|>` +68% | — |
| head.markers | +0% | +0% | +0% | +0% | +100% | +0% | — | — |

Layer ranking (by decreasing |C|):

| Component | C / Δm | first order / Δm | main role | share of this role |
|---|---|---|---|---|
| trunk.10.attn | +123% | +49% | options | +38% |
| trunk.8.mlp | -121% | -189% | question | -85% |
| head.0.mlp | +88% | +78% | marqueurs | +90% |
| trunk.0.mlp | +77% | -1% | modifiés | +77% |
| trunk.9.mlp | +68% | +45% | modifiés | +58% |
| trunk.10.mlp | +60% | +63% | options | +32% |
| trunk.4.mlp | +54% | +31% | modifiés | +43% |
| trunk.2.attn | +52% | +12% | modifiés | +47% |
| trunk.15.mlp | +45% | +24% | marqueurs | +44% |
| trunk.12.attn | +43% | +7% | marqueurs | +30% |

Head ranking (by decreasing |C|):

| Component | C / Δm | first order / Δm | main role | share of this role |
|---|---|---|---|---|
| trunk.10.attn.h6 | +61% | +88% | marqueurs | +24% |
| trunk.10.attn.h11 | +50% | +30% | question | +18% |
| trunk.2.attn.h8 | +37% | +6% | modifiés | +37% |
| trunk.8.attn.h12 | +30% | +25% | question | +16% |
| trunk.8.attn.h11 | -27% | -40% | question | -21% |
| trunk.12.attn.h12 | +23% | +17% | marqueurs | +25% |
| trunk.10.attn.h15 | -22% | -29% | marqueurs | -9% |
| trunk.8.attn.h6 | +22% | +39% | options | +12% |
| trunk.14.attn.h10 | +18% | +18% | marqueurs | +18% |
| trunk.5.attn.h2 | +17% | -12% | contexte | +18% |

Candidates (|C| ≥ 10% of |Δm|): trunk.10.attn (+123%), trunk.8.mlp (-121%), head.0.mlp (+88%), trunk.0.mlp (+77%), trunk.9.mlp (+68%), trunk.10.attn.h6 (+61%), trunk.10.mlp (+60%), trunk.4.mlp (+54%), trunk.2.attn (+52%), trunk.10.attn.h11 (+50%), trunk.15.mlp (+45%), trunk.12.attn (+43%), trunk.2.attn.h8 (+37%), trunk.14.mlp (+36%), trunk.14.attn (+35%), trunk.2.mlp (+34%), trunk.11.mlp (+32%), trunk.8.attn.h12 (+30%), trunk.6.conv (+29%), trunk.13.mlp (+28%), trunk.8.attn.h11 (-27%), trunk.5.mlp (+27%), trunk.12.mlp (+27%), trunk.6.mlp (+26%), head.1.mlp (+24%), trunk.12.attn.h12 (+23%), trunk.10.attn.h15 (-22%), trunk.8.attn.h6 (+22%), trunk.5.attn (+21%), trunk.14.attn.h10 (+18%), trunk.5.attn.h2 (+17%), trunk.10.attn.h1 (-17%), trunk.10.attn.h14 (+16%), trunk.10.attn.h3 (+14%), trunk.8.attn.h13 (+14%), trunk.7.mlp (+13%), trunk.14.attn.h14 (-13%), trunk.12.attn.h13 (+12%), trunk.7.conv (+12%), trunk.10.attn.h10 (+12%), trunk.8.attn (+10%)

First order, layers: sign agreement 67% over 36 significant components; Spearman 0.69; candidate recall 79%
First order, heads: sign agreement 76% over 128 significant components; Spearman 0.61; candidate recall 71%
First order summed over a cut (share of Δm): embed +2%, trunk.final_pre +65%, head.markers +92%

## exam (text, changed: contexte)

- a: contexte `"The student passed the exam."`, question `Did the student pass the exam?`; m = +9.5090
- b: contexte `"The student failed the exam."`, question `Did the student pass the exam?`; m = -6.1675
- modified positions (b → a): 4: `Ġfailed` → `Ġpassed`
- Δm = +15.6766; decision flip: yes
- N = 256 steps; completeness 2.7e-03; heads 3.0e-07; conservation 2.5e-03 (maximum gaps, as a share of |Δm|)

Flow map (share of Δm carried by each role), dominant position (position, token of a, share of Δm) and metric readout (gap m(a) - m(b) read at this state, as a share of Δm):

| Cut | modifiés | contexte | question | options | marqueurs | délimiteurs | dominant position | readout |
|---|---|---|---|---|---|---|---|---|
| trunk.0.resid_pre | +100% | +0% | -0% | +0% | -0% | +0% | 4 `Ġpassed` +100% | +0% |
| trunk.1.resid_pre | +102% | -2% | +0% | -0% | +0% | -0% | 4 `Ġpassed` +102% | +0% |
| trunk.2.resid_pre | +104% | -4% | +0% | +0% | +0% | +0% | 4 `Ġpassed` +104% | -0% |
| trunk.3.resid_pre | +101% | +2% | -2% | -0% | -0% | -1% | 4 `Ġpassed` +101% | +0% |
| trunk.4.resid_pre | +102% | +2% | -2% | -0% | -0% | -1% | 4 `Ġpassed` +102% | +0% |
| trunk.5.resid_pre | +101% | +2% | -2% | -0% | +0% | -1% | 4 `Ġpassed` +101% | -0% |
| trunk.6.resid_pre | +87% | +5% | +9% | +0% | +0% | -1% | 4 `Ġpassed` +87% | +0% |
| trunk.7.resid_pre | +89% | +3% | +9% | +0% | +0% | -0% | 4 `Ġpassed` +89% | +0% |
| trunk.8.resid_pre | +93% | -1% | +9% | +1% | -0% | -0% | 4 `Ġpassed` +93% | -0% |
| trunk.9.resid_pre | +1% | -1% | +84% | +13% | +3% | +1% | 12 `Ġpass` +95% | +1% |
| trunk.10.resid_pre | -0% | +0% | +83% | +10% | +6% | +1% | 12 `Ġpass` +85% | +1% |
| trunk.11.resid_pre | -0% | -1% | +3% | +46% | +49% | +4% | 29 `<|mask|>` +42% | +9% |
| trunk.12.resid_pre | -0% | -1% | +3% | +42% | +55% | +2% | 29 `<|mask|>` +49% | +13% |
| trunk.13.resid_pre | -3% | +1% | +8% | +3% | +91% | -1% | 29 `<|mask|>` +74% | +26% |
| trunk.14.resid_pre | -3% | +2% | +8% | -2% | +98% | -3% | 29 `<|mask|>` +77% | +40% |
| trunk.15.resid_pre | -0% | +0% | -1% | -1% | +103% | -1% | 29 `<|mask|>` +84% | +59% |
| trunk.final_pre | -0% | +0% | -1% | -2% | +102% | +0% | 29 `<|mask|>` +83% | +100% |
| head.0.resid_pre | -0% | +0% | -1% | -2% | +102% | +0% | 29 `<|mask|>` +83% | — |
| head.0.resid_mid | +0% | +0% | -0% | -0% | +101% | -0% | 29 `<|mask|>` +79% | — |
| head.1.resid_pre | +0% | +0% | -0% | -1% | +101% | -0% | 29 `<|mask|>` +80% | — |
| head.1.resid_mid | +0% | +0% | +0% | +0% | +100% | +0% | 29 `<|mask|>` +78% | — |
| head.1.resid_post | +0% | +0% | +0% | +0% | +100% | +0% | 29 `<|mask|>` +78% | — |
| head.markers | +0% | +0% | +0% | +0% | +100% | +0% | — | — |

Layer ranking (by decreasing |C|):

| Component | C / Δm | first order / Δm | main role | share of this role |
|---|---|---|---|---|
| trunk.10.attn | +99% | +43% | marqueurs | +47% |
| head.0.mlp | +88% | +40% | marqueurs | +89% |
| trunk.14.mlp | +61% | +20% | marqueurs | +63% |
| trunk.8.attn | +57% | +27% | question | +63% |
| trunk.15.mlp | +57% | +6% | marqueurs | +58% |
| trunk.7.mlp | +53% | -9% | modifiés | +57% |
| trunk.4.mlp | +49% | -7% | modifiés | +48% |
| trunk.14.attn | +40% | +11% | marqueurs | +40% |
| trunk.10.mlp | +39% | +6% | options | +28% |
| trunk.7.conv | +38% | -2% | modifiés | +33% |

Head ranking (by decreasing |C|):

| Component | C / Δm | first order / Δm | main role | share of this role |
|---|---|---|---|---|
| trunk.10.attn.h6 | +88% | +11% | options | +48% |
| trunk.8.attn.h4 | +38% | -8% | question | +45% |
| trunk.8.attn.h7 | +31% | +10% | question | +29% |
| trunk.10.attn.h15 | -27% | -7% | options | -15% |
| trunk.12.attn.h13 | +22% | +2% | marqueurs | +23% |
| trunk.12.attn.h12 | +22% | +7% | marqueurs | +20% |
| trunk.12.attn.h6 | -22% | -6% | marqueurs | -20% |
| trunk.10.attn.h11 | +21% | +12% | options | +9% |
| trunk.10.attn.h3 | +15% | +6% | marqueurs | +8% |
| trunk.8.attn.h12 | +14% | +7% | question | +12% |

Candidates (|C| ≥ 10% of |Δm|): trunk.10.attn (+99%), head.0.mlp (+88%), trunk.10.attn.h6 (+88%), trunk.14.mlp (+61%), trunk.8.attn (+57%), trunk.15.mlp (+57%), trunk.7.mlp (+53%), trunk.4.mlp (+49%), trunk.14.attn (+40%), trunk.10.mlp (+39%), trunk.7.conv (+38%), trunk.8.attn.h4 (+38%), trunk.1.mlp (+38%), trunk.3.mlp (+37%), trunk.9.mlp (+37%), trunk.8.attn.h7 (+31%), trunk.2.mlp (+29%), trunk.9.conv (-28%), trunk.13.mlp (+28%), trunk.10.attn.h15 (-27%), trunk.5.attn (+26%), head.1.mlp (+25%), trunk.6.conv (+24%), trunk.12.attn.h13 (+22%), trunk.12.attn.h12 (+22%), trunk.12.attn.h6 (-22%), trunk.10.attn.h11 (+21%), trunk.0.mlp (+20%), trunk.12.attn (+19%), trunk.12.mlp (+18%), trunk.10.attn.h3 (+15%), trunk.8.attn.h12 (+14%), trunk.4.conv (+14%), trunk.6.mlp (+14%), trunk.8.attn.h13 (-12%), trunk.10.attn.h0 (-12%), trunk.14.attn.h6 (+10%)

First order, layers: sign agreement 56% over 36 significant components; Spearman 0.31; candidate recall 83%
First order, heads: sign agreement 67% over 127 significant components; Spearman 0.45; candidate recall 77%
First order summed over a cut (share of Δm): embed -11%, trunk.final_pre +17%, head.markers +46%

## subscribed (json, changed: contexte)

- a: contexte `{"user": "u-31", "subscribed": true}`, question `Is the user subscribed?`; m = +0.0581
- b: contexte `{"user": "u-31", "subscribed": false}`, question `Is the user subscribed?`; m = -4.4826
- modified positions (b → a): 15: `Ġfalse` → `Ġtrue`
- Δm = +4.5406; decision flip: yes
- N = 128 steps; completeness 3.7e-03; heads 1.7e-06; conservation 1.6e-03 (maximum gaps, as a share of |Δm|)

Flow map (share of Δm carried by each role), dominant position (position, token of a, share of Δm) and metric readout (gap m(a) - m(b) read at this state, as a share of Δm):

| Cut | modifiés | contexte | question | options | marqueurs | délimiteurs | dominant position | readout |
|---|---|---|---|---|---|---|---|---|
| trunk.0.resid_pre | +100% | -0% | +0% | +0% | -0% | -0% | 15 `Ġtrue` +100% | +0% |
| trunk.1.resid_pre | +102% | -2% | -0% | -0% | +0% | -0% | 15 `Ġtrue` +102% | -0% |
| trunk.2.resid_pre | +91% | +12% | -0% | +0% | -0% | -3% | 15 `Ġtrue` +91% | -0% |
| trunk.3.resid_pre | +96% | -1% | +2% | +7% | -0% | -4% | 15 `Ġtrue` +96% | -0% |
| trunk.4.resid_pre | +102% | -11% | +1% | +7% | -0% | +0% | 15 `Ġtrue` +102% | -1% |
| trunk.5.resid_pre | +95% | -2% | +1% | +6% | +2% | -2% | 15 `Ġtrue` +95% | -1% |
| trunk.6.resid_pre | +46% | +53% | -3% | +1% | +2% | +1% | 15 `Ġtrue` +46% | -1% |
| trunk.7.resid_pre | +63% | +37% | -4% | +3% | -1% | +1% | 15 `Ġtrue` +63% | -0% |
| trunk.8.resid_pre | +75% | +27% | -3% | +5% | -3% | -1% | 15 `Ġtrue` +75% | -1% |
| trunk.9.resid_pre | +1% | -1% | +45% | +70% | -14% | -3% | 26 `Ġfalse` +54% | +1% |
| trunk.10.resid_pre | +5% | -5% | +44% | +65% | -10% | +1% | 21 `Ġsubsc` +63% | +4% |
| trunk.11.resid_pre | -28% | -1% | -39% | +80% | +70% | +18% | 25 `<|mask|>` +45% | +20% |
| trunk.12.resid_pre | -25% | -3% | -34% | +57% | +90% | +15% | 25 `<|mask|>` +53% | +25% |
| trunk.13.resid_pre | -23% | +1% | -9% | +52% | +82% | -4% | 37 `<|mask|>` +41% | +31% |
| trunk.14.resid_pre | -22% | -0% | -11% | +50% | +86% | -4% | 37 `<|mask|>` +47% | +40% |
| trunk.15.resid_pre | -1% | +3% | -0% | +41% | +64% | -8% | 25 `<|mask|>` +37% | +45% |
| trunk.final_pre | -1% | +3% | +0% | +14% | +85% | -2% | 25 `<|mask|>` +48% | +100% |
| head.0.resid_pre | -1% | +3% | +0% | +14% | +85% | -2% | 25 `<|mask|>` +49% | — |
| head.0.resid_mid | -0% | -1% | -1% | +1% | +102% | -0% | 37 `<|mask|>` +51% | — |
| head.1.resid_pre | -0% | -1% | -1% | +1% | +102% | -0% | 37 `<|mask|>` +51% | — |
| head.1.resid_mid | +0% | +0% | +0% | +0% | +100% | +0% | 25 `<|mask|>` +55% | — |
| head.1.resid_post | +0% | +0% | +0% | +0% | +100% | +0% | 25 `<|mask|>` +55% | — |
| head.markers | +0% | +0% | +0% | +0% | +100% | +0% | — | — |

Layer ranking (by decreasing |C|):

| Component | C / Δm | first order / Δm | main role | share of this role |
|---|---|---|---|---|
| trunk.8.mlp | +113% | +41% | question | +88% |
| head.0.mlp | +93% | +61% | marqueurs | +94% |
| trunk.10.attn | +86% | +172% | marqueurs | +57% |
| trunk.5.attn | +73% | -35% | contexte | +61% |
| trunk.7.mlp | -72% | -100% | contexte | -43% |
| trunk.12.attn | +67% | +27% | options | +31% |
| trunk.8.attn | +61% | -77% | options | +60% |
| trunk.6.conv | +51% | -33% | modifiés | +92% |
| trunk.11.conv | +51% | +5% | marqueurs | +53% |
| trunk.9.conv | +47% | +38% | question | +23% |

Head ranking (by decreasing |C|):

| Component | C / Δm | first order / Δm | main role | share of this role |
|---|---|---|---|---|
| trunk.10.attn.h6 | +97% | +76% | marqueurs | +66% |
| trunk.5.attn.h14 | +58% | +17% | contexte | +56% |
| trunk.12.attn.h6 | +44% | +29% | question | +29% |
| trunk.8.attn.h13 | +40% | -14% | question | +49% |
| trunk.10.attn.h1 | -26% | -3% | marqueurs | -19% |
| trunk.14.attn.h4 | +26% | +10% | marqueurs | +28% |
| trunk.5.attn.h7 | +24% | -2% | contexte | +23% |
| trunk.8.attn.h12 | +23% | -16% | options | +21% |
| trunk.10.attn.h11 | +19% | +30% | marqueurs | +19% |
| trunk.12.attn.h5 | -19% | -23% | marqueurs | -12% |

Candidates (|C| ≥ 10% of |Δm|): trunk.8.mlp (+113%), trunk.10.attn.h6 (+97%), head.0.mlp (+93%), trunk.10.attn (+86%), trunk.5.attn (+73%), trunk.7.mlp (-72%), trunk.12.attn (+67%), trunk.8.attn (+61%), trunk.5.attn.h14 (+58%), trunk.6.conv (+51%), trunk.11.conv (+51%), trunk.9.conv (+47%), trunk.9.mlp (-46%), trunk.4.mlp (+46%), trunk.12.attn.h6 (+44%), trunk.4.conv (+41%), trunk.8.attn.h13 (+40%), trunk.11.mlp (+40%), trunk.3.mlp (+39%), trunk.15.mlp (+37%), trunk.1.mlp (+36%), head.1.mlp (+34%), trunk.10.attn.h1 (-26%), trunk.14.attn.h4 (+26%), trunk.6.mlp (-25%), trunk.5.attn.h7 (+24%), trunk.14.mlp (+23%), trunk.8.attn.h12 (+23%), trunk.13.mlp (+20%), trunk.10.attn.h11 (+19%), trunk.12.attn.h5 (-19%), trunk.14.attn.h11 (-18%), trunk.14.attn.h6 (+18%), trunk.8.attn.h7 (+17%), trunk.14.attn (+17%), trunk.5.attn.h15 (-16%), head.0.attn (+16%), trunk.10.attn.h5 (-16%), trunk.10.attn.h2 (+15%), trunk.12.attn.h1 (+15%), head.0.attn.h6 (+15%), trunk.10.attn.h0 (-14%), trunk.10.attn.h10 (+14%), trunk.2.attn (-13%), trunk.10.attn.h3 (+13%), trunk.5.mlp (-12%), trunk.14.attn.h12 (+11%), trunk.8.attn.h15 (-11%), trunk.10.attn.h8 (-11%), trunk.12.attn.h14 (+11%), trunk.8.attn.h6 (-11%), trunk.5.attn.h9 (+10%), trunk.12.attn.h0 (+10%)

First order, layers: sign agreement 67% over 36 significant components; Spearman 0.48; candidate recall 80%
First order, heads: sign agreement 68% over 126 significant components; Spearman 0.41; candidate recall 68%
First order summed over a cut (share of Δm): embed -25%, trunk.final_pre +80%, head.markers +70%

## cancel (text, changed: contexte)

- a: contexte `"Please cancel my subscription."`, question `Does the customer want to cancel?`; m = +8.2639
- b: contexte `"Please renew my subscription."`, question `Does the customer want to cancel?`; m = +0.3475
- modified positions (b → a): 3: `Ġrenew` → `Ġcancel`
- Δm = +7.9164; decision flip: no
- N = 128 steps; completeness 4.3e-03; heads 1.3e-06; conservation 1.9e-03 (maximum gaps, as a share of |Δm|)

Flow map (share of Δm carried by each role), dominant position (position, token of a, share of Δm) and metric readout (gap m(a) - m(b) read at this state, as a share of Δm):

| Cut | modifiés | contexte | question | options | marqueurs | délimiteurs | dominant position | readout |
|---|---|---|---|---|---|---|---|---|
| trunk.0.resid_pre | +100% | +0% | +0% | +0% | -0% | +0% | 3 `Ġcancel` +100% | +0% |
| trunk.1.resid_pre | +100% | +0% | -0% | -0% | +0% | -0% | 3 `Ġcancel` +100% | -0% |
| trunk.2.resid_pre | +108% | -8% | +0% | -0% | +0% | +0% | 3 `Ġcancel` +108% | -0% |
| trunk.3.resid_pre | +112% | -9% | -3% | +0% | -0% | +0% | 3 `Ġcancel` +112% | -0% |
| trunk.4.resid_pre | +109% | -4% | -3% | +0% | +0% | -1% | 3 `Ġcancel` +109% | -0% |
| trunk.5.resid_pre | +106% | -3% | -3% | -0% | +0% | +0% | 3 `Ġcancel` +106% | -0% |
| trunk.6.resid_pre | +105% | +1% | -3% | -1% | +0% | -1% | 3 `Ġcancel` +105% | -0% |
| trunk.7.resid_pre | +102% | +4% | -3% | -2% | +0% | -2% | 3 `Ġcancel` +102% | -0% |
| trunk.8.resid_pre | +100% | +7% | -3% | -2% | +0% | -3% | 3 `Ġcancel` +100% | -0% |
| trunk.9.resid_pre | -22% | -4% | +134% | -6% | -2% | -0% | 13 `Ġcancel` +148% | -0% |
| trunk.10.resid_pre | -22% | -5% | +133% | -3% | -5% | +1% | 13 `Ġcancel` +126% | -0% |
| trunk.11.resid_pre | -2% | -0% | -0% | +38% | +54% | +10% | 28 `<|mask|>` +51% | +0% |
| trunk.12.resid_pre | -2% | +0% | +4% | +34% | +60% | +3% | 28 `<|mask|>` +61% | +7% |
| trunk.13.resid_pre | +1% | +1% | -11% | +7% | +100% | +3% | 28 `<|mask|>` +79% | +21% |
| trunk.14.resid_pre | +1% | +0% | -10% | +1% | +104% | +3% | 28 `<|mask|>` +82% | +26% |
| trunk.15.resid_pre | +0% | -0% | -2% | -1% | +103% | +0% | 28 `<|mask|>` +83% | +54% |
| trunk.final_pre | +0% | -0% | -2% | +0% | +103% | -1% | 28 `<|mask|>` +84% | +100% |
| head.0.resid_pre | +0% | -0% | -2% | +0% | +103% | -1% | 28 `<|mask|>` +84% | — |
| head.0.resid_mid | +0% | -0% | -0% | +0% | +100% | +0% | 28 `<|mask|>` +79% | — |
| head.1.resid_pre | +0% | -0% | -0% | +0% | +99% | +0% | 28 `<|mask|>` +79% | — |
| head.1.resid_mid | +0% | +0% | +0% | +0% | +100% | +0% | 28 `<|mask|>` +79% | — |
| head.1.resid_post | +0% | +0% | +0% | +0% | +100% | +0% | 28 `<|mask|>` +79% | — |
| head.markers | +0% | +0% | +0% | +0% | +100% | +0% | — | — |

Layer ranking (by decreasing |C|):

| Component | C / Δm | first order / Δm | main role | share of this role |
|---|---|---|---|---|
| trunk.7.mlp | +115% | -26% | modifiés | +88% |
| trunk.4.mlp | +103% | -8% | modifiés | +105% |
| trunk.8.attn | +103% | -2% | question | +133% |
| trunk.10.attn | +94% | +9% | marqueurs | +51% |
| head.0.mlp | +88% | +75% | marqueurs | +88% |
| trunk.11.mlp | +71% | -1% | marqueurs | +29% |
| trunk.10.mlp | +69% | +8% | marqueurs | +40% |
| trunk.15.mlp | +63% | +20% | marqueurs | +63% |
| trunk.9.mlp | +63% | +8% | question | +86% |
| trunk.3.mlp | +57% | -11% | modifiés | +65% |

Head ranking (by decreasing |C|):

| Component | C / Δm | first order / Δm | main role | share of this role |
|---|---|---|---|---|
| trunk.10.attn.h6 | +66% | +25% | options | +30% |
| trunk.8.attn.h7 | +63% | +4% | question | +63% |
| trunk.8.attn.h4 | +46% | +3% | question | +42% |
| trunk.12.attn.h13 | +17% | +1% | marqueurs | +9% |
| trunk.8.attn.h6 | -15% | -2% | question | -22% |
| trunk.12.attn.h12 | +15% | -3% | marqueurs | +14% |
| trunk.8.attn.h11 | -13% | -5% | question | -11% |
| trunk.8.attn.h13 | +12% | +6% | question | +21% |
| trunk.10.attn.h0 | +11% | +1% | marqueurs | +11% |
| trunk.10.attn.h8 | +10% | +1% | marqueurs | +7% |

Candidates (|C| ≥ 10% of |Δm|): trunk.7.mlp (+115%), trunk.4.mlp (+103%), trunk.8.attn (+103%), trunk.10.attn (+94%), head.0.mlp (+88%), trunk.11.mlp (+71%), trunk.10.mlp (+69%), trunk.10.attn.h6 (+66%), trunk.15.mlp (+63%), trunk.9.mlp (+63%), trunk.8.attn.h7 (+63%), trunk.3.mlp (+57%), trunk.12.attn (+50%), trunk.0.mlp (+49%), trunk.4.conv (+48%), trunk.8.attn.h4 (+46%), trunk.14.mlp (+45%), trunk.7.conv (+45%), trunk.12.mlp (+44%), trunk.8.mlp (+44%), trunk.13.mlp (+39%), trunk.1.mlp (+36%), trunk.5.mlp (-35%), head.1.mlp (+28%), trunk.2.attn (+28%), trunk.11.conv (+23%), trunk.13.conv (+18%), trunk.12.attn.h13 (+17%), trunk.15.conv (+17%), trunk.14.attn (+17%), trunk.6.mlp (-16%), trunk.9.conv (-16%), trunk.8.attn.h6 (-15%), trunk.12.attn.h12 (+15%), trunk.8.attn.h11 (-13%), trunk.8.attn.h13 (+12%), trunk.10.attn.h0 (+11%), trunk.0.conv (+11%), trunk.2.mlp (+10%), trunk.10.attn.h8 (+10%), trunk.5.attn (+10%)

First order, layers: sign agreement 53% over 36 significant components; Spearman 0.16; candidate recall 84%
First order, heads: sign agreement 70% over 128 significant components; Spearman 0.49; candidate recall 30%
First order summed over a cut (share of Δm): embed -20%, trunk.final_pre +31%, head.markers +100%

## payment (text, changed: contexte)

- a: contexte `"The payment was approved."`, question `Was the payment approved?`; m = +7.5571
- b: contexte `"The payment was rejected."`, question `Was the payment approved?`; m = -7.9765
- modified positions (b → a): 5: `Ġrejected` → `Ġapproved`
- Δm = +15.5337; decision flip: yes
- N = 256 steps; completeness 9.2e-03; heads 9.2e-07; conservation 1.8e-03 (maximum gaps, as a share of |Δm|)

Flow map (share of Δm carried by each role), dominant position (position, token of a, share of Δm) and metric readout (gap m(a) - m(b) read at this state, as a share of Δm):

| Cut | modifiés | contexte | question | options | marqueurs | délimiteurs | dominant position | readout |
|---|---|---|---|---|---|---|---|---|
| trunk.0.resid_pre | +100% | -0% | -0% | -0% | -0% | +0% | 5 `Ġapproved` +100% | +0% |
| trunk.1.resid_pre | +98% | +1% | -0% | -0% | +0% | +0% | 5 `Ġapproved` +98% | +0% |
| trunk.2.resid_pre | +99% | +1% | +0% | -0% | -0% | -0% | 5 `Ġapproved` +99% | -0% |
| trunk.3.resid_pre | +103% | +1% | -2% | -1% | -0% | -1% | 5 `Ġapproved` +103% | +0% |
| trunk.4.resid_pre | +104% | -1% | -2% | -1% | +0% | -0% | 5 `Ġapproved` +104% | +0% |
| trunk.5.resid_pre | +98% | +5% | -2% | -1% | +0% | +0% | 5 `Ġapproved` +98% | +0% |
| trunk.6.resid_pre | +83% | +3% | +16% | -2% | +0% | -1% | 5 `Ġapproved` +83% | +0% |
| trunk.7.resid_pre | +86% | -1% | +15% | -2% | +0% | +0% | 5 `Ġapproved` +86% | +0% |
| trunk.8.resid_pre | +72% | +14% | +15% | -2% | +0% | -0% | 5 `Ġapproved` +72% | +0% |
| trunk.9.resid_pre | +3% | -9% | +103% | +0% | +1% | +1% | 11 `Ġapproved` +96% | +1% |
| trunk.10.resid_pre | +3% | -8% | +103% | -0% | +2% | -0% | 11 `Ġapproved` +92% | +1% |
| trunk.11.resid_pre | +0% | +2% | +14% | +6% | +72% | +5% | 26 `<|mask|>` +53% | +6% |
| trunk.12.resid_pre | +0% | +1% | +14% | +14% | +68% | +2% | 26 `<|mask|>` +49% | +9% |
| trunk.13.resid_pre | +1% | -1% | +12% | +0% | +87% | +1% | 26 `<|mask|>` +59% | +16% |
| trunk.14.resid_pre | +1% | +0% | +11% | +1% | +85% | +1% | 26 `<|mask|>` +57% | +29% |
| trunk.15.resid_pre | -1% | -0% | -2% | +5% | +98% | -2% | 26 `<|mask|>` +82% | +48% |
| trunk.final_pre | -1% | +0% | -2% | -1% | +102% | +0% | 26 `<|mask|>` +81% | +100% |
| head.0.resid_pre | -1% | +0% | -2% | -1% | +102% | +0% | 26 `<|mask|>` +81% | — |
| head.0.resid_mid | -0% | -0% | +0% | -0% | +99% | +0% | 26 `<|mask|>` +78% | — |
| head.1.resid_pre | -0% | -0% | +0% | -0% | +99% | +0% | 26 `<|mask|>` +78% | — |
| head.1.resid_mid | +0% | +0% | +0% | +0% | +100% | +0% | 26 `<|mask|>` +79% | — |
| head.1.resid_post | +0% | +0% | +0% | +0% | +100% | +0% | 26 `<|mask|>` +79% | — |
| head.markers | +0% | +0% | +0% | +0% | +100% | +0% | — | — |

Layer ranking (by decreasing |C|):

| Component | C / Δm | first order / Δm | main role | share of this role |
|---|---|---|---|---|
| trunk.7.mlp | +88% | +3% | modifiés | +67% |
| head.0.mlp | +87% | +29% | marqueurs | +87% |
| trunk.10.attn | +86% | +58% | marqueurs | +69% |
| trunk.8.attn | +78% | +6% | question | +95% |
| trunk.9.mlp | +70% | -15% | question | +90% |
| trunk.10.mlp | +66% | +25% | marqueurs | +42% |
| trunk.4.mlp | +63% | -19% | modifiés | +68% |
| trunk.15.mlp | +57% | +1% | marqueurs | +58% |
| trunk.14.mlp | +49% | +5% | marqueurs | +46% |
| trunk.4.conv | +49% | -7% | modifiés | +45% |

Head ranking (by decreasing |C|):

| Component | C / Δm | first order / Δm | main role | share of this role |
|---|---|---|---|---|
| trunk.10.attn.h6 | +38% | +25% | marqueurs | +34% |
| trunk.8.attn.h7 | +38% | +9% | question | +38% |
| trunk.8.attn.h4 | +30% | +4% | question | +30% |
| trunk.8.attn.h13 | +30% | +7% | question | +20% |
| trunk.10.attn.h11 | +21% | +16% | délimiteurs | +6% |
| trunk.12.attn.h13 | +18% | +1% | marqueurs | +14% |
| trunk.10.attn.h2 | +15% | -0% | marqueurs | +12% |
| trunk.8.attn.h6 | -15% | -0% | contexte | -6% |
| trunk.10.attn.h7 | -14% | -2% | marqueurs | -8% |
| trunk.10.attn.h3 | +13% | +7% | marqueurs | +10% |

Candidates (|C| ≥ 10% of |Δm|): trunk.7.mlp (+88%), head.0.mlp (+87%), trunk.10.attn (+86%), trunk.8.attn (+78%), trunk.9.mlp (+70%), trunk.10.mlp (+66%), trunk.4.mlp (+63%), trunk.15.mlp (+57%), trunk.14.mlp (+49%), trunk.4.conv (+49%), trunk.7.conv (+44%), trunk.10.attn.h6 (+38%), trunk.8.attn.h7 (+38%), trunk.13.mlp (+36%), trunk.14.attn (+35%), trunk.0.mlp (+34%), trunk.8.attn.h4 (+30%), trunk.8.attn.h13 (+30%), head.1.mlp (+29%), trunk.3.mlp (+29%), trunk.6.mlp (+26%), trunk.2.mlp (+24%), trunk.1.mlp (+23%), trunk.9.conv (+23%), trunk.6.conv (+22%), trunk.12.attn (+21%), trunk.10.attn.h11 (+21%), trunk.12.attn.h13 (+18%), trunk.12.mlp (+17%), trunk.10.attn.h2 (+15%), trunk.8.attn.h6 (-15%), trunk.10.attn.h7 (-14%), trunk.10.attn.h3 (+13%), trunk.8.mlp (+12%), trunk.12.attn.h12 (+12%), trunk.5.attn (+11%), trunk.11.mlp (+11%)

First order, layers: sign agreement 53% over 36 significant components; Spearman 0.21; candidate recall 81%
First order, heads: sign agreement 61% over 127 significant components; Spearman 0.36; candidate recall 45%
First order summed over a cut (share of Δm): embed -11%, trunk.final_pre +3%, head.markers +32%

## weight (text, changed: contexte)

- a: contexte `"The box weighs 30 kg."`, question `Does the box weigh more than 10 kg?`; m = -0.1505
- b: contexte `"The box weighs 3 kg."`, question `Does the box weigh more than 10 kg?`; m = +1.5605
- modified positions (b → a): 6: `3` → `30`
- Δm = -1.7110; decision flip: yes
- N = 128 steps; completeness 6.1e-04; heads 1.1e-06; conservation 3.6e-04 (maximum gaps, as a share of |Δm|)

Flow map (share of Δm carried by each role), dominant position (position, token of a, share of Δm) and metric readout (gap m(a) - m(b) read at this state, as a share of Δm):

| Cut | modifiés | contexte | question | options | marqueurs | délimiteurs | dominant position | readout |
|---|---|---|---|---|---|---|---|---|
| trunk.0.resid_pre | +100% | +0% | -0% | +0% | +0% | -0% | 6 `30` +100% | -0% |
| trunk.1.resid_pre | +90% | +10% | +0% | -0% | +0% | +0% | 6 `30` +90% | +0% |
| trunk.2.resid_pre | +92% | +8% | +0% | +0% | +0% | -0% | 6 `30` +92% | -0% |
| trunk.3.resid_pre | +96% | +1% | +2% | -0% | +0% | +1% | 6 `30` +96% | +0% |
| trunk.4.resid_pre | +83% | +16% | +2% | -0% | +0% | -1% | 6 `30` +83% | -0% |
| trunk.5.resid_pre | +72% | +27% | +3% | -0% | +0% | -1% | 6 `30` +72% | +0% |
| trunk.6.resid_pre | +23% | +11% | +59% | +3% | -0% | +4% | 17 `10` +46% | +0% |
| trunk.7.resid_pre | +23% | +10% | +59% | +3% | +0% | +5% | 17 `10` +49% | -0% |
| trunk.8.resid_pre | -21% | +53% | +60% | +3% | +0% | +5% | 5 `Ġ` +51% | -0% |
| trunk.9.resid_pre | -12% | +12% | +82% | +5% | +7% | +7% | 16 `Ġ` +54% | +2% |
| trunk.10.resid_pre | -6% | +7% | +82% | +3% | +9% | +6% | 15 `Ġthan` +26% | +1% |
| trunk.11.resid_pre | -6% | -3% | +20% | +17% | +77% | -4% | 33 `<|mask|>` +48% | +1% |
| trunk.12.resid_pre | -9% | -0% | +21% | +18% | +77% | -7% | 33 `<|mask|>` +42% | +8% |
| trunk.13.resid_pre | -4% | +1% | -2% | -0% | +98% | +7% | 21 `<|mask|>` +75% | +7% |
| trunk.14.resid_pre | -3% | +1% | -2% | +6% | +92% | +7% | 21 `<|mask|>` +76% | +23% |
| trunk.15.resid_pre | +0% | -1% | +0% | -11% | +111% | -1% | 21 `<|mask|>` +91% | +55% |
| trunk.final_pre | +0% | -0% | +0% | -0% | +101% | -1% | 21 `<|mask|>` +97% | +100% |
| head.0.resid_pre | +0% | -0% | +0% | -0% | +101% | -1% | 21 `<|mask|>` +97% | — |
| head.0.resid_mid | +0% | -0% | -0% | +0% | +100% | -0% | 21 `<|mask|>` +103% | — |
| head.1.resid_pre | +0% | -0% | -0% | +0% | +101% | -0% | 21 `<|mask|>` +103% | — |
| head.1.resid_mid | -0% | -0% | -0% | -0% | +100% | -0% | 21 `<|mask|>` +103% | — |
| head.1.resid_post | -0% | -0% | -0% | -0% | +100% | -0% | 21 `<|mask|>` +103% | — |
| head.markers | +0% | +0% | +0% | +0% | +100% | +0% | — | — |

Layer ranking (by decreasing |C|):

| Component | C / Δm | first order / Δm | main role | share of this role |
|---|---|---|---|---|
| trunk.8.attn | +127% | -1% | question | +93% |
| trunk.9.conv | +111% | +121% | question | +62% |
| trunk.10.attn | +98% | +47% | marqueurs | +75% |
| head.0.mlp | +94% | +74% | marqueurs | +95% |
| trunk.14.attn | +82% | +78% | marqueurs | +91% |
| trunk.4.mlp | +65% | +40% | modifiés | +53% |
| trunk.8.mlp | +64% | +23% | question | +56% |
| trunk.7.conv | +58% | -59% | contexte | +45% |
| trunk.0.mlp | +57% | +30% | modifiés | +60% |
| trunk.15.mlp | +55% | +39% | marqueurs | +56% |

Head ranking (by decreasing |C|):

| Component | C / Δm | first order / Δm | main role | share of this role |
|---|---|---|---|---|
| trunk.8.attn.h5 | +61% | +41% | question | +48% |
| trunk.8.attn.h11 | +47% | +7% | question | +45% |
| trunk.10.attn.h6 | +40% | +20% | marqueurs | +52% |
| trunk.10.attn.h1 | +23% | +11% | marqueurs | +19% |
| trunk.8.attn.h7 | +21% | -16% | question | +17% |
| trunk.10.attn.h2 | +19% | +2% | options | +9% |
| trunk.12.attn.h13 | +18% | +12% | marqueurs | +12% |
| trunk.12.attn.h6 | +16% | +12% | options | +11% |
| trunk.14.attn.h7 | +15% | +17% | marqueurs | +14% |
| trunk.10.attn.h0 | -15% | -6% | options | -14% |

Candidates (|C| ≥ 10% of |Δm|): trunk.8.attn (+127%), trunk.9.conv (+111%), trunk.10.attn (+98%), head.0.mlp (+94%), trunk.14.attn (+82%), trunk.4.mlp (+65%), trunk.8.mlp (+64%), trunk.8.attn.h5 (+61%), trunk.7.conv (+58%), trunk.0.mlp (+57%), trunk.15.mlp (+55%), trunk.10.mlp (+52%), trunk.14.mlp (+52%), trunk.3.mlp (-49%), trunk.12.attn (+49%), trunk.5.attn (+48%), trunk.8.attn.h11 (+47%), trunk.11.mlp (+47%), trunk.6.mlp (+44%), trunk.5.mlp (+44%), trunk.10.attn.h6 (+40%), trunk.12.mlp (+38%), trunk.7.mlp (+26%), trunk.13.mlp (+25%), trunk.2.attn (-24%), trunk.10.attn.h1 (+23%), trunk.8.attn.h7 (+21%), trunk.1.conv (+19%), trunk.10.attn.h2 (+19%), head.1.mlp (+18%), trunk.4.conv (-18%), trunk.12.attn.h13 (+18%), trunk.12.attn.h6 (+16%), trunk.14.attn.h7 (+15%), trunk.1.mlp (+15%), trunk.2.mlp (+15%), trunk.10.attn.h0 (-15%), trunk.5.attn.h11 (+14%), trunk.14.attn.h11 (+13%), trunk.8.attn.h6 (+12%), trunk.10.attn.h15 (+12%), trunk.13.conv (+12%), trunk.14.attn.h8 (+12%), trunk.12.attn.h10 (+11%), trunk.15.conv (-11%), trunk.2.attn.h5 (-10%)

First order, layers: sign agreement 83% over 36 significant components; Spearman 0.66; candidate recall 86%
First order, heads: sign agreement 72% over 123 significant components; Spearman 0.45; candidate recall 59%
First order summed over a cut (share of Δm): embed +54%, trunk.final_pre +72%, head.markers +82%
