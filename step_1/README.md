# Step 1 — Observability

The concepts used here are explained in [noob-en.md](noob-en.md). The details of the step (tasks, design decisions) are in [doc/PLAN.md](../doc/PLAN.md#étape-1--observabilité-fait).

## Objective

Make observable, without modifying it, the whole computation that leads from the input to the decision. For a textual yes/no input, we want to be able to:

- read the internal state of the model at each stage of the computation, knowing which token each position corresponds to;
- obtain the gradient of the decision with respect to each of these states;
- prove that this observation does not change what the model computes.

The step produces no interpretation. It provides the instruments and measures their precision.

### Exit criteria

Two criteria were revised during the step, by decision of the user (see [the revision in the plan](../doc/PLAN.md#critères-de-sortie-de-létape-1) and "Deviations and shortcuts" below).

1. For any textual yes/no input, all points of the catalogue are readable, with the annotation of positions.
2. For any textual yes/no input, the gradient of the decision metric is available, finite and non-zero at every read point.
3. *(revised)* The gradient plumbing is exact: at every point, the read gradient is bit-identical to the gradient obtained by perturbing that point. Finite differences are reported as a measurement, with no blocking threshold.
4. All coherence checks pass, with measured and documented tolerances.
5. *(revised)* On the reference device, reading is deterministic and bit-identical: the API alone (a), the API with all hooks (b) and the entry point without gradient (c) give the same outputs and the same activations.
6. *(revised)* The pass with gradient (d) deviates from the reference pass by less than the numerical noise measured between devices. The reported activations always come from the pass without gradient.
7. The verification script passes end to end, without manual intervention.

## Replay

From the project root:

```bash
uv sync                           # versions exactes de uv.lock
uv run step_1/verify.py           # toutes les vérifications ; code de sortie 1 si un critère échoue (~2 min)
uv run step_1/catalogue.py        # outputs/catalogue.md (quelques secondes)
uv run step_1/capture.py          # outputs/captures/ et outputs/capture_summary.json (~15 s)
uv run step_1/compare_pairs.py    # outputs/divergence.md (quelques secondes)
uv run step_1/fd_study.py         # outputs/fd_study.md (~7 min)
```

Each script is independent. All the figures in this document were produced by these commands, on the 8 cases of `cases.py`, unless stated otherwise.

## Environment

| Item | Value |
|---|---|
| Machine | Apple M1 Pro, 32 GB, macOS 26.4.1 |
| Python, torch, transformers | 3.13.13, 2.15.0, 5.22.1 |
| Model | `LiquidAI/d1-omni-600M`, revision `02b55d7076f15129e59ab3f94783f32c4b088674` |
| Reference device | MPS, float32 |
| Control device | CPU, float32 (same weights, copied to the CPU) |

No dependency has been added since step 0. The environment is recorded in each report and each capture (`instrument.environment`).

## Files

| File | Role |
|---|---|
| `cases.py` | The 8 working cases and the 3 pairs, as data (task 1.8). |
| `instrument.py` | Loading, serialization and annotation of positions, differentiable entry point, observation points, reading hooks, recomputations, storage. |
| `verify.py` | Replays tasks 1.1, 1.2, 1.5, 1.6 and 1.7, writes `outputs/verify_report.json` and evaluates the criteria. |
| `catalogue.py` | Generates `outputs/catalogue.md` from the loaded model (task 1.3). |
| `capture.py` | Full capture, saving, reloading without the model, time and memory (task 1.4). |
| `compare_pairs.py` | First raw view of the divergences between the cases of a pair. |
| `fd_study.py` | Study of finite-difference step sizes; justifies the step used in `verify.py`. |
| `outputs/` | All generated results. Nothing in it is written by hand. |

## Results

### Working cases and reference outputs (tasks 1.1 and 1.8)

The cases cover contexts in free text and in JSON, expected answers *yes* and *no*, cases where general knowledge plays a role (the sky) or not, and lengths from 36 to 51 tokens. The expected answer is that of a human reader. It is purely informative: no criterion depends on it.

Reference outputs on MPS (`verify.py`, report `devices.mps`). The decision metric is $z_\text{true} - z_\text{false}$; P(yes) $= \sigma(\text{metric} / T)$ with $T = 1.6663$.

| Case | L | P(yes) | Metric | Expected | Model's decision |
|---|---|---|---|---|---|
| `sky_blue` | 36 | 0.9974 | 9.904 | yes | yes |
| `sky_green` | 36 | 0.6486 | 1.021 | no | **yes** |
| `tea_not_coffee` | 38 | 0.4235 | −0.514 | no | no, narrowly |
| `coffee_not_tea` | 38 | 0.9617 | 5.369 | yes | yes |
| `fever_high` | 51 | 0.9912 | 7.863 | yes | yes |
| `fever_normal` | 51 | 0.9826 | 6.717 | no | **yes** |
| `refund` | 47 | 0.9985 | 10.799 | yes | yes |
| `password` | 40 | 0.0009 | −11.602 | no | no |

**Determinism.** For each case, 5 runs of the public API give bit-identical probabilities, on MPS as well as on CPU (`verify.py`, field `deterministic`).

### Differentiable entry point (task 1.2)

`instrument.forward` reuses `encode`, `model.encoder` and `model.head` as they are, and only rewrites the assembly of `_forward`. On MPS, its probabilities are bit-identical to those of `model.probabilities` for the 8 cases, and its logits to those read by hook in the API (`probs_a_eq_c`, `logits_b_eq_c`).

### Catalogue of observation points (task 1.3)

The catalogue is generated from the structure of the loaded model: [outputs/catalogue.md](outputs/catalogue.md). It counts **145 read points**:

| Group | Points per unit | Units | Total |
|---|---|---|---|
| Embedding | 1 | 1 | 1 |
| Trunk conv layer: `resid_pre`, `conv.bcx`, `conv.out_pre`, `mixer_out`, `resid_mid`, `mlp.hidden`, `mlp_out` | 7 | 10 | 70 |
| Trunk attention layer: `resid_pre`, `attn.q`, `attn.k`, `attn.v`, `attn.z`, `mixer_out`, `resid_mid`, `mlp.hidden`, `mlp_out` | 9 | 6 | 54 |
| Trunk output: `final_pre`, `final` | 2 | 1 | 2 |
| Head: `type_emb` | 1 | 1 | 1 |
| Head layer: `resid_pre`, `attn_in`, `attn_out`, `resid_mid`, `mlp.hidden`, `mlp_out`, `resid_post` | 7 | 2 | 14 |
| End of the head: `markers`, `scorer.hidden`, `logits` | 3 | 1 | 3 |

In addition, there are **10 recomputed quantities**, which no module exposes: the attention patterns of the 6 trunk attention layers, those of the 2 head layers, and the per-head output (`attn.z`) of the 2 head layers.

The residual stream states are not the output of any module. They are read at the input of the next module (for example `operator_norm`). To check their gradient, we perturb them at the output of the previous module; the catalogue column "Perturbé via" ("Perturbed via") indicates this.

### Capturing activations (task 1.4)

A capture contains the 145 read points, the 10 recomputed quantities and the 145 gradients. It is written to two files: a safetensors file for the tensors, a JSON file for the case, the environment, the annotated tokens, the probabilities and the metric. Reloaded without the model, it is bit-identical to the in-memory capture, for the 8 cases (`capture.py`, field `round_trip_identical`).

Costs measured on MPS (`capture.py`, average of 5 calls after one warm-up call, per case). Times vary by a few milliseconds from one run to the next.

| Measurement | Range over the 8 cases |
|---|---|
| Public API alone | 27 to 30 ms |
| Capture of activations | 32 to 36 ms |
| Capture of activations and gradients | 87 to 115 ms |
| Size of a capture | 65.0 MB (L = 36) to 92.5 MB (L = 51) |
| Size per token | 1.81 MB |
| Total of the 8 captures on disk | 582 MB |

Reading the activations costs 15 to 25% more time. Adding the gradients multiplies the time by 3.1 to 3.9 compared with the API alone, for a second forward pass and a backward pass.

The size grows almost linearly with L at these lengths. Only the 8 attention patterns, of shape (16, L, L), grow as L². According to the shapes in the catalogue, they weigh $8 \times 16 \times 4 \cdot L^2 = 512 \cdot L^2$ bytes, that is 1.3 MB out of 92.5 MB at L = 51. They would become the majority at around L ≈ 3,500 tokens. This is an extrapolation, not a measurement.

### Coherence checks (task 1.5)

There are 51 checks per case, that is 408 in total, and all of them pass (`verify.py`, field `coherence`).

- **42 checks per case are exact.** These are the identities that redo the same operation as the model: residual stream additions, chaining of layers, addition of `type_emb`, extraction at the markers, scorer, softmax. Their maximum deviation is **0**, bit for bit.
- **9 checks per case are relative.** They compare a recomputation done through a different path, with a tolerance of $10^{-5}$ in relative terms, about 80 times the precision of float32:

| Check | Checks | Maximum relative deviation |
|---|---|---|
| Recomputed trunk pattern, applied to v, equals `attn.z` | 48 | 1.0e-6 |
| Recomputed head attention equals `attn_out` | 16 | 5.4e-7 |
| P(yes) equals σ(metric / T) | 8 | 4.9e-7 |

The recomputed patterns are therefore faithful to the actual computation, with a margin of a factor of 10 below the tolerance.

### Gradients (task 1.6)

The gradient of the decision metric is obtained with `torch.autograd.grad`, in one backward pass, with respect to the 145 read points. The recomputed quantities are excluded, since they are not in the computation graph.

- **Presence.** The gradient is present, finite and non-zero at 1160 points out of 1160 (8 cases × 145 points).
- **Exact plumbing (blocking check).** At each point, we add a zero tensor declared differentiable, then compare its gradient to the gradient read by the hooks. They are bit-identical at 1160 points out of 1160. This proves that the tensor whose gradient we report is indeed the one flowing through the computation.
- **Finite differences (non-blocking measurement).** In the direction of the gradient, the expected derivative is the norm of the gradient. We estimate it with a centered finite difference, with a step that changes the metric by about 0.01 (`verify.py`):

| Measurement over 1160 points | Value |
|---|---|
| Median relative deviation | 4.0e-4 |
| 90th percentile | 1.6e-3 |
| Maximum | 4.3e-1 |
| Share of points below 1e-3 | 78.8% |
| Share of points below 1e-2 | 99.8% |

The per-case medians range from 1.7e-4 (`refund`) to 7.9e-4 (`password`). Two (case, point) pairs exceed 1e-2 and form the list of points "not smooth at the scale of the step" passed on to step 2. Both concern `head.1.attn_in`: 3.3e-2 on `sky_blue` and 4.3e-1 on `tea_not_coffee`.

**Choice of step** (`fd_study.py`, [outputs/fd_study.md](outputs/fd_study.md)). The step is expressed as a target change in the metric.

| Method | Median | Max | ≤ 1e-3 | ≤ 1e-2 | Worst point (case) |
|---|---|---|---|---|---|
| centered, change 0.001 | 2.0e-3 | 5.0e-2 | 35.7% | 88.2% | `trunk.7.mixer_out` (`password`) |
| centered, change 0.01 | 4.0e-4 | 4.3e-1 | 78.8% | 99.8% | `head.1.attn_in` (`tea_not_coffee`) |
| centered, change 0.1 | 1.2e-3 | 6.9e-1 | 42.6% | 94.7% | `head.1.attn_in` (`tea_not_coffee`) |
| centered, change 1 | 6.5e-3 | 7.4e-1 | 11.3% | 64.8% | `head.1.attn_in` (`tea_not_coffee`) |
| Richardson, change 0.1 | 7.3e-4 | 6.1e-1 | 62.8% | 99.4% | `head.1.attn_in` (`tea_not_coffee`) |

Three lessons:

- **The best step changes the metric by 0.01.** Below that, float32 rounding dominates. Above it, the curvature of the function does.
- **Even at the best step, the method has a floor.** One fifth of the points remain above 1e-3. A blocking threshold at 1e-3 is therefore not achievable in float32: this is what motivated the revision of criterion 3.
- **`head.1.attn_in` is the worst point at every step, except the smallest.** At step 0.1, it exceeds 1e-2 in all 8 cases. At step 1, so does `head.0.attn_in`. Its gradient is among the smallest in the catalogue: 20 to 500 times below the median, depending on the case (`verify.py` report, field `grad_norm`). A large displacement is therefore needed to change the metric by the target amount. A small gradient is not enough to explain it, however: `head.1.mlp_out`, whose gradient is even smaller, checks out well. The cause is not established (see "Open questions").

Richardson at step 0.1 does better than the centered difference at the same step, but worse than the centered difference at step 0.01. The error therefore does not reduce to the $s^2$ term alone that Richardson eliminates.

### Non-intrusion (task 1.7)

Four runs are compared per case and per device: (a) the API alone, (b) the API with the 145 reading hooks, (c) the entry point without gradient, with the hooks, and (d) the pass with gradient, with the hooks (`verify.py`, report `devices`).

**On MPS (reference), reading is bit-identical.** For the 8 cases, (a) = (b) = (c) on the probabilities, (b) = (c) on the logits, and (b) = (c) on the 145 read activations.

**On MPS, the pass with gradient (d) deviates slightly from (c):**

| Case | \|Δ metric\| (d) − (c) | \|Δ metric\| MPS − CPU |
|---|---|---|
| `sky_blue` | 1.1e-5 | 1.1e-5 |
| `sky_green` | 4.8e-7 | 2.4e-5 |
| `tea_not_coffee` | 6.9e-6 | 2.4e-6 |
| `coffee_not_tea` | 5.7e-6 | 1.8e-5 |
| `fever_high` | 2.0e-5 | 1.0e-5 |
| `fever_normal` | 6.7e-6 | 4.8e-7 |
| `refund` | 1.0e-5 | 1.9e-5 |
| `password` | 1.4e-5 | 5.1e-5 |
| **maximum** | **2.0e-5** | **5.1e-5** |

On P(yes), the deviation of (d) is at most 9.8e-7. In all 8 cases, the first point that differs, in the order of the computation, is `trunk.2.attn.z`, the output of the heads of the first attention layer; q, k and v are still identical there. It is therefore the attention computation itself that changes when gradient is active. The deviation then propagates to 125 points out of 145.

Criterion 6 compares the maximum of the left column (2.0e-5) with the maximum of the right column (5.1e-5). Case by case, the deviation due to the gradient exceeds the deviation between devices for `tea_not_coffee`, `fever_high` and `fever_normal`. The two deviations are of the same order: a few 1e-5 at most.

**On CPU (control), reading is not bit-identical.** Determinism and (b) = (c), activations included, hold for the 8 cases. However, (a) differs from (b) for 4 cases:

| Case | Maximum \|Δ P\| between (a) and (b) |
|---|---|
| `sky_green` | 6.0e-8 |
| `tea_not_coffee` | 3.0e-8 |
| `fever_high` | 4.7e-9 |
| `fever_normal` | 5.6e-9 |

The cause is identified: the API alone, run with the fast path of the transformer layers disabled (`torch.backends.mha.set_fastpath_enabled(False)`), gives back exactly (b), for the 8 cases. On CPU, the head's `nn.TransformerEncoderLayer` layer takes a fused kernel when no hook is attached; our hooks switch it to the normal path. On CPU, the pass with gradient (d) is bit-identical to (c), since the hooks already force the normal path there.

**Numerical noise.** For the same weights and the same input, the metric differs by at most 5.1e-5 between MPS and CPU (right column above). This is the measure of numerical noise retained for what follows.

### Raw view of divergences between pairs

`compare_pairs.py` compares the two cases of each pair, which differ by only one or two context tokens. For each residual stream state, it gives the maximum relative deviation $\|a_p - b_p\| / \|a_p\|$ over each group of positions: [outputs/divergence.md](outputs/divergence.md). These are raw observations, without causal interpretation.

| Pair | Modified tokens | Metrics | Decision flipped |
|---|---|---|---|
| `sky_blue` / `sky_green` | `Ġblue` → `Ġgreen` | 9.904 / 1.021 | no |
| `tea_not_coffee` / `coffee_not_tea` | `Ġtea` ↔ `Ġcoffee` | −0.514 / 5.369 | yes |
| `fever_high` / `fever_normal` | `39` → `36`, `2` → `8` | 7.863 / 6.717 | no |

Observations, valid for all three pairs:

- **After conv layers 0 and 1** (inputs of layers 1 and 2), the difference has spread to the rest of the context (0.05 to 0.20), but the question and the markers are still at 0.000. The convolution only mixes neighboring positions.
- **After attention layer 2** (input of layer 3), the question is affected: 0.012 to 0.116. The markers stay below 0.008.
- **The markers stay below 0.021 up to the input of layer 8.** After attention 8, they rise to 0.05–0.10 for the sky and drink pairs, and to 0.02 for the fever pair. After attention 10, they rise to 0.37–0.54 for the sky and drink pairs, and to 0.06–0.12 for the fever pair.
- **The fever pair moves little.** Its deviations at the markers remain smaller throughout the computation, as does the gap between its metrics (1.15, versus 8.88 and 5.88).

## Status of the exit criteria

`uv run step_1/verify.py` prints `[OK]` for each criterion and exits with code 0 (report `criteria`).

| Criterion | Status | Evidence |
|---|---|---|
| 1. Readable and annotated points | met | 4 structure checks per case (all points read, one annotation per position, segments present, one marker per option), on 8 cases of 36 to 51 tokens. |
| 2. Gradients present, finite, non-zero | met | 1160 points out of 1160. |
| 3. *(revised)* Exact plumbing | met | 1160 gradients out of 1160 bit-identical. Finite differences reported above. |
| 4. Coherence | met | 408 checks out of 408: 336 exact at 0, 72 relative below 1.0e-6 for a tolerance of 1e-5. |
| 5. *(revised)* Identical and deterministic reading on the reference | met | MPS: (a) = (b) = (c) bit for bit, activations included, and 5 identical runs, for the 8 cases. |
| 6. *(revised)* Pass with gradient within the noise | met | 2.0e-5 ≤ 5.1e-5 on the metric. |
| 7. End-to-end verification | met | Exit code 0, in 132 s, without intervention. |

"For any input" is established by construction rather than proven: the points, the positions and the segments are deduced from the structure of the model and of the sequence, with nothing specific to the cases. The checks, for their part, cover the 8 working cases.

## Deviations and shortcuts

- **Two revised criteria** (user decision, November 4, 2026). These are the bit-identity of the pass with gradient and the 1e-3 threshold on finite differences. The first is impossible on MPS without changing the model's default execution. The second is below the method's floor in float32. See [doc/PLAN.md](../doc/PLAN.md#critères-de-sortie-de-létape-1).
- **Two passes instead of one.** The reported activations and outputs come from the pass without gradient, identical to the API. The gradients come from a second pass, with gradient. They are therefore evaluated at a point that deviates from the reported activations by at most 2.0e-5 on the metric.
- **Finite differences in the direction of the gradient, rather than on a sample of coordinates** as task 1.6 planned. A single directional derivative tests the whole tensor at once, with a known expected value (the norm of the gradient). A sample of coordinates would mostly land on tiny derivatives, drowned in rounding.
- **Finite-difference step changed from 0.1 to 0.01** during the step, in light of `fd_study.py`.
- **(c) was only measured with the hooks attached.** The entry point without gradient and without hooks is not compared separately. On MPS, (a) = (b) shows that the hooks change nothing.
- **Catalogue different from the provisional catalogue in the plan.**
  - The shapes keep the batch dimension (1, …).
  - The trunk's `attn.v` and `attn.z` are stored flat, as (1, L, 512) and (1, L, 1024): splitting by head is only a change of shape.
  - The head has additional points (`attn_in`, `attn_out`, `resid_mid`, `mlp.hidden`, `mlp_out`, `type_emb`, `scorer.hidden`), and its per-head output is recomputed.
  - The metric is not a point of the catalogue: it is stored in the JSON of each capture.
- **Annotation segments.** There is only one `option` segment, accompanied by the option's label, instead of `option_false` and `option_true`. The labels come from the question, which remains valid for more than two options.
- **`fd_study.py` imports `attach_perturbation` from `verify.py`.** This is an import within the same step, allowed by the rules.
- **582 MB of captures** in `outputs/captures/`. They are regenerated in about fifteen seconds by `capture.py`. The project is not under version control; the day it is, this folder will have to be excluded.
- **The CPU is not the reference device,** as the plan anticipated in this case, since reading is not bit-identical on it.

## Surprises

- **Gradient mode changes the attention computation on MPS,** from the first attention layer onward, while nothing else changes. This was the main risk anticipated for the CPU; it materialized on MPS.
- **On CPU, a simple reading hook changes the computation of the head,** through the switch away from the fast path. The deviation is tiny (at most 6e-8 on P), but it is enough to break bit-identity.
- **The model gets 2 "trivial" cases out of 8 wrong:**
  - `sky_green` (P(yes) = 0.65, already seen in step 0);
  - `fever_normal` (P(yes) = 0.98 for 36.8 °C).

  It answers *no* to `tea_not_coffee` only narrowly (0.42). Going from 39.2 °C to 36.8 °C only lowers the metric by 1.15.
- **Information from the context reaches the markers only late.** They are barely affected up to layer 8, and the difference only becomes large there after attentions 8 and 10.
- **The model is clearly nonlinear at the scale of a real change.** With a step that changes the metric by 1, only 64.8% of the points have a finite difference within 1e-2 of the gradient.

## Open questions

- **Why is `head.1.attn_in` so poorly verified by finite differences?** Hypothesis: the path starting from it goes through the attention softmax and the head's ReLU, unlike the one from `head.1.mlp_out`. This is not tested. The question matters for step 2: a gradient-based attribution will be unreliable there.
- **Which kernel does PyTorch choose for attention in gradient mode on MPS?** PyTorch's code was not inspected. It is not blocking: the reported activations come from the pass without gradient.
- **Numerical noise is only measured between MPS and CPU, on 8 cases.** Other sources are not measured: float16, batching and padding, other versions of torch.
- **Does the model read the question as being about the context or about the world?** The question comes from step 0. The errors on `sky_green` and `fever_normal` show that the context does not always win. It is not the role of step 1 to answer it.

## Implications for step 2

- **Significance threshold.** An effect on the metric below the measured noise (5.1e-5) cannot be distinguished from rounding. In practice, we will not interpret any effect below **1e-4** on the metric, about twice the noise. The metrics of the cases range from −11.6 to 10.8: this threshold is not limiting for effects on the order of one unit.
- **The gradients are exact, but local.** The plumbing is guaranteed bit for bit. However, the slope only approximately predicts the effect of a realistic change (64.8% of points within 1e-2 for a change of 1 in the metric). Attributions derived from gradients will therefore only be hypotheses, to be validated by interventions in step 3. They should be treated with particular caution at the head's attention inputs (`head.0.attn_in`, `head.1.attn_in`), listed as not smooth.
- **No need to store everything.** A full capture with gradients costs about 0.1 s and 1.8 MB per token. Recomputing on demand is cheaper than storing: 100 cases of 50 tokens would take about 9 GB. We will be able to capture everything in memory, case by case, and store only what is useful. The L² patterns will only weigh in beyond a few thousand tokens.
- **Where to look first.** According to the raw view, information from the context reaches the question through attention 2 and only really reaches the markers after attentions 8 and 10. The conv layers only propagate it to neighbors. Trunk attention layers 8 and 10, then the head, are the first candidates. The raw view does not yet say which of these changes matter for the decision: that is precisely the subject of step 2.
- **Other pairs are needed.** Only one pair out of three flips the decision (`tea_not_coffee` / `coffee_not_tea`). The cases on which the model is wrong (`sky_green`, `fever_normal`) are interesting in themselves, but must not be confused with cases where it succeeds. Step 2 will need more counterfactual pairs whose decision flips, built as data and analyzed with nothing specific to one case.
- **Reusable tools.** By duplication into `step_2/`, as the rule requires: `instrument.run` (activations and gradients), `annotate` (role of each position), `observation_points` (catalogue) and `attach_perturbation` (perturbation of a point, the basis of future interventions).
