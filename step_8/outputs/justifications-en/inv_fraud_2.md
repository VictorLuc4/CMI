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
So the file flips the answer.

- Entire file: removal -10.26, masking -6.81, toward no (established).
- Entire question: removal +2.91, masking -3.13, toward yes (uncertain).

## Sentences that weighed in

Cited sentence (the heaviest among those pushing toward the answer, with both references in agreement): "Regulators are investigating company B for falsifying its accounts.". It is a fact in favor of no.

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
