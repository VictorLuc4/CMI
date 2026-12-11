# Step 5 — Explanation

The concepts used here are explained in [noob-en.md](noob-en.md). The details of the step are in [doc/PLAN.md](../doc/PLAN.md#étape-5--explication-fait).

## Objective

Translate the measurements of step 4 into a justification in French, readable without knowing the model. Each sentence is a skeleton filled in with the numbers already recorded. Neither the analyzed model nor any other model writes the text.

The step prepares section §5 of the DoD. It does not set a fidelity threshold.

### Exit criteria

Taken from [doc/PLAN.md](../doc/PLAN.md#critères-de-sortie-de-létape-5), without revision.

1. Each pair of the two sets has a justification in French.
2. Each sentence that carries a number cites the file and the field it comes from, and `verify.py` finds this number again.
3. The text states the principle of the score, the tokens that differ, necessity, sufficiency, the share of the model, and that the explanation compares two texts.
4. Where the edges were measured, the text names the strongest direct write, recomputed. Elsewhere, it says that the path was not measured.
5. No sentence names a head of `trunk.10.attn`, nor an edge that does not go toward the decision.
6. No script loads the model or a language model.
7. `verify.py` fails if a justification or a measurement is missing.

## Replay

From the project root, after the outputs of step 4 (`circuit.json`, `verify_report.json`, and the edge files of the 11 pairs):

```bash
uv run step_5/explain.py         # 35 justifications, outputs/explanations.json et outputs/<id>.md (1 s)
uv run step_5/verify.py          # relit les mesures et échoue si une citation ne concorde pas (1 s)
```

Neither script loads the model. The durations are those observed on this machine, `explain.py` then `verify.py`, each under one second.

## Environment

The measurements reread are those of step 4: `LiquidAI/d1-omni-600M`, revision `02b55d7076f15129e59ab3f94783f32c4b088674`, MPS, float32. This step adds no dependency and does not rerun the computation.

## Files

| File | Role |
|---|---|
| `cases.py` | The 35 pairs, copied from step 4. The sentences quote their text. |
| `claims.py` | The allowed receiver (the decision), the forbidden fragment, the phrasing threshold 0.50, the phrasings, the two paraphrases. |
| `explain.py` | Writes one justification per pair. |
| `verify.py` | Rereads the measurements, recomputes the winner of the direct write, and fails if the text departs from it. |

The reads are done in `step_4/outputs/`. These are the recorded experiments. The code of step 4 is not imported.

## Results

Produced by `explain.py`, checked by `verify.py`. 35 justifications, 0 discrepancies. The full text is in `outputs/explanations.md`. `outputs/validation.md` lists the checks.

Each justification follows the same skeleton.

1. The two texts, as they are written in `cases.py`.
2. The principle: the score is the weight of yes minus the weight of no. A positive score means that yes wins.
3. The two scores and their gap, read from `verify_report.json`.
4. The pieces that differ, read from `circuit.json`, with the recorded role.
5. Necessity: replacing the writes of the 200 components with those of the other text. On the 35 pairs, N equals 1 and the score obtained has the sign of the second text.
6. The share of the model covered by these 200 components, and the sentence saying that this is not a small mechanism.
7. Sufficiency, the score obtained by keeping only these writes, and the sufficiency of the set of 77 components on the same pair.
8. Specificity: undefined for the 200, cited for the 77.
9. Either the strongest direct write, recomputed among the 77, or the sentence saying that this path was not measured.
10. The limit: nothing explains a text taken alone.

The phrasing that accompanies sufficiency depends on the number, not on the name of the pair. On the 35 pairs:

| Situation | Pairs |
|---|---|
| At least the 80% threshold | 15 |
| More than half, below the threshold | 9 |
| Less than half | 9 |
| Negative share | 2 (`age`, `basket`) |

Eleven pairs have a measured direct write: the 11 files present in `step_4/outputs/edges/`. On these 11, the component with the largest direct N toward the decision is `head.0.mlp@marqueurs` (`marqueurs` = markers) every time. The next one is `head.1.mlp@marqueurs` on 10 pairs, and `trunk.15.mlp@marqueurs` on `age` only. The 24 other pairs say that the path was not measured. No sentence names a head.

`verify.py` finds every cited number again. Two additional checks, performed and then undone to restore the files:

- removing `outputs/explanations.json` makes the script exit with code 1;
- replacing the score of the first text of `sky` with 0 in this file produces two discrepancies (`cité 0, mesure 9.903716087341309` ("cited 0, measured 9.903716087341309"), and the writing « +0,0 » missing from the sentence), then code 1.

`explain.py` was rerun afterwards. The final check is at 0 discrepancies.

## Status of the exit criteria

| Criterion | Status | Evidence |
|---|---|---|
| 1. One justification per pair | met | 35 files `outputs/<id>.md`, one per identifier in `cases.py` |
| 2. Each number is found again | met | `verify.py`, 0 discrepancies, including after the falsified-score test |
| 3. Principle, tokens, necessity, sufficiency, share, comparison of two texts | met | the sentences `principe`, `tokens`, `necessite`, `suffisance`, `part`, `limite` (principle, tokens, necessity, sufficiency, share, limit) are required |
| 4. Direct write recomputed, or unmeasured path | met | 11 `ecriture` (write) sentences, 24 `non_mesure` (not measured) sentences. The winner is recomputed by `verify.py` |
| 5. No head, no edge outside the decision | met | the fragment `trunk.10.attn.h` is rejected. An edge citation must target an H3 unit toward the decision |
| 6. No model loaded | met | `explain.py`, `claims.py` and `cases.py` do not contain the forbidden imports. `verify.py` checks it |
| 7. Failure if a justification is missing | met | without `explanations.json`, the exit code is 1 |

## Surprises and shortcuts

- **The second of the direct write is not always the same.** On `age`, `trunk.15.mlp@marqueurs` exceeds `head.1.mlp@marqueurs`. The code names the computed second. It does not force the name seen on the other ten pairs.
- **The texts of the pairs stay in English.** The justification is in French. It quotes the context and the question as they were given to the model.
- **The phrasing threshold 0.50** chooses between « moins de la moitié » ("less than half") and « plus de la moitié » ("more than half"). It is not a fidelity threshold. The 80% threshold cited in the sentence is the one recorded in `circuit.json` (`target`).
- **Deliberate shortcut.** The 24 pairs without an edge file do not receive a direct write. The sentence says so. These edges were not estimated from the 11 others.
- **Later fix (link in the beginner's guide).** The link to step 4 about the direct write pointed to a section that does not exist (`#5-leffet-dun-chemin`). It now points to section 6 of step 4's guide, "What the intervention replaces, and what it freezes". No result is affected.

## Open questions

- A readable justification states the numbers. It does not yet say whether a non-specialist reader understands it without the skeleton in front of them. Step 6 can measure this reading stability. It is not measured here.
- The explanation of a single text, without the other text of the pair, has remained open since step 2. Each justification recalls it.

## What this implies for step 6

- The sentences that change from one pair to another are those of the score, the tokens, sufficiency and, for 11 pairs, the direct write. The principle, the limit and the rejection of a small mechanism are the same everywhere.
- Nine pairs say that the 200 components carry less than half of the gap, and two say that the share is negative. A fidelity measure that required 80% on each pair would contradict these sentences. The number to find again is the one already written, not a new threshold.
- The figures that a fidelity measure must be able to find again in the text are: the two scores, N, S, the coverage, S of the set of 77, and, when the file exists, N and D of the strongest direct write.
