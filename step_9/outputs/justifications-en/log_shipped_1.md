# log_shipped_1

Question: "Has the order been shipped?"

File:
- "The order left the warehouse on Monday."
- "The warehouse has a red roof."
- "A courier scanned the parcel in transit."
- "The customer lives on the third floor."

## Answer

The model answers **yes**: P(yes) = 95.1%, score m = z_yes − z_no = +4.94.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 91.1%, score +3.88.
So the model would already answer yes without the file: the file does not flip the answer, it strengthens or weakens it.

- Whole file: removal +1.06, masking +4.78, toward yes (established).
- Whole question: removal +12.72, masking +9.77, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those that push toward the answer, with both references agreeing): "The order left the warehouse on Monday.". It is a fact in favor of yes.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The order left the warehouse on Monday.": removal +6.95, masking +6.04, toward yes (established).
- "The customer lives on the third floor.": removal +1.67, masking +1.35, toward yes (established).
- "A courier scanned the parcel in transit.": removal +1.66, masking +2.74, toward yes (established).
- "The warehouse has a red roof.": removal +1.49, masking +0.12, toward yes (established).

## Flip

Removing, from heaviest to lightest, "The order left the warehouse on Monday." makes the answer become no (score -2.01).

## Fidelity

Verdict: **reliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 0.84, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 1.41, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.24, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "shipped", "the", "Has". Verdict: **unreliable**; missed thresholds: specificity, stability.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

## Where the cited sentence's effect goes

Masking the cited sentence (replacing its tokens with a blank token) moves the score from +4.94 to -1.10. It is this gap, +6.04, that we follow through the model's computation.

- **Circuit.** If only 38 units of the model (a component taken at one position role) see the sentence, 80.7% of the gap is recovered (sufficiency; the search stops at 80.0%). These units cover 16.1% of the computation.
- **Necessity.** Depriving these 38 units of the sentence erases 100.0% of the gap.
- **Answer.** The circuit alone keeps the answer "yes". Neutralizing the circuit gives the answer obtained without the sentence.
- **Specificity.** Out of 100 sets of 38 units drawn at random outside the circuit, 31 erase at least as much: p = 0.317 (threshold 0.050).

The units that read the cited sentence most strongly (share of the gap restored when only this path sees the sentence):
- `trunk.0.conv@citée`, the convolution of layer 0 of the trunk, on the cited sentence: 141.6%
- `trunk.0.conv@contexte`, the convolution of layer 0 of the trunk, on the other sentences: 5.7%
- `trunk.0.conv@délimiteurs`, the convolution of layer 0 of the trunk, at the delimiters: 5.1%

The strongest direct writes to the decision (share of the gap lost when only this write is deprived of the sentence):
- `head.0.mlp@marqueurs`, the MLP of layer 0 of the decision head, at the markers: 70.9%
- `head.1.mlp@marqueurs`, the MLP of layer 1 of the decision head, at the markers: 31.0%
- `trunk.15.mlp@marqueurs`, the MLP of layer 15 of the trunk, at the markers: 3.7%

The complete graph is in `step_9/outputs/graphs/log_shipped_1.md`. These measurements concern this decision alone.
