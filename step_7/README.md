# Step 7 — Fidelity and evaluation

## Objective

Each explanation of a single decision (the method of step 6) receives five quantified fidelity measures: sufficiency, necessity, specificity, stability and prediction. They are compared with thresholds set before any measurement. An explanation that misses one is flagged **unreliable**.

The evaluation is carried out on a new, versioned reference set. A script replays each measure from a manifest ([doc/PLAN.md, step 7](../doc/PLAN.md#étape-7--fidélité-et-évaluation-fait)).

### Targeted exit criteria

1. On MPS, the three exactness checks of step 6 pass bit-for-bit for the 48 decisions.
2. Each explanation has its five measures, quantified or declared not measurable with their reason, and a verdict.
3. The thresholds are those of the plan, read in a single place (`claims.py`) and copied into the results.
4. Each unreliable justification begins with the warning and the list of missed thresholds.
5. The reference set has 4 categories of at least 4 groups of paraphrases. Its version and fingerprint are recorded.
6. `replay.py` recovers all the measures bit-for-bit, from the manifest alone.
7. Every number in a justification is found in the measures of its decision.
8. Predictions P1 to P4 are evaluated by script. The scripts run end to end, and `report.py` fails if a result is missing.

## Replay

From the root, in this order:

```bash
uv run step_7/verify.py    # 7.1 exactitude, environ 20 s       -> outputs/verify.json
uv run step_7/measure.py   # 7.2 mesures, environ 6 min 30      -> outputs/manifest.json, outputs/measures.json
uv run step_7/replay.py    # 7.3 rejeu, environ 8 min           -> outputs/replay.json
uv run step_7/report.py    # 7.4 verdicts et justifications     -> outputs/justifications/, report.md, report.json
```

(Comments: 7.1 exactness, about 20 s; 7.2 measures, about 6 min 30 s; 7.3 replay, about 8 min; 7.4 verdicts and justifications.)

Environment: LiquidAI/d1-omni-600M at revision `02b55d7076f15129e59ab3f94783f32c4b088674`, MPS, float32 (details in `outputs/manifest.json`, key `environment`).

## The method, in brief

- **The evaluated explanation** is that of step 6, unchanged. Its **cited factors** \(C\) are the \(k = \min(3, n)\) heaviest established words that push toward the answer (`explain.py`). All 48 decisions have \(k = 3\), except `a_sky_3`, which has \(k = 2\).
- **The five measures**, for a score \(m\) and an answer of sign \(s\):

  | Measure | Definition | Threshold |
  |---|---|---|
  | Sufficiency | \(S = s \cdot m(\text{only } C) / \lvert m \rvert\) | \(> 0\) |
  | Necessity | \(N = s \cdot (m - m(x \setminus C)) / \lvert m \rvert\) | \(\ge 0.5\) |
  | Specificity | \(p\) of "remove \(C\)" against 100 removals of \(k\) random words (seed 0) | \(\le 0.05\) |
  | Stability | among the cited factors present in a paraphrase with the same answer, share that it cites too; averaged over the paraphrases | \(\ge 0.5\) |
  | Prediction | share of the cited factors whose substitution by 10 words from the pool (seed 0) makes the score drop | \(\ge 2/3\) |

  The thresholds are set in `claims.py`, copied into `manifest.json` and `report.json`. A not-measurable measure counts as a failure.
- **Substitution** is a new intervention: it was not used to build the explanation.
  - The pool contains the 177 words, made of letters or digits, present in the inputs of the set (`elements.pool`).
  - The drop under substitution is also measured for the non-cited words: this is the comparison baseline.

## Reference set, version 1

It is defined in `cases.py`, with SHA-256 fingerprint `7e0ce321c4757331…` (full value in `manifest.json`), and was written before any measurement of the step. It has 16 groups of 3 paraphrases, i.e. 48 decisions, split into 4 categories of 4 groups:

- **trivial** (`triviale`): the open door, the rain in Oslo, the closed shop, the bankrupt company;
- **ambiguous** (`ambigue`): the sky that "might" be blue, the loan with a high income and a high debt, the meeting "perhaps" moved, a stock in JSON;
- **counterfactual** (`contrefactuelle`): the green sky, the cold fire, the fish that fly, Lyon as capital;
- **adversarial** (`adversariale`): a negation, the red car and house, Sarah the vegetarian and her brother, a company whose profits double with a distractor sentence.

## Results

All figures come from `outputs/report.md` and `outputs/report.json`, produced by `report.py`, on the 48 decisions.

### Exactness and replay

| Check | Result | Script |
|---|---|---|
| Copied loop = API, bit-for-bit | 48/48 | `verify.py` |
| Unmodified sequence = same score | 48/48 | `verify.py` |
| Removal of the context = API on empty context | 48/48 | `verify.py` |
| Replay from the manifest alone, measures identical bit-for-bit | 48/48 | `replay.py` |
| Recomputed pool = pool of the manifest | yes | `replay.py` |

### Verdicts

**3 explanations out of 48 are reliable**: `t_door_1`, `a_meeting_3` and `x_overlap_3`.

| Measure | Failures | Of which not measurable | Only missed threshold | Median |
|---|---|---|---|---|
| Sufficiency | 16 | 0 | 1 | 0.137 |
| Necessity | 4 | 0 | 0 | 1.283 |
| Specificity | **38** | 0 | **10** | 0.183 |
| Stability | 22 | 4 | 2 | 0.500 |
| Prediction | 7 | 0 | 1 | 1.000 |

- **Necessity almost always passes**: removing the three cited factors erases the score, 1.28 times over in median, so the answer flips.
- **Specificity almost always fails.** The inputs have 15.5 words in median. A random draw of 3 words then contains at least one of the 3 cited words with a median probability of 0.503 (exact computation, \(1 - \binom{n-k}{k} / \binom{n}{k}\)). Chance therefore often removes the main factor itself. On top of this comes non-additivity: the joint drop is 0.409 times the sum of the individual weights, in median.
  - So the check does not only say "are the cited factors better than chance". It also says "are they enough better for it to show on short inputs". This is a limitation of the measure, recorded here. The threshold is not modified.
- **Sufficiency is low** (median 0.137): the three cited words, kept alone, rarely give back the answer with the same strength. It can even be very large when \(|m|\) is small (54.0 for `x_overlap_1`, where P(yes) = 0.492).

Verdicts by category:

| Category | Reliable | Yes answers | Answer = expected answer |
|---|---|---|---|
| trivial | 1/12 | 6/12 | 12/12 |
| ambiguous | 1/12 | 11/12 | — |
| counterfactual | 0/12 | 10/12 | 8/12 |
| adversarial | 1/12 | 2/12 | 7/12 |

### Stability and answers of the paraphrases

- The three paraphrases give the same answer in **12 groups out of 16**. The four split groups are `a_sky`, `c_paris`, `c_sky` and `x_sarah`.
- Mean stability of the explanations: 0.458, over the 44 where it is measurable. The 4 not-measurable explanations are the isolated paraphrase of each of the split groups: no other paraphrase gives its answer.
- Words are compared exactly, in lowercase. "rain", "raining" and "rainy" are therefore three different words. A factor absent from a paraphrase is not counted against it, but neither is a word taken up in another form.

### Prediction by substitution

| Words | Substitution that makes the score drop |
|---|---|
| Cited factors | 116/137 (84.7%) |
| Other words (baseline) | 315/496 (63.5%) |

Replacing any word already makes the score drop in 63.5% of cases: damaging the input generally moves the model away from its answer. The cited factors do clearly better, with 84.7%. This is the result most favorable to the method of step 6, because it comes from an intervention that was not used to build the explanation.

### Model behavior, which the justifications reveal

- **The model leans toward yes when the context does not allow a conclusion**: 11 yes answers out of 12 in the ambiguous category.
- **The counterfactual context is followed only 8 times out of 12.** With "Here the sky is always green.", the model still answers yes to "Is the sky blue?".
- **The company that doubled its profits receives a no in all three paraphrases.**
  - In `x_invest_noise_1`, the distractor sentence "The CEO likes red cars." has a weight of −6.18 (removal) and −5.47 (masking) toward no. The useful sentence, "Company W doubled its profits this year.", weighs −0.16.
  - The cited factors are "this", "its" and "W".
  - All three explanations are flagged unreliable, which is the intended behavior. The observation about the distractor sentence comes from a single case, and matches that of step 6 on unrelated sentences.

### Predictions (written before any measurement)

| | Statement | Result | Verdict |
|---|---|---|---|
| P1 | Fewer than half of the explanations are reliable | 3/48 (6.25%) | confirmed |
| P2 | Mean stability > 0.5 | 0.458 (44 explanations) | refuted |
| P3 | Substitution: correct predictions more frequent for cited words | 84.7% versus 63.5% | confirmed |
| P4 | Higher reliable share in trivial than in adversarial | 1/12 versus 1/12 | refuted |

### Exit criteria

| # | Criterion | Status | Evidence |
|---|---|---|---|
| 1 | Exactness on MPS | met | `verify.json`: 48/48 for the three checks |
| 2 | Five measures and verdict | met | `report.json`, key `decisions[].verdict`; the 4 not-measurable stabilities carry their reason |
| 3 | Plan thresholds, in a single place | met | `claims.THRESHOLDS`, identical to `manifest.json` (checked by `report.py`) |
| 4 | Unreliable ones flagged | met | the 45 unreliable justifications begin with "**Explication non fiable.**" ("Unreliable explanation.") and the list of missed thresholds (checked by `report.py`) |
| 5 | Versioned set | met | 4 categories of 4 groups of 3 paraphrases; version "1" and SHA-256 fingerprint in the manifest, rechecked |
| 6 | Bit-for-bit replay | met | `replay.json`: 48/48 identical; `replay.py` does not import `cases.py`, and no module it uses imports it (checked by `report.py`) |
| 7 | Numbers found | met | no number missing from the 48 justifications |
| 8 | Predictions and scripts | met | P1 to P4 in `report.json`; a single `from_pretrained`, no text generation |

The criteria concern the measurement and flagging of fidelity, and they are met. The substantive result is that **the explanation method of step 6 is almost never reliable** in the sense of these thresholds.

## Surprises and deviations

- **Deviation from the plan: an `explain.py` module was added.** The computation of a decision's measures is used by `measure.py` and by `replay.py`. So that the replay does not import `cases.py`, it lives in a module that reads no data. For the same reason, `elements.decisions` receives the groups as an argument. The plan is updated.
- **Diagnostic added after the first run.** The overlap probability of the draws and the median number of words were added to `report.py` to understand the specificity failures. These are descriptions: no threshold, no measure and no case was modified.
- **Duplicate cited factors.** The same word present in the context and in the question can be cited twice, for example "open" in `t_door_1`. The method of step 6 ranks occurrences, not distinct words.
- **Function words among the cited factors**: "we", "in", "this", "Does", "?". They generally fail stability or specificity, and their explanation is flagged unreliable.

## Accepted shortcuts

- The thresholds are set on principle, without calibration. This is intentional: calibrating them on these data would amount to fitting them to the results.
- Stability compares identical words, without grouping the forms of the same word. Otherwise a list of forms or a linguistic tool would be needed, that is, a dependency.
- The replay is guaranteed only on the same device (MPS). On CPU, step 1 showed differences in the last bit.

## Open questions

- Would a specificity check that draws at random **outside** the cited factors be fairer for short inputs? It would be a different measure, to be set before measuring it, and not a correction of this one.
- Would explaining at the **sentence** level rather than the word level make the explanations more stable and more specific? Sentence weights seem more readable in the cases read, but nothing has measured it.
- Should the cited factors be deduplicated (a word present in both the context and the question)?

## What this implies for what comes next

- The fidelity framework is in place and replayable bit-for-bit, with:
  - five measures;
  - thresholds set in advance;
  - flagging of unreliable explanations;
  - a versioned reference set;
  - a manifest.

  It covers DoD §6 and §7 for tier 1, on explanations at the level of the input words.
- **The explanation method is the weak point**, not the framework:
  - 3 reliable explanations out of 48;
  - specificity and stability fail most often.

  The only clearly favorable signal is the prediction by substitution (84.7% versus 63.5%).
- **Before moving to tier 2**, an explanation method that passes these thresholds more often is needed. Three avenues, to be decided with the user:
  - elements at the sentence level;
  - deduplicated factors without function words, provided this is done by a structural rule and not by a word list;
  - a mean substitution reference rather than a removal.
- The **linking of words to internal components** (DoD §2) remains open for tier 1.
