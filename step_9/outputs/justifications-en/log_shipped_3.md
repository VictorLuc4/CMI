# log_shipped_3

Question: "Has the order been shipped?"

File:
- "The warehouse is covered by a red roof."
- "The order was dispatched from the warehouse on Monday."
- "The customer lives three floors up."
- "A courier recorded the parcel on its way."

## Answer

The model answers **yes**: P(yes) = 98.8%, score m = z_yes − z_no = +7.31.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 91.1%, score +3.88.
So the model would already answer yes without the file: the file does not flip the answer, it strengthens or weakens it.

- Whole file: removal +3.43, masking +7.27, toward yes (established).
- Whole question: removal +13.76, masking +12.13, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those that push toward the answer, with both references agreeing): "The order was dispatched from the warehouse on Monday.". It is a fact in favor of yes.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The order was dispatched from the warehouse on Monday.": removal +5.67, masking +8.21, toward yes (established).
- "The customer lives three floors up.": removal +1.39, masking +1.89, toward yes (established).
- "A courier recorded the parcel on its way.": removal +0.51, masking +0.51, toward yes (established).
- "The warehouse is covered by a red roof.": removal -0.30, masking -0.73, toward no (established).

## Flip

Removing, from heaviest to lightest, "The order was dispatched from the warehouse on Monday.", "The customer lives three floors up." makes the answer become no (score -0.33).

## Fidelity

Verdict: **reliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 0.94, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 0.78, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.24, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "shipped", "dispatched", "Monday". Verdict: **reliable**; missed thresholds: none.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

## Where the cited sentence's effect goes

Masking the cited sentence (replacing its tokens with a blank token) moves the score from +7.31 to -0.89. It is this gap, +8.21, that we follow through the model's computation.

- **Circuit.** If only 32 units of the model (a component taken at one position role) see the sentence, 81.3% of the gap is recovered (sufficiency; the search stops at 80.0%). These units cover 15.1% of the computation.
- **Necessity.** Depriving these 32 units of the sentence erases 100.0% of the gap.
- **Answer.** The circuit alone keeps the answer "yes". Neutralizing the circuit gives the answer obtained without the sentence.
- **Specificity.** Out of 100 sets of 32 units drawn at random outside the circuit, 31 erase at least as much: p = 0.317 (threshold 0.050).

The units that read the cited sentence most strongly (share of the gap restored when only this path sees the sentence):
- `trunk.0.conv@citée`, the convolution of layer 0 of the trunk, on the cited sentence: 110.1%
- `trunk.0.mlp@citée`, the MLP of layer 0 of the trunk, on the cited sentence: 4.9%
- `trunk.1.conv@citée`, the convolution of layer 1 of the trunk, on the cited sentence: 3.7%

The strongest direct writes to the decision (share of the gap lost when only this write is deprived of the sentence):
- `head.0.mlp@marqueurs`, the MLP of layer 0 of the decision head, at the markers: 64.5%
- `head.1.mlp@marqueurs`, the MLP of layer 1 of the decision head, at the markers: 30.7%
- `trunk.15.mlp@marqueurs`, the MLP of layer 15 of the trunk, at the markers: 4.3%

The complete graph is in `step_9/outputs/graphs/log_shipped_3.md`. These measurements concern this decision alone.
