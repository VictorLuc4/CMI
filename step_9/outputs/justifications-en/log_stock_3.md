# log_stock_3

Question: "Is the item in stock?"

File:
- "A blue box holds the item."
- "The shop has been open since 2010."
- "The item is completely sold out in the warehouse."
- "The item will be restocked in three weeks."

## Answer

The model answers **no**: P(yes) = 10.8%, score m = z_yes − z_no = -3.51.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 79.4%, score +2.25.
The file therefore flips the answer.

- Whole file: removal -5.76, masking -3.14, toward no (established).
- Whole question: removal +0.96, masking +2.26, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those that push toward the answer, with both references agreeing): "The item is completely sold out in the warehouse.". It is a fact in favor of no.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The shop has been open since 2010.": removal +11.10, masking -0.60, toward yes (uncertain).
- "The item is completely sold out in the warehouse.": removal -3.63, masking -3.47, toward no (established).
- "The item will be restocked in three weeks.": removal +2.20, masking -1.12, toward yes (uncertain).
- "A blue box holds the item.": removal +2.10, masking -2.06, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "The item is completely sold out in the warehouse." makes the answer become yes (score +0.12).

## Fidelity

Verdict: **reliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 2.26, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 1.03, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): -0.58, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "out", "in", "in". Verdict: **unreliable**; missed thresholds: specificity.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

## Where the cited sentence's effect goes

Masking the cited sentence (replacing its tokens with a blank token) moves the score from -3.51 to -0.04. It is this gap, -3.47, that we follow through the model's computation.

- **Circuit.** If only 56 units of the model (a component taken at one position role) see the sentence, 83.5% of the gap is recovered (sufficiency; the search stops at 80.0%). These units cover 27.8% of the computation.
- **Necessity.** Depriving these 56 units of the sentence erases 100.0% of the gap.
- **Answer.** The circuit alone keeps the answer "no". Neutralizing the circuit gives the answer obtained without the sentence.
- **Specificity.** Out of 100 sets of 56 units drawn at random outside the circuit, 30 erase at least as much: p = 0.307 (threshold 0.050).

The units that read the cited sentence most strongly (share of the gap restored when only this path sees the sentence):
- `trunk.0.conv@citée`, the convolution of layer 0 of the trunk, on the cited sentence: 43.6%
- `trunk.0.conv@contexte`, the convolution of layer 0 of the trunk, on the other sentences: 8.4%
- `trunk.2.attn@contexte`, the attention of layer 2 of the trunk, on the other sentences: 1.9%

The strongest direct writes to the decision (share of the gap lost when only this write is deprived of the sentence):
- `head.0.mlp@marqueurs`, the MLP of layer 0 of the decision head, at the markers: 90.5%
- `head.1.mlp@marqueurs`, the MLP of layer 1 of the decision head, at the markers: 33.1%
- `trunk.15.mlp@marqueurs`, the MLP of layer 15 of the trunk, at the markers: 10.9%

The complete graph is in `step_9/outputs/graphs/log_stock_3.md`. These measurements concern this decision alone.
