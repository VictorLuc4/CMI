# Step 2 — Localization

The concepts used here are explained in [noob-en.md](noob-en.md). The details of the step (tasks, design decisions) are in [doc/PLAN.md](../doc/PLAN.md#étape-2--localisation-fait).

## Objective

Move from the raw measurements of step 1 to **hypotheses**: through which internal components and which positions does what makes the decision change flow?

The unit of analysis is a **counterfactual pair**: two inputs a and b that differ only by one or two tokens. By convention, a is the variant to which a human would answer *yes*, and b the one to which they would answer *no*. For each pair, we measure the share of the decision difference $\Delta m = m(a) - m(b)$ that flows through each component and each position. This measure, the **conductance**, comes with an exact check: **completeness**.

The step belongs to attribution: it produces no causal claim. The candidates it points out will be tested by interventions in step 3.

### Exit criteria

Taken from [doc/PLAN.md](../doc/PLAN.md#critères-de-sortie-de-létape-2), without revision.

1. The set contains at least 15 aligned pairs. At least 8 flip the model's decision, including at least one with a JSON context and at least one where only the question changes.
2. On MPS, (a) = (c) bit for bit for each of the cases of the pairs.
3. At both endpoints of the path, the metric is bit-identical to that of a pass with gradient on the real input.
4. For each pair and each complete cut, completeness is met to within 1% of $|\Delta m|$, with N ≤ 2048.
5. For each attention layer, in the trunk as well as in the head, the sum of the conductances of the heads equals that of the layer, to within $10^{-3} \cdot |\Delta m|$.
6. For each case, the metric reading at the last layer is bit-identical to the reference metric.
7. For each pair, the flow map, the ranking of the components and the list of candidates are produced by script, as is the synthesis across pairs.
8. The verification script runs end to end, without manual intervention.

## Replay

From the root of the project:

```bash
uv sync                          # versions exactes de uv.lock
uv run step_2/verify.py          # contrôles 2.1 à 2.5, résultats bruts ; code de sortie 1 si un critère échoue (~5 min)
uv run step_2/localize.py        # outputs/localization.md et outputs/hypotheses.json, à partir des résultats bruts (~1 s)
```

`localize.py` reads the files written by `verify.py`: `verify.py` must be run first. All the figures in this document were produced by these two commands, on the 16 pairs of `cases.py`, unless stated otherwise.

## Environment

| Item | Value |
|---|---|
| Machine | Apple M1 Pro, 32 GB, macOS 26.4.1 |
| Python, torch, transformers | 3.13.13, 2.15.0, 5.22.1 |
| Model | `LiquidAI/d1-omni-600M`, revision `02b55d7076f15129e59ab3f94783f32c4b088674` |
| Device | MPS, float32 (accumulation of the conductances in float64 on CPU) |

No dependency was added.

## Files

| File | Role |
|---|---|
| `cases.py` | The 16 pairs, as data. |
| `instrument.py` | Reduced copy of the instrumentation of step 1: loading, serialization, position annotation, differentiable entry point, catalogue of the 145 points (with, for each one, its sorting axis and whether it is a complete cut), reading hooks, recomputation of the per-head output of the decision head. Addition: `decide`, the end of the computation isolated, for the metric reading. |
| `attribution.py` | Path between the two inputs, conductances (by position, by head), first order, metric reading across the layers. |
| `verify.py` | Checks of tasks 2.1 to 2.5 and criteria 1 to 6. Writes `outputs/attributions/<id>.json` (raw results of a pair) and `outputs/verify_report.json` (summary and criteria). |
| `localize.py` | Tasks 2.6 and 2.7: flow maps, rankings, candidates, first order, synthesis across pairs. Writes `outputs/localization.md` and `outputs/hypotheses.json`. |

## Results

### Set of pairs (task 2.1)

Produced by `verify.py` (`outputs/verify_report.json`). The metrics are those of the reference passes, without gradient. "Positions" refers to the positions where the tokens of a and b differ; they are computed by the code, by comparing the tokens.

| Pair | Format | Changes | a / b | m(a) | m(b) | Δm | Inversion | Positions |
|---|---|---|---|---|---|---|---|---|
| sky | text | context | blue / green | +9.904 | +1.021 | +8.883 | no | 5 |
| drink | text | context | coffee and tea swapped | +5.369 | −0.514 | +5.883 | yes | 4, 7 |
| fever | json | context | 39.2 / 36.8 | +7.863 | +6.717 | +1.145 | no | 16, 18 |
| door | text | context | open / closed | +11.168 | +4.208 | +6.960 | no | 5 |
| light | text | context | on / off | +10.788 | −2.326 | +13.114 | yes | 6 |
| age | text | context | older / younger | +2.798 | +2.867 | −0.069 | no | 4 |
| order | json | context | shipped / returned | +9.648 | −4.299 | +13.947 | yes | 14, 15 |
| city | text | context | Paris / Rome | +10.654 | +0.131 | +10.523 | no | 6 |
| basket | text | context | no / three apples | −0.034 | +0.417 | −0.452 | yes, reverse direction | 4 |
| ask_drink | text | question | tea / coffee | +7.672 | −0.783 | +8.455 | yes | 10 |
| ask_day | text | question | Friday / Monday | +3.952 | −0.504 | +4.456 | yes | 14 |
| exam | text | context | passed / failed | +9.509 | −6.168 | +15.677 | yes | 4 |
| subscribed | json | context | true / false | +0.058 | −4.483 | +4.541 | yes | 15 |
| cancel | text | context | cancel / renew | +8.264 | +0.348 | +7.916 | no | 3 |
| payment | text | context | approved / rejected | +7.557 | −7.977 | +15.534 | yes | 5 |
| weight | text | context | 30 / 3 kg | −0.151 | +1.561 | −1.711 | yes, reverse direction | 6 |

- The 16 pairs are aligned: same length, same marker positions, same structure at each position, and no special token among the changed positions.
- 10 pairs flip the decision: 2 with a JSON context (`order`, `subscribed`) and 2 where only the question changes (`ask_drink`, `ask_day`).
- 8 of these inversions go in the direction a human would expect. The other 2 (`basket`, `weight`) go in the reverse direction: the model answers *no* to "Is the basket empty?" when the basket is empty, and *no* to "Does the box weigh more than 10 kg?" for 30 kg.
- For `age`, there is no inversion and Δm is tiny (−0.069), with the opposite sign to what is expected.
- The 16 pairs exceed the analysis threshold $|\Delta m| \geq 0.01$: all are analyzed.

### Non-intrusion (task 2.2)

Produced by `verify.py`, on the 32 cases (16 pairs × 2 inputs). For each case, the probabilities of the public API are bit-identical to those of the entry point without gradient, with and without the 145 reading hooks: 32 cases out of 32.

### Path and conductances (tasks 2.3 and 2.4)

Produced by `verify.py` (`outputs/verify_report.json`, keys `path`, `completeness`, `head_sums`, `conservation`).

**Endpoints of the path.** For the 32 cases, the metric of the path pass at α = 0 (resp. α = 1) is bit-identical to that of an ordinary pass with gradient on b (resp. a).

The Δm of the path, computed with passes with gradient, deviates from the reference Δm, computed without gradient, by at most 7.5e-5 (pair `cancel`). This is the deviation already measured in step 1 between passes with and without gradient on MPS. It remains below the significance threshold of 1e-4. Completeness is checked against the Δm of the path, which is the exact target of the integral.

**Completeness and number of steps.** It is checked on the 44 complete cuts: the embedding, the input and the middle of each layer of the trunk (32), its output before and after the final normalization, the input, the middle and the output of each layer of the head (6), the markers, the hidden layer of the scorer and the logits. We give here the maximal deviation over these cuts, as a share of |Δm|, at each N tried.

| Pair | N retained | Deviation at each N tried | Cut of the worst deviation | Duration |
|---|---|---|---|---|
| sky | 128 | 4.9e-4 | head.0.resid_mid | 9 s |
| drink | 128 | 9.6e-5 | trunk.7.resid_mid | 10 s |
| fever | 128 | 8.8e-5 | head.0.resid_mid | 11 s |
| door | 128 | 9.9e-5 | trunk.9.resid_pre | 10 s |
| light | 128 | 2.8e-3 | trunk.9.resid_pre | 9 s |
| age | 128 | 6.9e-3 | trunk.9.resid_pre | 8 s |
| order | 128 | 1.2e-3 | trunk.1.resid_mid | 9 s |
| city | 128 | 7.1e-4 | trunk.11.resid_mid | 9 s |
| basket | 1024 | 1.9e-1 → 2.0e-2 → 1.1e-2 → 5.2e-3 | trunk.14.resid_pre | 116 s |
| ask_drink | 128 | 2.3e-4 | head.0.resid_post | 9 s |
| ask_day | 128 | 4.9e-4 | trunk.8.resid_mid | 8 s |
| exam | 256 | 1.5e-2 → 2.7e-3 | head.0.resid_pre | 23 s |
| subscribed | 128 | 3.7e-3 | trunk.15.resid_mid | 9 s |
| cancel | 128 | 4.3e-3 | trunk.14.resid_pre | 9 s |
| payment | 256 | 1.3e-2 → 9.2e-3 | trunk.final_pre | 25 s |
| weight | 128 | 6.1e-4 | trunk.8.resid_pre | 8 s |

- Completeness is met for the 16 pairs, with N ≤ 1024. The worst final deviation is 9.2e-3 (`payment`), close to the 1% tolerance.
- A path pass costs about 62 ms (129 passes in 8 s). The whole verification takes about 280 s: 285 s, then 278 s on the rerun. The durations in the table come from the first run, and vary by a few seconds from one run to the next.
- **Reproducibility.** A second full run, `verify.py` then `localize.py`, gives back `outputs/localization.md` and `outputs/hypotheses.json` byte-for-byte identical.
- When N doubles, the error of a smooth integral computed with the trapezoidal rule is divided by 4. From 128 to 256 steps, the error decreases at least as much for `basket` (÷ 9.5) and `exam` (÷ 5.6). Afterwards, for `basket` (÷ 1.8 then ÷ 2.1), and from 128 → 256 already for `payment` (÷ 1.4), the decrease is much slower (see "Surprises").

**Sum of the heads.** We compare the sum of the conductances of the 16 heads with the conductance of the output of the layer, for the 6 attention layers of the trunk and the 2 layers of the decision head. The maximal deviation is 3.7e-5 × |Δm| (`age`, layer 8 of the trunk). All other pairs remain below 5.4e-6. The tolerance is 1e-3.

**Conservation (measurement, no threshold).** Between two cuts separated only by operations done position by position, the conductance of each position should be identical.
- The maximal deviation per position ranges from 4.8e-5 (`door`) to 5.2e-3 (`age`), as a share of |Δm|.
- In 9 pairs out of 16, the worst deviation is between `head.0.resid_mid` and `head.0.resid_post`, that is, on either side of the ReLU MLP of the first layer of the head.
- These deviations are of the same order as the completeness errors. This is expected: they measure the same discretization error.

### Metric reading across the layers (task 2.5)

Produced by `verify.py` (key `lens`) and formatted by `localize.py` (`outputs/localization.md`, table « Lecture de la métrique » (metric reading)). We apply the final normalization then the head to the state of the residual stream at the input of each layer of the trunk. We report the difference read between a and b, as a share of Δm.

- **At the output of the trunk**, the reading gives back the reference metric bit for bit, for the 32 cases.
- **Up to the input of layer 10**, the difference read stays between −1% and +4% of Δm for the 14 pairs where |Δm| ≥ 1.
- **At the input of layer 11, after attention 10**, it ranges from 0% (`cancel`) to 20% (`subscribed`).
- **It reaches 50% only late.** This happens at the input of layer 15 for 11 pairs, and only at the output of the trunk for 3 pairs (`order`, `subscribed`, `payment`).
- The two pairs with small |Δm| oscillate strongly. For `age`, the difference read goes through −310%, +341% and +512%. For `basket`, it goes through +230% then −46%.

### Flow maps (task 2.6)

Produced by `localize.py` (`outputs/localization.md`: map of each pair, « Carte de flux médiane entre paires » (median flow map across pairs), « Position dominante après chaque attention du tronc » (dominant position after each attention of the trunk)). Each position receives a role based on the structure of the sequence (the literal role name used in the code and outputs is given in parentheses):
- the changed tokens (`modifiés`);
- the rest of the context (`contexte`);
- the question (`question`);
- the option text (`options`);
- the markers (`marqueurs`);
- the delimiters (`délimiteurs`).

The map gives, at each cut, the share of Δm carried by each role. Below, the median over the 16 pairs, at the input of each layer of the trunk. Each column is a median computed separately, so the rows do not sum exactly to 100%. The attention layers are 2, 5, 8, 10, 12 and 14; the others are convolutions. A row in bold follows an attention layer.

| Input of layer | modifiés | contexte | question | options | marqueurs | délimiteurs |
|---|---|---|---|---|---|---|
| 0 (embedding) | +100% | 0% | 0% | 0% | 0% | 0% |
| 1 | +101% | −1% | 0% | 0% | 0% | 0% |
| 2 | +99% | 0% | 0% | 0% | 0% | 0% |
| **3** | +96% | +1% | +2% | 0% | 0% | 0% |
| 4 | +96% | 0% | +2% | 0% | 0% | 0% |
| 5 | +94% | +3% | +2% | 0% | 0% | 0% |
| **6** | +81% | +3% | +14% | +1% | 0% | 0% |
| 7 | +83% | +5% | +13% | +1% | 0% | 0% |
| 8 | +74% | +15% | +12% | +1% | 0% | 0% |
| **9** | +13% | +1% | +63% | +8% | +1% | 0% |
| 10 | +16% | +2% | +62% | +8% | +1% | 0% |
| **11** | −1% | +1% | +11% | +22% | +52% | +7% |
| 12 | −1% | +1% | +10% | +21% | +57% | +3% |
| **13** | 0% | +1% | +11% | +3% | +83% | +2% |
| 14 | +1% | 0% | +10% | +3% | +83% | 0% |
| **15** | 0% | 0% | −1% | +2% | +99% | 0% |
| trunk output | 0% | 0% | 0% | +1% | +101% | 0% |

The difference follows a relay common to the pairs. The roles aggregate positions; we then refine with the dominant position (the one with the largest |conductance|).

1. **Up to layer 8**, the difference stays mostly on the changed tokens. Attentions 2 and 5 move part of it toward the question. The convolutions move it little: their effect is a few percent, except layer 7 (+10% toward the context, in median).
2. **Attention 8 moves it from the changed tokens to the question.**
   - Right after it, the dominant position is a token of the question in 11 of the 14 pairs where the context changes.
   - On reading, it is the word of the question that corresponds to the changed fact: `coffee` (+92%), `fever` (+119%), `open`, `on`, `shipped`, `Paris`, `pass`, `cancel` (+148%), `approved` (+96%), `10` / `Ġ` for `weight`, `empty` for `basket`.
   - For `city`, this transfer has already taken place at attention 5.
   - Exceptions: `sky`, whose dominant position remains the changed token (48%, with the question carrying 46% in total); `age`, with a small Δm; `subscribed`, whose dominant position is the word `false` in the text of an option (+54%).
   - For the two pairs where the question changes, the difference is already in the question and stays there.
3. **Attention 10 moves it from the question to the markers and the option text.**
   - Right after it, the markers carry 52% of Δm in median (from 28% to 77% for the 14 pairs where |Δm| ≥ 1).
   - The dominant position is a marker in 13 pairs out of 16. For the other 3 (`basket`, `ask_drink`, `ask_day`), it is the token `true` in the text of the *true* option, the immediate neighbor of its marker.
4. **Attentions 12 and 14 complete the concentration on the markers**: 83% after attention 12, 99% after attention 14.
   - After attention 12, the dominant position is a marker in the 16 pairs: that of the *true* option in 14 pairs, that of the *false* option in 2 (`basket`, `weight`). For `subscribed`, the dominant marker alternates: *false* after attention 10, *true* after attention 12, *false* after attention 14.
5. **In the decision head**, the difference stays on the markers (100%). Its two layers no longer move it.

This relay reproduces, on 16 pairs and with a measure tied to the decision, the raw observation of step 1: the markers were reached only after attentions 8 and 10, on 3 pairs.

### Ranking of components and candidates (task 2.6)

Produced by `localize.py` (`outputs/localization.md`: rankings of each pair and « Candidats récurrents » (recurring candidates); `outputs/hypotheses.json`). We rank 164 components:
- **36 layers**: the output of each mixer and each MLP of the trunk, plus the attention and the MLP of each of the 2 layers of the head;
- **128 heads**: 16 heads × 6 attention layers of the trunk, plus 16 heads × 2 layers of the head.

The conductance of a component is the share of Δm that flows through the variation of what it writes, counting all downstream paths. These shares do not add up from one layer to the next: the same difference that goes through two successive components is counted in each of them.

**The candidate rule (|C| ≥ 10% of |Δm|), set before the results, is not very selective.**

| Pairs | Candidate layers (out of 36) | Candidate heads (out of 128) |
|---|---|---|
| 14 pairs where \|Δm\| ≥ 1 | from 24 to 31 | from 8 to 28 |
| `basket` (\|Δm\| = 0.45) | 32 | 82 |
| `age` (\|Δm\| = 0.069) | 36 | 95 |

In total, 141 components are candidates in at least one pair.

**Stable components.** These are the ones that are candidates in at least 15 pairs and that push in the direction of Δm in all pairs. The shares are over the 16 pairs.

| Component | Candidate in | Median share | Min | Max | Where it writes |
|---|---|---|---|---|---|
| `trunk.10.attn` (attention 10) | 16 pairs | +96% | +86% | +1304% (`age`) | markers, options |
| `head.0.mlp` (MLP of the 1st layer of the head) | 16 | +88% | +45% (`age`) | +109% | markers, options |
| `trunk.15.mlp` | 16 | +62% | +37% | +200% | markers |
| `trunk.12.attn` | 16 | +34% | +18% | +163% | markers, options, question |
| `trunk.8.attn` | 15 (not `city`: +8%) | +66% | +8% | +1979% (`age`) | question, changed tokens, context, options |

The "Where it writes" column lists the roles where the component writes the most, depending on the pair (`localize.py`, column « rôles principaux » (main roles)).

For `trunk.8.attn`, the share is small in the pairs where the transfer to the question happens elsewhere or has no reason to happen: `city` (+8%), `ask_drink` (+12%), `ask_day` (+10%).

**Heads.**
- **Head 6 of attention 10** (`trunk.10.attn.h6`) is a candidate in the 16 pairs, with a median share of +56%. It stays between +30% and +97% of Δm in 15 pairs; in the 16th (`age`), it is −45%.
- **The other recurring heads** weigh clearly less, and their sign varies with the pair:

  | Head | Candidate in | Median share |
  |---|---|---|
  | `trunk.10.attn.h11` | 14 pairs | +19% |
  | `trunk.12.attn.h12` | 13 | +15% |
  | `trunk.8.attn.h7` | 12 | +21% |
  | `trunk.12.attn.h13` | 12 | +18% |
  | `trunk.8.attn.h13` | 12 | +13% |
  | `trunk.8.attn.h12` | 11 | +15% |
  | `trunk.10.attn.h3` | 11 | +12% |

  The heads of attention 8 share the transfer to the question, without a dominant head.
- **In the convolution layers and the MLPs of the trunk**, several components are candidates in 15 or 16 pairs but change sign depending on the pair. For example, `trunk.4.mlp` (median share +62%, at the changed tokens) goes down to −235% in one pair.

### First order versus conductance (task 2.7)

Produced by `localize.py` (`outputs/localization.md`, « Premier ordre contre conductance » (first order versus conductance)). The first order of a component is $g(a) \cdot (X(a) - X(b))$, where $g(a)$ is the gradient at a.

| Measure | Layers | Heads |
|---|---|---|
| Sign agreement (components where \|C\| ≥ 1e-4) | from 53% to 89% | from 61% to 91% |
| Spearman rank correlation | from 0.16 to 0.82 | from 0.23 to 0.96 |
| Recall of the candidates among the K largest \|first order\| | from 73% to 100% | from 30% to 92% |
| Recall of a random draw, for comparison | from 67% to 100% | from 6% to 74% |

The first order can also be summed over a complete cut. We then obtain the linear approximation of Δm made from that state, which would be 100% if it were exact. On the 14 pairs where |Δm| ≥ 1:

| Cut | Linear approximation of Δm |
|---|---|
| Embedding | from −173% (`fever`) to +54% (`weight`) |
| Trunk output | from +2% to +80% |
| Markers | from +32% to +109% |

For `age` and `basket`, it is +1633% and −266% at the embedding.

- **At the level of layers, the first order does no better than chance at finding the candidates.** This is because there are 24 to 36 candidate layers out of 36.
- **At the level of heads, it does clearly better than chance, without being reliable.** It finds from 30% (`cancel`) to 92% of the candidate heads.
- **It strongly underestimates large conductances.** For `sky`, attention 10 carries 97% of Δm in conductance, versus 23% at first order; for `head.0.mlp`, it is 88% versus 36%.

## Status of the exit criteria

| # | Criterion | Status | Evidence |
|---|---|---|---|
| 1 | At least 15 aligned pairs, at least 8 inversions, including at least one JSON and one on the question alone | met | 16 aligned pairs, 10 inversions, including 2 JSON (`order`, `subscribed`) and 2 on the question (`ask_drink`, `ask_day`). Even counting only the inversions in the expected direction, 8 remain. `verify.py`, `[OK] jeu de paires` (set of pairs). |
| 2 | (a) = (c) bit for bit on MPS | met | 32 cases out of 32, with and without hooks. `[OK] non-intrusion`. |
| 3 | Endpoints of the path bit-identical to the passes with gradient | met | 32 endpoints out of 32. `[OK] extrémités du chemin exactes` (exact path endpoints). |
| 4 | Completeness to 1% on each cut, N ≤ 2048 | met | Worst deviation 9.2e-3 (`payment`, N = 256); maximal N 1024 (`basket`). `[OK] complétude` (completeness). |
| 5 | Sum of the heads = layer to within 1e-3 · \|Δm\| | met | Worst deviation 3.7e-5. `[OK] somme des têtes` (sum of the heads). |
| 6 | Metric reading exact at the last layer | met | 32 cases out of 32. `[OK] lecture de la métrique` (metric reading). |
| 7 | Flow maps, rankings, candidates and synthesis produced by script | met | `localize.py` writes `outputs/localization.md` (one section per pair and a synthesis) and `outputs/hypotheses.json`. |
| 8 | End-to-end verification without intervention | met | `uv run step_2/verify.py` ends with code 0, in 285 s then 278 s over two runs. The outputs of `localize.py` are identical from one run to the next. |

## Deviations and shortcuts

- **Descriptors added to the synthesis, without changing the rules.** `localize.py` reports more than the plan asked for, to make the synthesis readable despite too many candidates:
  - the median share;
  - whether a component keeps the same sign in all pairs;
  - the recall of a random draw;
  - the sum of the first order over a cut;
  - the dominant position;
  - the median flow map.

  These are measurements. The candidate rule (10%) and the tolerances were not modified after seeing the results.
- **Rows of the flow map.** In the trunk, the map shows only the input of each layer. The cut after the mixer (`resid_mid`) is omitted, because it equals the input of the next layer up to conservation. What the map does not show remains in the raw results, which contain the conductance of all cuts.
- **Metric reading limited to the trunk.** It is defined for the states of the residual stream of the trunk, to which the final normalization then the head are applied. It is not defined for the intermediate states of the head.
- **Per-head output of the decision head recomputed.** `MultiheadAttention` does not expose it. The recomputation is taken from step 1, where it reproduces the real output to within 5.4e-7 in relative terms. Its effect on the sum of the heads is measured (at most 3.7e-5 × |Δm|, all layers combined).
- **Accumulation in float64 on CPU.** Each step is computed in float32 on MPS, reduced by position on MPS, then transferred and summed in float64. The rounding of the sum over 1024 steps thus remains negligible compared with the integration error.
- **Inversions counted regardless of their direction.** Criterion 1 counts the sign changes of the metric. Two inversions go in the reverse direction of human expectation. The criterion remains met if they are excluded.
- **Duration estimate.** The first version of the docstring of `verify.py` announced 15 to 20 minutes, based on a pass probed at 80–97 ms and the assumption that pairs would often require more than 128 steps. The pass measured in the loop costs about 62 ms, and almost all pairs converge from N = 128. The docstring was corrected.

## Surprises

- **The relay goes through the question.** Before reaching the markers, the difference is copied by attention 8 onto the word of the question that corresponds to the changed fact (11 pairs out of 14 with a context change). Only attention 10 then brings it to the markers. One could have expected the markers to read the context directly.
- **Attention 10 and its head 6 are common to all pairs.** Attention 10 carries at least 86% of Δm in the 16 pairs. Its head 6 carries from 30% to 97% of it in 15 pairs.
- **The 10% rule is not selective.** It retains 24 to 36 layers out of 36: most layers are traversed by the difference and therefore have a conductance of more than 10%. The rule treats the components as a partition of Δm, which they are not (the plan noted this, without drawing this consequence).
- **The metric reading lags behind the flow map.**
  - After attention 10, the markers already carry 28% to 77% of Δm, but the head reads only 0% to 20% of it.
  - It reads half of it only at the input of layer 15, or at the output of the trunk.
  - The difference is therefore at the markers before being in the form the head can read. Layers 11 to 15 (attentions 12 and 14, MLPs 14 and 15) transform it.
- **The first order is very far from Δm.** Linearized at the embedding, the model predicts between −173% and +54% of Δm depending on the pair. Even at the markers, the prediction ranges from +32% to +109%. The finding of step 1 (gradients are local) is confirmed at the scale of a real change.
- **The pairs with small |Δm| are made of large compensations.** For `age` (Δm = −0.069), the changed tokens carry +1964% of Δm at the input of layer 9, compensated by other positions. For `basket` (Δm = −0.452), the question carries −801% right after attention 8. These are two of the three pairs where the model does not follow the human answer. The third, `weight` (|Δm| = 1.7), follows the common relay without compensation of that order. Observation made on these 2 pairs only.
- **Convergence is slower than expected for some pairs.**
  - For `basket` and `payment`, doubling N divides the error only by 1.4 to 2.1, instead of 4 for a smooth integral.
  - One possible explanation, not verified: the ReLUs of the decision head make the gradient discontinuous along the path. For a discontinuous integrand, the trapezoidal rule converges only as 1/N.
  - The fact that the worst conservation deviation lies at the ReLU MLP of the head in 9 pairs out of 16 points in this direction, without proving it.
- **The computation is three times faster than expected**: about 280 s in total.

## Open questions

- **What does attention 8 read, and from where?** The transfer to the word of the question suggests a matching between the question and the context. But the position a head reads from is outside the scope of the step: we only know where it writes.
- **The `subscribed` case.** Right after attention 8, the dominant position there is the word `false` in the text of an option, and not the question. Is the JSON boolean compared with the option text? Observation made on a single pair.
- **Which selection rule for step 3?** The 10% rule does not shorten the list enough. Several leads are possible:
  - start from the transfers of the flow map (attentions 8, 10, 12, 14);
  - start from the stable components;
  - rank the heads within each transfer layer.

  The choice belongs to the plan of step 3.
- **How to handle the pairs with small |Δm|** (`age`, `basket`)? Their attributions are dominated by compensations, and the percentage shares there are not comparable to those of the other pairs.
- **Do the ReLUs explain the slow convergence?** It could be checked by locating the jumps of the gradient along the path. It is outside the criteria: not done.
- **The explanation of an isolated decision, without a counterfactual,** remains open. It requires a "neutral" reference input, whose choice cannot be validated at this stage.

## Implications for step 3

- **Where to intervene first.** The attributions point to a three-stage relay, to be tested by interventions from a to b:
  1. the output of attention 8 at the word of the question, or the residual stream at that position, between layers 9 and 10;
  2. the output of attention 10 at the markers and the option text, and in particular its head 6;
  3. attentions 12 and 14 and MLPs 14 and 15 at the markers, as well as the MLP of the first layer of the head.

  These are attribution hypotheses, not causal facts.
- **Granularity.**
  - **Position.** The roles and the dominant position are enough to designate the positions: changed tokens, word of the question, marker of the *true* option. These positions are computed for each input, from the structure of the sequence and the conductance, never fixed by hand.
  - **Head.** This level is useful only for attention 10, where head 6 dominates. At attention 8, the transfer is spread across several heads.
- **Common mechanism or pair-specific one.** Several elements of the relay recur from one pair to another, which suggests a common mechanism:
  - On the 14 pairs where |Δm| ≥ 1, the markers receive the difference through attention 10, then through attentions 12 and 14. This includes `weight`, where the decision goes in the reverse direction of expectation.
  - The transfer to the question through attention 8 is the rule in 10 of the 12 pairs of this group where the context changes. The exceptions are `sky` and `subscribed`.
  - The two pairs with small |Δm| depart from the relay through large compensations.
- **The first order is not enough for preselection.** At the level of layers, it does no better than chance. At the level of heads, it misses up to 70% of the candidates. Conductance costs about 8 s per pair: it can be recomputed for any new pair of step 3.
- **Comparison values.** For each pair and each component, `outputs/hypotheses.json` gives the attributed share of Δm. Step 3 will be able to compare the measured effect of an intervention with this share.
