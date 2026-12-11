# Step 3 — Causal validation

The concepts used here are explained in [noob-en.md](noob-en.md). The details of the step (tasks, design decisions, hypotheses fixed in advance) are in [doc/PLAN.md](../doc/PLAN.md#étape-3--validation-causale-fait).

## Objective

Turn the hypotheses of step 2 into facts, or refute them, through **interventions**: during the computation on one input, we replace what a component writes with what it writes on the other input of the pair, and we look at what happens to the decision.

Two measurements per intervention, as a share of $\Delta m = m(a) - m(b)$:

- **denoising** $D(U) = \frac{m(b \leftarrow a \text{ on } U) - m(b)}{\Delta m}$: the share of Δm that U is sufficient to restore in b;
- **noising** $N(U) = \frac{m(a) - m(a \leftarrow b \text{ on } U)}{\Delta m}$: the share of Δm lost when U takes, in a, its value from b.

We measure them for each component at each position role, for each head, and for each cell of the residual stream. We then test two sets of units: H2, the hypothesis of step 2, and H3, chosen from the measured effects by a rule written before any result. For each of them, we measure necessity, sufficiency and specificity, on the set of step 2 (selection) and on a set of new pairs (test).

### Exit criteria

Taken from [doc/PLAN.md](../doc/PLAN.md#critères-de-sortie-de-létape-3), without revision. A refuted hypothesis is a result, not a failure of the step.

1. The test set has at least 12 aligned pairs, of which at least 8 flip the decision, at least one with a JSON context and at least one where only the question changes. It was written before any intervention result.
2. On MPS, the copied loop reproduces the outputs of the API bit for bit, for each case of both sets.
3. On all pairs, the interventions are bit-exact: with the current value, for each component and each cut; on each complete cut, in both directions; on the entire universe of units.
4. D and N are measured for each unit, each whole component and each cell of the residual stream, on all pairs of both sets.
5. Conductance is recomputed with completeness held within 1% of |Δm| on each cut, and compared with the effects.
6. For H2 and H3, on both sets, we measure: necessity, sufficiency, reproduction and inversion rates, specificity against 100 random sets, and the share of the model.
7. Predictions P1 to P4 and the counterfactual localization are evaluated by script.
8. Each script of the step runs end to end, without manual intervention. `report.py` fails if a result is missing.

## Reproducing

From the project root, in this order:

```bash
uv sync                          # exact versions from uv.lock
uv run step_3/verify.py          # test set, exactness of interventions; exit code 1 if a criterion fails (234 s)
uv run step_3/effects.py         # D and N of each unit and each cell, outputs/effects/<id>.json (3,165 s)
uv run step_3/conductance.py     # conductance per unit and per cell, outputs/conductance/<id>.json; code 1 if completeness is not met (526 s)
uv run step_3/circuits.py        # ranking, H3, curves, measurements of H2 and H3, outputs/circuits.json (1,191 s); after effects.py
uv run step_3/report.py          # outputs/validation.md and validation.json; code 1 if a result is missing (3 s)
```

The durations are compute times measured by `time.perf_counter`, which does not advance while the machine is asleep. The laptop went to sleep during `effects.py`, which took 13 h of wall-clock time for 53 min of computation. The result does not depend on it.

All figures in this document come from these commands, on the 35 pairs of `cases.py` (16 selection, 19 test), unless stated otherwise. The full tables are in `outputs/validation.md`.

## Environment

| Item | Value |
|---|---|
| Machine | Apple M1 Pro, 32 GB, macOS 26.4.1 |
| Python, torch, transformers | 3.13.13, 2.15.0, 5.22.1 |
| Model | `LiquidAI/d1-omni-600M`, revision `02b55d7076f15129e59ab3f94783f32c4b088674` |
| Device | MPS, float32 (conductances accumulated in float64 on CPU) |

No dependency was added.

## Files

| File | Role |
|---|---|
| `cases.py` | The two sets of pairs, as data: `SELECTION` (the 16 pairs of step 2, copied) and `TEST` (19 new pairs). |
| `hypotheses.py` | H2, the predictions P1 to P4, the threshold of the H3 rule and the settings of the set measurements, as data, written before any result. |
| `instrument.py` | Loading, serialization and annotation (taken from step 2), **copied trunk loop** with a function `at(nom, valeur)` (name, value) at each named point, hooks for the points inside modules, lists of cuts, components and heads. |
| `interventions.py` | Roles and alignment (taken from step 2), source values, replacement by mask, D and N with the exact shortcut, universe of the 216 units, necessity and sufficiency of a set, random sets. |
| `attribution.py` | Conductance from step 2, duplicated and reduced, plugged into the copied loop. |
| `verify.py` | Tasks 3.1 and 3.2: test set, loop = API, exactness of interventions. Writes `outputs/verify_report.json`. |
| `effects.py` | Task 3.3: individual effects. Writes `outputs/effects/<id>.json`. |
| `conductance.py` | Task 3.4: conductance per unit and per cell. Writes `outputs/conductance/<id>.json`. |
| `circuits.py` | Task 3.5: ranking, H3, curves N(k) and S(k), measurements of H2 and H3. Writes `outputs/circuits.json`. |
| `report.py` | Task 3.6: predictions, tracing, localization, comparisons, rankings, sets, criteria. Writes `outputs/validation.md` and `outputs/validation.json`. |

## Results

### 1. The test set (task 3.1)

Produced by `verify.py`.

The 19 pairs of `TEST` cover domains absent from the selection: transport, animals, weather, flight, allergy, device, medical test, heads or tails, login, refund, color, language, office, account, water, sleep, milk, price, refrigerator.

- **Size and variety.** 19 aligned pairs, from 36 to 50 tokens. 5 have a JSON context (`flight`, `charging`, `login`, `ask_office`, `locked`) and 3 change only the question (`ask_color`, `ask_language`, `ask_office`).
- **Inversions.** 12 pairs out of 19 flip the decision.
- **Difficult pairs.** `fridge` ("The fridge is full." versus "empty.", question "Is there food in the fridge?") goes in the wrong direction: Δm = −1.60. `price` (50 versus 500 dollars, "less than 100 dollars?") has a small gap: Δm = +0.73.
- **Δm.** All pairs of both sets have |Δm| ≥ 0.01. The smallest is `age` (selection), with Δm = −0.069.

**Precedence.** The set was written, then probed only for alignment and for m(a) and m(b), before any intervention script existed. A single modification followed the probe. The pair `login` was not aligned ("success" and "failure" do not have the same number of tokens), which is a data error: its two words became "ok" and "error", chosen on tokenization alone. No aligned pair was removed.

### 2. Entry point and exactness of interventions (task 3.2)

Produced by `verify.py`, on the 70 cases (35 pairs × 2 inputs).

| Check | Count | Result |
|---|---|---|
| Copied loop = API, without hooks and with read hooks | 70 cases | bit-identical |
| Intervention with the current value, for each of the 81 replaceable points, on a and on b | 5,670 | bit-identical metric |
| Intervention on each of the 39 replaceable complete cuts, in both directions | 2,730 | metric of the other input, bit for bit |
| Intervention on the universe of the 216 units, in both directions | 70 | metric of the other input, bit for bit |
| The 6 roles form a partition of the positions | 35 pairs | yes |

A consistency check comes from `effects.py`. Restoring the embedding of the modified tokens alone (`trunk.0.resid_pre`, role `modifiés`, "modified") gives D = N = 1, exactly, in all 35 pairs.

**The point `head.{j}.resid_mid` is not replaceable.** The first run of `verify.py` showed it: replacing it entirely did not give back the metric of the other input. This point is read by a pre-hook at the input of `norm2`. But in the PyTorch layer of the head (`TransformerEncoderLayer`, normalization first), the stream is used twice: `x = x + ff(norm2(x))`. The pre-hook only replaces the input of `norm2`, not the `x` of the addition. This is the same reason that forced us to copy the trunk loop.

No intervention of the step uses this point. It is therefore declared read-only (`instrument.read_only_points`), and `interventions.run` refuses to replace it. It is still read for the completeness of conductance, where reading is exact. The 39 other complete cuts, including `head.{j}.resid_pre`, `head.{j}.resid_post` and `head.markers`, pass the check.

**The exact shortcut.** An intervention whose source value is bit-identical to the current value is not recomputed. It avoided 9,626 of the 119,522 interventions of `effects.py`, that is, 8%. It only helps in the first layers: the trunk has no causal mask and its convolution is centered, so the difference reaches all positions from attention 2 onward.

### 3. The predictions of step 2

Produced by `report.py` (function `evaluate`), from the effects of `effects.py`. Medians over the relevant pairs. The four predictions had been written in the plan before the first result.

| | Prediction | Selection | Test |
|---|---|---|---|
| P1 | At the input of layers 9 and 10, restoring the question restores more than restoring the modified tokens (pairs where the context changes) | question 71% and 71%, modified 4% and 6% (14 pairs): **confirmed** | question 80% and 79%, modified −10% and −11% (16 pairs): **confirmed** |
| P2 | At the input of layer 11, restoring the markers restores at least 50% | 65%: **confirmed** | 60%: **confirmed** |
| P3 | Among the 16 heads of attention 10, head 6 has the largest D at the markers | h6 38%, then h3 7%: **confirmed** | h6 47%, then h11 5%: **confirmed** |
| P4 | At the input of layer 8, restoring the modified tokens restores at least 50% | 77%: **confirmed** | 65%: **confirmed** |

The relay described by the attribution of step 2 is therefore confirmed by intervention, and it is found again on new pairs. The difference is first carried by the modified tokens. Attention 8 then carries it to the question, then attention 10 to the markers, and above all its head 6.

### 4. Tracing the residual stream and counterfactual localization

Produced by `effects.py` and `report.py`. Median D when we restore the residual stream at the positions of a single role, at the input of the indicated layer ("output": output of the trunk). Full tables, in D and in N, in `outputs/validation.md`.

| Cut | Modified (sel. / test) | Question (sel. / test) | Options (sel. / test) | Markers (sel. / test) |
|---|---|---|---|---|
| trunk.0 (embedding) | 100% / 100% | 0% / 0% | 0% / 0% | 0% / 0% |
| trunk.5 | 98% / 98% | 2% / 4% | 0% / 0% | 0% / 0% |
| trunk.6 (after attention 5) | 82% / 69% | 27% / 35% | 1% / 1% | 0% / 1% |
| trunk.8 | 77% / 65% | 35% / 38% | 1% / 1% | 0% / 0% |
| trunk.9 (after attention 8) | 8% / −3% | 62% / 71% | 8% / 6% | 1% / 1% |
| trunk.11 (after attention 10) | −2% / −1% | 13% / 1% | 31% / 38% | 65% / 60% |
| trunk.13 (after attention 12) | 0% / 0% | 3% / −1% | 5% / 6% | 84% / 91% |
| output | 0% / 0% | 0% / 0% | 0% / 0% | 98% / 100% |

What this table shows:

- **The transfer to the question happens in two stages.** Attention 5 already does part of it: the question goes from 2–4% to 27–35% of D. Attention 8 does most of it. Step 2 had only flagged attention 8.
- **The shares do not add up.** At the input of layer 8, restoring the modified tokens still restores 77% / 65%, whereas the question already restores 35% / 38%. Restoring the modified tokens indeed lets attention 8 read them again: a D effect is not a share of a sum.
- **The options also carry part of the difference**, after attention 10: 31% / 38% at the input of layer 11. This is no longer the case after attention 12.

**Counterfactual localization** (`report.py`, function `localization`), for each pair. We identify two cuts:

- "leaves": the first cut where restoring the modified tokens alone restores less than 50%;
- "reaches": the first cut where restoring the markers alone restores at least 50%.

| | Leaves, median | Reaches, median | Same cut as conductance: leaves | Same cut: reaches |
|---|---|---|---|---|
| Selection | trunk.9 (after attention 8) | trunk.11 (after attention 10) | 7 out of 16 | 9 out of 16 |
| Test | trunk.9 | trunk.11 | 10 out of 19 | 10 out of 19 |

The median gap between intervention and attribution is 0 cuts in both sets and for both landmarks. When it is not zero, it most often goes in the same direction:

- attribution makes the difference leave the modified tokens earlier, at trunk.6, whereas intervention makes it leave between trunk.8 and trunk.11 (`sky`, `weight`, `allergy`, `water`, `baby`, `train`, `refund`);
- attribution makes it reach the markers later, at trunk.13, whereas intervention makes it reach them at trunk.11 (`door`, `light`, `ask_drink`, `pet`, `rain`, `allergy`, `water`).

The first gap is explained by the non-additivity seen above. Conductance divides Δm among the positions, whereas D measures what the rest of the computation can still read. The pairs where only the question changes leave at trunk.10 or trunk.11: their modified tokens are in the question, from where attention 10 carries the difference directly to the markers.

### 5. Individual effects: components, units, heads

Produced by `effects.py` and `report.py`. Medians over the pairs of each set.

**Whole components** (replaced at all their positions), with their conductance C (`conductance.py`). Excerpt; the 36 components are in `outputs/validation.md`.

| Component | N sel. / test | D sel. / test | C sel. / test |
|---|---|---|---|
| `trunk.10.attn` | 100% / 95% | 96% / 93% | 96% / 93% |
| `head.0.mlp` | 89% / 89% | 88% / 91% | 88% / 88% |
| `trunk.8.attn` | 71% / 51% | 79% / 60% | 66% / 44% |
| `trunk.15.mlp` | 51% / 48% | 80% / 83% | 62% / 64% |
| `trunk.4.mlp` | 40% / 58% | 58% / 69% | 62% / 52% |
| `trunk.10.mlp` | 40% / 35% | 63% / 58% | 53% / 47% |
| `trunk.14.mlp` | 39% / 41% | 56% / 60% | 49% / 47% |
| `trunk.14.attn` | 29% / 27% | 48% / 57% | 36% / 43% |
| `trunk.0.mlp` | 27% / 23% | 53% / 66% | 54% / 46% |
| `trunk.5.attn` | 13% / 27% | 27% / 40% | 23% / 49% |
| `trunk.1.mlp` | −1% / 1% | 2% / 3% | 24% / 14% |
| `trunk.2.mlp` | 0% / 3% | 9% / 14% | 26% / 31% |
| `trunk.3.mlp` | −2% / 1% | 5% / 6% | 14% / 24% |
| `trunk.6.conv` | −2% / 0% | 10% / −4% | 18% / 7% |
| `head.1.attn` | 1% / 1% | 0% / 0% | 0% / 1% |

- **Two bottlenecks.** Attention 10 and the first MLP of the decision head are each, on their own, almost entirely necessary (N from 89% to 100%) and almost sufficient (D from 88% to 96%), on both sets.
- **Attribution artifacts.** The MLPs of layers 1 to 3 and convolution 6 have a conductance of 7% to 31%, but an intervention effect of roughly zero (N ≤ 3%, D ≤ 14%).
- **D often exceeds N** in the lower layers (`trunk.0.mlp`: D 53% / 66%, N 27% / 23%). Restoring their output is enough to steer the rest. On the other hand, neutralizing it loses little, because the embedding of the modified token remains in the stream and the rest of the computation reads it again: there is **redundancy**.

**Component × role units.** The top 20 of the H3 ranking are in `outputs/validation.md`. The 8 units of H2 are at ranks 1, 3, 4, 5, 6, 7, 14 and 16 out of 216:

- `head.0.mlp@marqueurs` (median N 89% on the selection);
- `trunk.10.attn@marqueurs` (50%);
- `trunk.15.mlp@marqueurs` (49%);
- `trunk.14.mlp@marqueurs` (39%);
- `trunk.8.attn@question` (38%);
- `trunk.14.attn@marqueurs` (30%);
- `trunk.12.attn@marqueurs` (15%);
- `trunk.10.attn@options` (13%).

The ranking includes other high units that are not in H2. They are mostly units at the modified tokens, in the lower layers: `trunk.4.mlp@modifiés`, at rank 2 (N 57% / 44%, D 55% / 70%), and `trunk.0.mlp@modifiés`, at rank 9.

**Heads.** Head 6 of attention 10 clearly dominates: N 58% / 70% and D 54% / 74% over all its positions. At the markers, its D is 38% / 47%. The following heads are much weaker: `trunk.10.attn.h11` (N 22% / 15%), `trunk.8.attn.h13` (17% / 10%), then several heads between 7% and 10%. No head of attention 8 reaches 20% on its own, either in N or in D. Its effect is spread over several heads (h13, h12, h4, h7).

### 6. Attribution versus intervention

Produced by `report.py` (functions `compare` and `top_recall`), from `effects.py` and `conductance.py`.

Conductance is recomputed by the duplicated code of step 2. On `sky`, it reproduces the values of step 2 to the last displayed digit (97.27% for `trunk.10.attn`, 88.23% for `head.0.mlp`). Completeness is held within 1% on the 41 complete cuts of the 35 pairs, with a maximum gap of 0.92% (`payment`). It took 128 steps for 28 pairs, 256 for 5, 512 for `price` and 1024 for `basket`.

We compare, pair by pair, the conductance with the N or D effect of the same objects, then take the median over the pairs. Three measures:

- sign agreement, on the elements whose two values both exceed 1e-4 in metric units;
- Spearman's rank correlation;
- top-10 recall: the share of the 10 largest |effects| that are also among the 10 largest |conductances|.

| Objects | Sign agreement (N; D) | Spearman (N; D) | Top-10 recall (N; D) |
|---|---|---|---|
| Whole components (36) | 82–83%; 82–83% | 0.68–0.70; 0.74–0.77 | 70%; 70–80% |
| Component × role units (216) | 68–70%; 70% | 0.50–0.54; 0.55–0.58 | 60–70%; 70% |
| Whole heads (96) | 67–68%; 71–73% | 0.56–0.58; 0.55–0.64 | 60%; 60% |
| Heads × role (576) | 65–67%; 67–69% | 0.40–0.44; 0.46–0.48 | 50%; 60% |
| Cells of the residual stream (17 × L) | 70–71%; 69–70% | 0.51–0.54; 0.49–0.51 | 80–90%; 80% |

Each range combines both sets. Attribution ranks whole components well. For them and for units, agreement is slightly better with D than with N. It decreases as we go down in granularity, down to ρ ≈ 0.45 for heads at a single role. Depending on the level, 17% to 35% of the significant elements have opposite signs between conductance and intervention.

### 7. The sets H2 and H3

Produced by `circuits.py` and `report.py`. **H3 has 77 units** out of 216. It is the shortest prefix of the ranking whose median sufficiency on the selection reaches 80% (it equals 80.2% there).

| | Units | Set | N | S | Reproduction | Inversion | Median p | p ≤ 0.05 | Random N | Share of the model |
|---|---|---|---|---|---|---|---|---|---|---|
| H2 | 8 | selection | 100% | 0% | 0 / 10 | 10 / 10 | 0.020 | 14 / 16 | 7% | 2.5% |
| H2 | 8 | test | 100% | 0% | 0 / 12 | 12 / 12 | 0.010 | 18 / 19 | 10% | 2.5% |
| H3 | 77 | selection | 100% | 80% | 9 / 10 | 10 / 10 | 0.010 | 15 / 16 | 5% | 31.4% |
| H3 | 77 | test | 100% | 72% | 10 / 12 | 12 / 12 | 0.010 | 18 / 19 | 12% | 31.4% |

N and S are medians over all pairs of the set. Reproduction and inversion are counted on the pairs with inversion. The p-value is empirical: $(1 + \#\{N(R) \geq N(H)\}) / 101$, over 100 random sets of the same size, drawn outside H with seed 0. "Random N" is the median, over the pairs, of the median N of these 100 sets.

**H2 is necessary, but not sufficient.**

- N(H2) ranges from 95% to 102% over the 35 pairs, and neutralizing H2 gives the decision of b in the 22 pairs with inversion.
- Its necessity is specific: p ≤ 0.05 in 32 pairs out of 35, and p = 1/101 (none of the 100 random sets does as well) in 18. The exceptions are `age` (p = 0.37), `basket` (0.33) and `fridge` (0.09), the three pairs with small or reversed |Δm|.
- On the other hand, S(H2) ranges from −3% to +17%: H2 alone does not reproduce the decision of a in any of the 22 pairs with inversion. **The hypothesis "H2 is the mechanism" is refuted** under the plan's definition of sufficiency. H2 correctly describes the mandatory passage of the difference. It does not contain what produces it, that is, the processing of the modified tokens in the lower layers.

**Necessity saturates near the output.**

- `head.0.mlp@marqueurs` alone has a median necessity of 89%. The first 4 units of the ranking have 99%, the first 8 have 100%.
- Almost any set that contains the late writes at the markers is therefore "necessary". N does not discriminate between sets; sufficiency does.

**Sufficiency only appears with a complete chain.**

| first k units | 1 | 8 | 16 | 32 | 64 | 77 | 128 | 216 |
|---|---|---|---|---|---|---|---|---|
| Median S, selection | 0% | 0% | 1% | 4% | 51% | 80% | 90% | 100% |
| Median S, test | 0% | 0% | 1% | 6% | 65% | 72% | 84% | 100% |

S stays almost zero up to 32 units, then rises between 40 and 77 units. This is the signature of a serial mechanism: as long as one link of the chain, from the modified tokens to the markers, takes its value from b, the difference does not pass.

**H3 partly generalizes.**

- Its median sufficiency goes from 80% on the selection, where it was chosen, to 72% on the test.
- Its reproduction goes from 9 / 10 to 10 / 12.
- From one pair to another, its sufficiency varies a lot. On the test, it ranges from 4% (`flight`), 9% (`fridge`) and 25% (`locked`) to 146% (`rain`). On the selection, the extreme values (816% for `age`, 319% for `basket`) come from the pairs with small |Δm|.
- H3 covers 31% of the cells (component, position) of the model.

**The specificity of H3 is partly built in.** p ≤ 0.05 in 33 pairs out of 35. But H3 gathers the 77 units with the highest median necessity on the selection, and the random sets are drawn among the 139 others, which are the weakest. On the test, the ranking was not learned, but the strong units remain the same from one set to the other (section 5). This result therefore mainly says that the ranking transfers.

## Status of the exit criteria

| Criterion | Status | Evidence |
|---|---|---|
| 1. Test set (≥ 12 aligned pairs, ≥ 8 inversions, JSON, question only, written before) | met | 19 aligned pairs, 12 inversions, 5 JSON, 3 where only the question changes (`verify.py`). Precedence is recorded in section 1: the set was written and probed before the intervention scripts existed. |
| 2. Copied loop = API bit for bit | met | 70 cases out of 70, without hooks and with read hooks (`verify.py`). |
| 3. Interventions bit-exact | met for all points where we intervene, with a deviation from the text | Identity: 5,670 checks. Complete cuts: 2,730. Universe: 70 (`verify.py`). Deviation: the criterion says "each cut", but 39 cuts out of 41 are checked. The two cuts `head.{j}.resid_mid` cannot be replaced by a hook. They are declared read-only, and no intervention of the step uses them (section 2). |
| 4. D and N measured everywhere | met | 924 units (132 components and heads × 7), 17 × L cells and 17 × 6 cut × role per pair, all finite, on the 35 pairs (`effects.py`, checked by `report.py`). |
| 5. Conductance complete within 1% and compared | met | Maximum gap 0.92% over 41 cuts × 35 pairs (`conductance.py`). Comparison in section 6. |
| 6. H2 and H3 measured on both sets | met | Necessity, sufficiency, reproduction, inversion, 100 random sets and share of the model, for the 35 pairs (`circuits.py`). |
| 7. Predictions and localization evaluated by script | met | P1 to P4 confirmed on both sets. Localization for the 35 pairs (`report.py`). |
| 8. Each script runs end to end; `report.py` fails if a result is missing | met | The five scripts ran without intervention, with an exit code of 0. An effects file deliberately removed gives "Résultats manquants" ("Missing results") and code 1; once restored, code 0. |

## Surprises, deviations and shortcuts

- **H2 is not sufficient.** This is the main result of the step. The synthesis of step 2 described the relay, not its source. The units of the relay are indeed causal and at the top of the ranking. But sufficiency also requires the lower layers at the modified tokens, which the attribution of step 2 had mixed up with artifacts (MLPs 1 to 3).
- **Attention 5 takes part in the transfer to the question**, before attention 8 (section 4).
- **The point `head.{j}.resid_mid` cannot be replaced by a hook** (section 2). This is a finding about the instrumentation, discovered by the exactness check and resolved by declaring the point read-only. No tolerance was changed.
- **The endpoints of the conductance path** (passes with gradient) differ from the passes without gradient by at most 5.5e-5, relative to Δm. This is the change of computation path in gradient mode already described in step 1. Completeness is checked against the Δm of the path, as in step 2. The D and N effects are normalized by the Δm without gradient.
- **Normalized values explode when |Δm| is small**: S(H3) equals 816% for `age`, whose Δm = −0.069. As planned, these pairs remain in the sets and the summaries use the median.
- **Choices fixed in `report.py` and `hypotheses.py` before the effect results**, but absent from the plan. The significance threshold of sign agreement applies to both compared values. Top-10 recall and the "p ≤ 0.05" reading are added to help with reading.
- **No second full run** to check that the outputs are byte-for-byte identical, unlike step 2. A second run would cost 85 min. Determinism relies on steps 1 and 2, and on the 8,470 exact intervention checks of `verify.py`.
- **Out of scope, as planned.** The heads of the decision head one by one; zero or mean ablations; edges between components.

## Open questions

- **Why are 64 to 77 units needed for sufficiency?** There are two possible readings. Either the processing of the modified tokens is spread over many components of layers 0 to 9. Or the complement-based definition is demanding: replacing everything else with b also cuts the redundant paths. The edges of step 4 will make it possible to decide.
- **Do the pairs where H3 is poorly sufficient** (`flight` 4%, `fridge` 9%, `locked` 25%, `city` 30%, `order` 34%, `door` 37%) use another path? An observation on a few pairs, not a conclusion.
- **Which components are redundant backups?** They are those where D is large and N small, especially in the lower layers.
- **Heads 11 and 3 of attention 10** have a small effect of their own. Do they complement head 6 or duplicate it?
- **Is the output of the options after attention 10** (31% / 38% of D at the input of layer 11) read by the markers further on, or is it a side effect?
- **The explanation of an isolated decision, without a counterfactual**, has remained open since step 2.

## What this implies for step 4

- **Units with an established causal role**, on both sets:
  - `trunk.10.attn`, and above all its head 6, at the markers;
  - `head.0.mlp` at the markers;
  - `trunk.15.mlp`, `trunk.14.mlp` and `trunk.14.attn` at the markers;
  - `trunk.8.attn` at the question;
  - `trunk.4.mlp` and `trunk.0.mlp` at the modified tokens.
- **Attribution artifacts**: the MLPs of layers 1 to 3 and convolution 6. They have a conductance without an intervention effect.
- **The circuit must include the source.** The relay of step 2 is a mandatory passage, but a sufficient set must start from the modified tokens. Today it takes 77 units (31% of the model) for 72 to 80% median sufficiency. Step 4 must find, through interventions on paths (path patching), which edges really carry the difference, in order to reduce this set.
- **Necessity is not enough as a criterion.** It saturates as soon as a set contains the late writes at the markers. The causal graph must be validated by sufficiency or by path-specific effects.
- **Attribution can serve as a cheap preselection at the component level**, but not finer. At the component level, ρ ≈ 0.7 and top-10 recall is 70–80%. At the level of heads at a single role, ρ ≈ 0.45 and recall is 50–60%: intervention remains necessary at this granularity.
- **Granularity of the graph.** Component × role for the nodes, with heads where one of them dominates (attention 10, head 6). Attention 8 is spread over several heads and stays at the component level.
