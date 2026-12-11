# Step 4 — Circuit and causal graph

The concepts used here are explained in [noob-en.md](noob-en.md). The details of the step (tasks, design decisions, predictions fixed in advance) are in [doc/PLAN.md](../doc/PLAN.md#étape-4--circuit-et-graphe-causal-fait).

## Objective

Assemble the components whose effect was measured in step 3 into a **circuit** (a finite set, common to the pairs) and into a **graph** (the paths between these components, the input and the decision). Each node and each edge carries the effect measurement that justifies its presence. The graph is exported for a human reader and for a machine.

The step prepares sections §2 and §4 of the DoD. It does not set the fidelity thresholds. A refuted prediction is a result, not a failure of the step.

### Exit criteria

Taken from [doc/PLAN.md](../doc/PLAN.md#critères-de-sortie-de-létape-4). The fourth, fifth and sixth are met with a deviation: the edges cover 11 pairs, not 35. The cause is in section 4.

1. On MPS, for each case of the two sets: the copied loop gives back the API bit for bit; replaying the recorded outputs of the components gives back the metric bit for bit; a path intervention with the current value gives back the metric bit for bit.
2. The direct edge from each input role to the decision, all components frozen, gives back the metric bit for bit.
3. The circuit is chosen only on the selection set, by the greedy rule, then frozen. On both sets, we measure necessity, sufficiency, the reproduction and inversion rates, specificity (or its undefinedness) and the share of the model.
4. D and N are measured for each edge of the rule, on all pairs.
5. For each pair, the modified positions are computed, and the corresponding input node carries measured edges.
6. Each pair has a graph in JSON (nodes, edges, effects, modified tokens), and `graph.md` gives the human reading.
7. Predictions P1 to P4 are evaluated by script, on the sets they concern.
8. Each script runs end to end, without manual intervention. `report.py` fails if a result is missing.

## Replay

From the project root, in this order:

```bash
uv sync                          # versions exactes de uv.lock
uv run step_4/verify.py          # exactitude des chemins, sur les 35 paires ; code 1 si un critère échoue (41 s)
uv run step_4/circuit.py         # règle gloutonne sur la sélection, puis mesures sur les 35 paires (22 962 s)
uv run step_4/edges.py           # D et N des 30 770 arêtes, sur les 11 paires de EDGE_PAIRS (16 917 s)
uv run step_4/report.py          # graphe, prédictions, critères ; code 1 si un résultat manque (2 s)
```

The durations are those of `time.perf_counter`, which does not advance during sleep. `circuit.py` took 22,962 s of compute and about 8 h 40 min of wall-clock time. `edges.py` took 16,917 s of compute on the 11 pairs; the process stayed open for several days because the machine was asleep. The result does not depend on it.

`edges.py` measures only the identifiers listed in `hypotheses.EDGE_PAIRS`. Rerunning the script as it is rewrites these 11 files. It does not resume the 24 pairs left aside.

All the figures in this document come from these commands, unless stated otherwise. The 30,770 edge medians are in `outputs/graph.md`. The history of the 200 additions is in `outputs/circuit.json`.

## Environment

| Item | Value |
|---|---|
| Machine | Apple M1 Pro, 32 GB, macOS 26.4.1 |
| Python, torch, transformers | 3.13.13, 2.15.0, 5.22.1 |
| Model | `LiquidAI/d1-omni-600M`, revision `02b55d7076f15129e59ab3f94783f32c4b088674` |
| Device | MPS, float32 |

No dependency was added.

## Files

| File | Role |
|---|---|
| `cases.py` | The two sets from step 3, copied. `SELECTION` (16 pairs) chooses the circuit. `TEST` (19 pairs) evaluates it. |
| `hypotheses.py` | H3 (77 units), `HEAD_COMPONENTS`, predictions P1 to P4, `EDGE_PAIRS`, the 0.80 threshold and the measurement constants. |
| `instrument.py`, `interventions.py` | Copied loop and set measurements, duplicated from step 3. |
| `paths.py` | Nodes, path intervention, list of edges. |
| `verify.py` | Task 4.1. Writes `outputs/verify_report.json`. |
| `circuit.py` | Task 4.2. Writes `outputs/circuit.json`. |
| `edges.py` | Task 4.3. Writes `outputs/edges/`. |
| `report.py` | Task 4.4. Writes `outputs/graph.json`, `outputs/graph.md`, `outputs/graphs/<id>.md`, `outputs/validation.md` and `outputs/validation.json`. |

## Results

### 1. Exactness of the paths (task 4.1)

Produced by `verify.py`, on the 35 pairs, in 41 s. The seven checks are true.

- The 35 pairs have \|Δm\| ≥ 0.01. The test set contains JSON pairs and pairs in which only the question changes.
- The copied loop gives back the API bit for bit.
- Reinjecting the recorded outputs of all components gives back the metric bit for bit.
- A path intervention with the current value gives back the metric bit for bit, for a component, a head, the input and the decision, in both directions of the pair.
- The direct edge from each of the six input roles to the decision, all components frozen, with the embedding of the other input, gives back the metric bit for bit.
- Replacing the 216 units at once gives back the metric of the other input, in both directions.

### 2. The circuit (task 4.2)

Produced by `circuit.py`, in 22,962 s. The rule is the one from the plan: on the 16 selection pairs, start from the empty set and add the unit with the largest median sufficiency, tie-broken by median necessity then by name, up to 80%.

**The circuit has 200 units out of 216.** The median sufficiency on the selection set is 81.0%. Necessity is exactly 1 on each of the 35 pairs.

| | Units | Set | N | S | Reproduction | Inversion | median p | p ≤ 0.05 | Share of the model |
|---|---|---|---|---|---|---|---|---|---|
| circuit | 200 | selection | 100% | 81.0% | 7 / 10 | 10 / 10 | undefined | — | 95.3% |
| circuit | 200 | test | 100% | 60.5% | 8 / 12 | 12 / 12 | undefined | — | 95.3% |
| H3 | 77 | selection | 100% | 80.2% | 9 / 10 | 10 / 10 | 0.010 | 15 / 16 | 31.4% |
| H3 | 77 | test | 100% | 72.1% | 10 / 12 | 12 / 12 | 0.010 | 18 / 19 | 31.4% |

N and S are medians. Reproduction and inversion are counted on the pairs whose a and b do not have the same metric sign (10 in selection, 12 in test). The share of the model is the share of (component, position) cells covered, median over the pairs of the set. The p-value of H3 is \((1 + \#\{N(R) \geq N(H3)\}) / 101\), over 100 sets of 77 units sampled outside H3, seed 0. The two pairs where it exceeds 0.05 are `age` (0.178) and `fridge` (0.356).

The specificity of the circuit is undefined: 200 units leave 16 units outside, and 200 would be needed to sample a set of the same size. The circuit was not reduced to make this sampling possible.

Sufficiency barely moves during most of the search.

| Additions | Unit added | Median S |
|---|---|---|
| 1 | `trunk.10.attn@marqueurs` (markers) | +0.0% |
| 2 | `head.0.mlp@marqueurs` | +0.0% |
| 40 | `trunk.12.attn@question` | +3.3% |
| 100 | `head.1.mlp@options` | +3.6% |
| 160 | `trunk.6.mlp@marqueurs` | +4.5% |
| 181 | `trunk.4.mlp@modifiés` (modified tokens) | +13.9% |
| 182 | `trunk.5.attn@question` | +25.5% |
| 185 | `trunk.7.mlp@modifiés` | +54.0% |
| 191 | `trunk.6.conv@modifiés` | +75.0% |
| 198 | `trunk.0.conv@modifiés` | +79.5% |
| 200 | `trunk.2.attn@modifiés` | +81.0% |

The necessity of the set exceeds 99% from the sixth addition onward. At unit 198, the median sufficiency goes back down from 79.7% to 79.5%, then goes back above 80% at unit 200. The rule is not monotonic, and it was not stopped during this plateau. The 201 lines of the history are in `outputs/circuit.json`.

S and N of the circuit, and S of H3, on each pair. N of the circuit is 1 everywhere, and is not repeated.

| Set | Pair | S circuit | S H3 | Reproduces | Inverts | Sign inversion |
|---|---|---|---|---|---|---|
| selection | sky | +82.5% | +87.6% | yes | yes | no |
| selection | drink | +82.9% | +79.6% | yes | yes | yes |
| selection | fever | +90.5% | +80.7% | yes | yes | no |
| selection | door | +80.6% | +37.2% | yes | yes | no |
| selection | light | +85.6% | +46.0% | yes | yes | yes |
| selection | age | −2982.3% | +816.4% | yes | yes | no |
| selection | order | +30.1% | +34.1% | no | yes | yes |
| selection | city | +82.0% | +30.2% | yes | yes | no |
| selection | basket | −180.3% | +319.4% | no | yes | yes |
| selection | ask_drink | +15.7% | +65.1% | yes | yes | yes |
| selection | ask_day | +14.7% | +81.6% | yes | yes | yes |
| selection | exam | +81.4% | +50.1% | yes | yes | yes |
| selection | subscribed | +99.3% | +132.2% | yes | yes | yes |
| selection | cancel | +83.0% | +134.4% | yes | yes | no |
| selection | payment | +61.6% | +58.5% | yes | yes | yes |
| selection | weight | +75.4% | +90.5% | no | yes | yes |
| test | train | +60.5% | +84.4% | yes | yes | no |
| test | pet | +60.2% | +66.2% | yes | yes | no |
| test | rain | +160.2% | +146.1% | yes | yes | no |
| test | flight | +34.3% | +4.3% | yes | yes | yes |
| test | allergy | +92.3% | +88.2% | yes | yes | yes |
| test | charging | +85.9% | +93.4% | yes | yes | yes |
| test | test_result | +92.2% | +113.4% | yes | yes | yes |
| test | coin | +77.9% | +76.3% | yes | yes | no |
| test | login | +50.5% | +73.9% | no | yes | yes |
| test | refund | +24.9% | +53.1% | no | yes | yes |
| test | ask_color | +35.4% | +72.1% | yes | yes | no |
| test | ask_language | +54.2% | +78.5% | yes | yes | yes |
| test | ask_office | +15.3% | +39.5% | no | yes | yes |
| test | locked | +23.7% | +25.4% | no | yes | yes |
| test | water | +68.3% | +70.8% | yes | yes | yes |
| test | baby | +99.7% | +101.4% | yes | yes | yes |
| test | milk | +94.9% | +70.0% | yes | yes | no |
| test | price | +32.2% | +66.2% | yes | yes | yes |
| test | fridge | +77.0% | +9.4% | yes | yes | no |

Nine selection pairs out of 16 have S ≥ 80%, and five have S < 50% (`order`, `ask_drink`, `ask_day`, `basket`, `age`). Six test pairs out of 19 have S ≥ 80%, and six have S < 50% (`flight`, `refund`, `ask_color`, `ask_office`, `locked`, `price`). `age` has Δm = −0.069: a small metric difference, divided by this Δm, gives −2982%. The median is there so that this pair does not decide the summary. It is kept in the table.

The circuit shares 67 units with H3. Ten units of H3 are not in it: `trunk.2.mlp@modifiés`, `trunk.5.mlp@modifiés`, `trunk.6.mlp@modifiés`, `trunk.7.conv@modifiés`, `trunk.7.conv@question`, `trunk.7.mlp@contexte`, `trunk.8.attn@modifiés`, `trunk.8.mlp@question`, `trunk.9.conv@délimiteurs`, `trunk.9.mlp@modifiés` (`contexte` = context, `délimiteurs` = delimiters).

### 3. The edges (task 4.3)

Produced by `edges.py`. The list has **30,770 edges**, built by the rule of the plan from the 200 units. At most 61,540 passes per pair. A pass is skipped when the source value is bit-for-bit identical to the base value.

The 11 measured pairs, in the order of the sets:

| Pair | Format | What changes | Δm | Shortcuts | Duration |
|---|---|---|---|---|---|
| sky | text | context | +8.883 | 7,242 | 1,439 s |
| drink | text | context | +5.883 | 7,242 | 1,446 s |
| fever | json | context | +1.145 | 7,242 | 1,552 s |
| door | text | context | +6.960 | 7,242 | 1,443 s |
| light | text | context | +13.114 | 7,242 | 1,457 s |
| age | text | context | −0.069 | 7,962 | 1,580 s |
| order | json | context | +13.947 | 7,962 | 1,527 s |
| city | text | context | +10.523 | 7,242 | 1,493 s |
| basket | text | context | −0.452 | 7,962 | 1,563 s |
| ask_drink | text | question | +8.455 | 7,242 | 1,903 s |
| ask_day | text | question | +4.456 | 7,242 | 1,515 s |

Sum of the durations: 16,917 s. Nine of these pairs change the context, two change only the question, two have a JSON context.

**Why not the 35, and why not 4.** The 11 files were written. Four pairs do not give the same verdict as these 11: on the 9 context pairs, the P2 edge goes in the predicted direction 4 times and in the other direction 5 times, and the winning head of P3 changes with every pair. Reducing to 4 could have confirmed or refuted P2 depending on the draw. Continuing with the 5 remaining selection pairs and the 19 test pairs repeats this split, at about 25 minutes per pair. They were not computed. None of the 11 was removed after the fact. The circuit, for its part, remains measured on the 35.

On these 11 pairs, 9,651 edges out of 30,770 are noise in the sense of step 1: both median metric differences are at most 1e-4. They remain in `outputs/graph.md`.

The largest D values are not 30,770 distinct facts. The edge `entrée@modifiés → trunk.0.conv@rôle` (`entrée` = input, `rôle` = role) has a median D of +99% to +100% for each of the six roles, and an N of the same order. After the receiver, nothing is frozen: once the embedding of the modified tokens has entered the first convolution, the rest of the model redoes the work. Each early receiver therefore repeats the same finding. The six edges `entrée@rôle → décision` (`décision` = decision), where everything after the input is frozen, are 0 in both directions. The scorer does not read the embedding.

The direct effect, the one that does not count the rest of the model, is the edge to the decision. Medians over the 11 pairs:

| Edge | D | N |
|---|---|---|
| `head.0.mlp@marqueurs → décision` | +61.1% | +68.6% |
| `head.1.mlp@marqueurs → décision` | +18.0% | +28.8% |
| `trunk.15.mlp@marqueurs → décision` | +5.2% | +5.2% |
| `trunk.14.mlp@marqueurs → décision` | +1.5% | +1.1% |
| `head.1.attn@marqueurs → décision` | +0.6% | +0.8% |
| `head.0.attn@marqueurs → décision` | +0.5% | +0.4% |

`head.0.mlp@marqueurs` has the largest direct N on each of the 11 pairs, not only as a median. The next one is half as large.

### 4. Predictions (task 4.4)

Produced by `report.py`. P1, P2 and P3 are evaluated on `EDGE_PAIRS`. P4 reads the circuit, hence the 16 selection pairs.

| | Pairs | Verdict | Measurement |
|---|---|---|---|
| P1 | 11 | `confirmée` (confirmed) | direct N of `head.0.mlp@marqueurs`: +68.6%, ahead of `head.1.mlp@marqueurs` at +28.8% |
| P2 | 9 (context) | `confirmée` | median D +7.5% versus +4.5% |
| P3 | 11 | `réfutée` (refuted) | head 11 at +0.22%; head 6 at −0.08% |
| P4 | 16 | `réfutée` | 200 units, median S 81.0%, H3 has 77 |

P2 compares the medians, not the direction of each pair. The predicted direction wins on `city`, `drink`, `fever` and `light`. It loses on `age`, `basket`, `door`, `order` and `sky`. The gap between the medians is 3 points, for effects that range from −407% to +26% depending on the pair. The confirmation is that of the written rule. It does not say that the path starting from the question dominates pair by pair.

P3 does not have a stable head either. The head with the largest D is head 11 on `basket`, `city`, `drink` and `ask_drink`, head 0 on `ask_day` and `light`, head 6 on `sky` only, and another head on the four remaining pairs. All these median D values are below 0.3% of Δm.

## Status of the exit criteria

| Criterion | Status | Evidence |
|---|---|---|
| 1. Exactness of the paths, bit for bit, on the 35 pairs | met | `verify.py`, seven checks true, `outputs/verify_report.json` |
| 2. Direct edge from each input role to the decision | met | the same report |
| 3. Circuit chosen on the selection set, measurements on both sets | met | `circuit.py`. Specificity undefined, because 200 > 108, and the p-values of the circuit are all null |
| 4. D and N of each edge, on all pairs | met with deviation | 30,770 edges, finite effects, on the 11 pairs of `EDGE_PAIRS`. Not on the other 24. Section 3 |
| 5. Modified positions, and edge from the modified input | met with deviation | modified tokens computed for the 35 pairs in `circuit.json`. The edge `entrée@modifiés → décision` is measured for the 11 |
| 6. JSON graph and human reading | met with deviation | `outputs/graph.json`, `outputs/graph.md`, `outputs/graphs/<id>.md` for the 11 pairs |
| 7. P1 to P4 evaluated by script | met | `report.py`. P1 and P2 confirmed, P3 and P4 refuted, on the sets indicated in section 4 |
| 8. Scripts end to end, `report.py` fails if a file is missing | met | removing `outputs/edges/ask_day.json` makes `report.py` exit with code 1 and the name of the file. The file was put back |

The median sufficiency recomputed on the selection set equals that of the last step of the search: 0.8102705442084677.

## Surprises, deviations, shortcuts

- **The greedy rule does not reduce H3.** H3 reaches 80% median sufficiency with 77 units and 31% of the model. The circuit takes 200 and 95%. On the test set, H3 does better: 72% versus 61%. P4 is refuted. Section §2 of the DoD asks for a circuit clearly smaller than the model. This set is not. The step measures the share. It does not declare the DoD criterion satisfied.
- **The plateau is not a blockage.** From unit 40 to unit 160, median S goes from 3.3% to 4.5%. No unit added alone unlocks sufficiency. The rise starts around unit 181, when early convolutions and MLPs on the modified tokens come in. The search was not stopped, nor the rule changed, to obtain a smaller set.
- **This is not a proven minimum.** The rule adds the unit with the largest marginal gain. Another order could do better. H3, built differently, is smaller and at least as sufficient on the selection set.
- **P2 is a comparison of medians, not a direction shared by the pairs.** Five context pairs out of nine go the other way. The script confirms anyway, because the prediction was written that way. The README says so; the script was not modified to require the direction of each pair.
- **The large early D values repeat themselves.** `entrée@modifiés` towards the first convolution restores almost all of Δm, because the rest of the model is not frozen. These edges do not add up, and they do not replace the sufficiency of the set.
- **`age` and `basket`.** Their S as a share of Δm fall outside [0, 1], because \|Δm\| is small (`age`) or because the complement does not behave like a fraction (`basket`). Both remain in all the medians.
- **Accepted shortcut.** The edges of the 24 pairs not listed in `EDGE_PAIRS` were not measured. The decision dates from November 24, 2026, after the 11 files, and it is written in `hypotheses.py`. The 11 were not chosen from a larger number to make a prediction pass: they are all the pairs whose file was complete.

## Open questions

- Is there a set clearly smaller than 200 units, 80% sufficient on the selection set and on the test set, that a rule other than greedy addition would find? H3 is a candidate already measured. This step does not prove that it is minimal.
- The edge effects on the test set are unknown. The sufficiency of the circuit is already lower there. We do not know whether the ranking of the direct effects stays the same there.
- Explaining an isolated decision, without a counterfactual pair, has remained open since step 2. The graph explains the difference between a and b.
- Why does sufficiency stay flat for so long, while S of the whole universe is 100%? Two readings remain possible. Either the units that carry sufficiency reveal it only together, and the marginal gain of each is zero as long as the others are missing. Or the definition by complement is demanding: replacing everything else with b cuts redundant paths, and only a large part of the model restores them.

## What this implies for step 5

- A sentence can name the modified tokens as the input that carries the difference, and `head.0.mlp@marqueurs` as the direct write to the decision: median N +68.6% over the 11 pairs, and the largest on each one. `head.1.mlp@marqueurs` is the second direct write, at +28.8%. The measurement to cite is this direct effect, not the D of an early path: those already count the whole rest of the model.
- A sentence cannot name a head of `trunk.10.attn` as the passage to this MLP. On the measured edge, the largest median D is +0.22%, and the winning head changes with every pair. Head 6, which dominated the set effect in step 3, does not dominate this path.
- The 200-unit circuit is not the mechanism to tell. It covers 95% of the model, its median sufficiency falls to 61% on the test set, and H3 does at least as well with 77 units. A sentence saying "these 200 components produce the decision" would be broader than what sufficiency shows, and false on the pairs where S is below 50%.
- The same set does not describe both sets to the same degree. Nine selection pairs out of 16 reach 80% sufficiency. Six test pairs out of 19 reach it. The pairs below 50% are named in section 2.
- The vocabulary that carries a stable effect stops at the component taken at a role, plus the modified input token. The split into heads was measured for attention 10, and it adds no stable edge.
