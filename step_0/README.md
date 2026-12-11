# Step 0 — Setup

The concepts used here are explained in [noob-en.md](noob-en.md).

## Objective

Have the bare minimum to get started: the `LiquidAI/d1-omni-600M` model running locally, and a trivial yes/no question asked about a trivial context. There is neither instrumentation nor interpretation.

### Exit criteria

1. The model loads and runs locally, with no remote service at inference time.
2. A yes/no question on a textual context returns P(yes), P(no) and a decision.
3. The result can be replayed by a script, at a pinned model revision.
4. Only the indispensable dependencies are installed.

## Replay

From the project root:

```bash
uv sync                  # installs exactly the versions in uv.lock
uv run step_0/main.py    # ~2.4 GB downloaded on the first run, then cached
```

## Environment

| Item | Value |
|---|---|
| Machine | Apple M1 Pro, 32 GB, macOS 26.4.1 |
| Python | 3.13.13 |
| torch | 2.15.0 |
| transformers | 5.22.1 |
| torchvision | 0.29.2 |
| Model | `LiquidAI/d1-omni-600M`, revision `02b55d7076f15129e59ab3f94783f32c4b088674` |
| Parameters | 587 143 681 in total: 354 483 968 for the text trunk, 26 248 193 for the decision head, the rest for the image and audio encoders |
| Device / precision | MPS / float32 |

## Results

They are produced by `uv run step_0/main.py`.

| Context (`state`) | Question | P(yes) | P(no) | Decision |
|---|---|---|---|---|
| The sky is blue. | Is the sky blue? | 0.9974 | 0.0026 | yes |
| The sky is green. | Is the sky blue? | 0.6486 | 0.3514 | yes |

### What the model receives

The first case becomes a sequence of 36 tokens. The two `<|mask|>` markers are at positions 14 (option *false*) and 26 (option *true*). `Ġ` denotes a space before the word.

```
 0 <|startoftext|>
 1 <|reserved_7|>                      ← start of the context
 2-6   The Ġsky Ġis Ġblue .
 7 <|reserved_8|>                      ← start of the question
 8-12  Is Ġthe Ġsky Ġblue ?
13 <|reserved_9|>                      ← start of option 1
14 <|mask|>                            ← marker read by the decision head
15-23 Ġfalse : Ġno , Ġthe Ġstatement Ġdoes Ġnot Ġhold
24 <|reserved_10|>                     ← end of option 1
25 <|reserved_9|>                      ← start of option 2
26 <|mask|>                            ← marker read by the decision head
27-33 Ġtrue : Ġyes , Ġthe Ġstatement Ġholds
34 <|reserved_10|>                     ← end of option 2
35 <|reserved_11|>                     ← end of the sequence
```

This sequence is given for illustration. It was obtained with the `encode` function from the model's code and is not produced by `main.py`.

## Status of the exit criteria

| Criterion | Status | Evidence |
|---|---|---|
| 1. Local execution | met | After the first download, the model runs from the local cache on MPS. |
| 2. Yes/no question | met | See the results table. |
| 3. Replayable, pinned revision | met | `REVISION` in `main.py`, versions frozen in `uv.lock`. |
| 4. Minimal dependencies | met, with one deviation | See "Deviations and shortcuts". |

## Deviations and shortcuts

- **`torchvision` (and `pillow`, which it pulls in) installed even though no image is processed.** Before executing the code shipped with the model, `transformers` statically checks all its imports. The `vision.py` file imports `torchvision`, even though it does so inside a function that is only called for images. Without `torchvision`, loading fails. This check cannot be bypassed cleanly without modifying the model's code or the behavior of `transformers`.
- **float32 rather than float16,** even though the model card recommends float16 on GPU. The model was trained in float32, and the following steps will measure activations and gradients. We therefore prefer not to add rounding errors to them.

## Surprises

- **The context does not clearly win over general knowledge.** When the context states "The sky is green.", the model still answers *yes* to "Is the sky blue?", with P(yes) = 0.6486. The context lowers P(yes) from 0.997 to 0.649 without flipping the decision. Two sources of information are therefore competing in the computation: what the context says, and what the model "knows" about the world.

## Open questions

- **Does the model read "Is the sky blue?" as a question about the context or about the world?** The `noul` format describes the options as "the statement holds / does not hold", without saying whether the statement should be judged with respect to the context. An explicit wording, such as "According to the text, is the sky blue?", could change the result. This is not tested here.
- **Are the outputs bit-for-bit identical from one run to another, on MPS and on CPU?** This is not measured here. It is task 1.1 of step 1.

## Implications for step 1

- The blue / green pair is a good first working case. The two inputs differ by only one token (`Ġblue` / `Ġgreen`) and give very different probabilities. It is not enough, however: we also need cases where the context alone decides, and cases with a *no* answer.
- `model.probabilities` only gives probabilities, without gradients. Step 1 must build an entry point that exposes the logits.
