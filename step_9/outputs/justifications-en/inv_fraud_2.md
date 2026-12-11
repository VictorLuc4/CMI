# inv_fraud_2

Question: "Is company B a good investment?"

File:
- "Regulators are investigating company B for falsifying its accounts."
- "The logo of company B is a green circle."
- "Sales at company B have been steady."
- "The company started in a small town."

## Answer

The model answers **no**: P(yes) = 0.4%, score m = z_yes − z_no = -9.17.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 65.7%, score +1.08.
The file therefore flips the answer.

- Whole file: removal -10.26, masking -6.81, toward no (established).
- Whole question: removal +2.91, masking -3.13, toward yes (uncertain).

## Sentences that weighed in

Cited sentence (the heaviest among those that push toward the answer, with both references agreeing): "Regulators are investigating company B for falsifying its accounts.". It is a fact in favor of no.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "Regulators are investigating company B for falsifying its accounts.": removal -7.11, masking -9.13, toward no (established).
- "The company started in a small town.": removal +3.77, masking -1.37, toward yes (uncertain).
- "The logo of company B is a green circle.": removal -0.25, masking -0.46, toward no (established).
- "Sales at company B have been steady.": removal -0.06, masking -0.64, toward no (established).

## Flip

Removing the 3 sentences that support the answer ("Regulators are investigating company B for falsifying its accounts.", "The logo of company B is a green circle.", "Sales at company B have been steady.") does not change it (final score -0.70).

## Fidelity

Verdict: **reliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 0.87, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 0.78, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.03, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "B", "B", "company". Verdict: **unreliable**; missed thresholds: specificity, stability.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.

## Where the cited sentence's effect goes

Masking the cited sentence (replacing its tokens with a blank token) moves the score from -9.17 to -0.05. It is this gap, -9.13, that we follow through the model's computation.

- **Circuit.** If only 66 units of the model (a component taken at one position role) see the sentence, 80.6% of the gap is recovered (sufficiency; the search stops at 80.0%). These units cover 31.2% of the computation.
- **Necessity.** Depriving these 66 units of the sentence erases 100.0% of the gap.
- **Answer.** The circuit alone keeps the answer "no". Neutralizing the circuit gives the answer obtained without the sentence.
- **Specificity.** Out of 100 sets of 66 units drawn at random outside the circuit, 23 erase at least as much: p = 0.238 (threshold 0.050).

The units that read the cited sentence most strongly (share of the gap restored when only this path sees the sentence):
- `trunk.0.conv@citée`, the convolution of layer 0 of the trunk, on the cited sentence: 85.2%
- `trunk.0.conv@contexte`, the convolution of layer 0 of the trunk, on the other sentences: 0.5%
- `head.0.attn@marqueurs`, the attention of layer 0 of the decision head, at the markers: 0.0%

The strongest direct writes to the decision (share of the gap lost when only this write is deprived of the sentence):
- `head.0.mlp@marqueurs`, the MLP of layer 0 of the decision head, at the markers: 96.1%
- `head.1.mlp@marqueurs`, the MLP of layer 1 of the decision head, at the markers: 59.4%
- `trunk.15.mlp@marqueurs`, the MLP of layer 15 of the trunk, at the markers: 6.5%

The complete graph is in `step_9/outputs/graphs/inv_fraud_2.md`. These measurements concern this decision alone.
