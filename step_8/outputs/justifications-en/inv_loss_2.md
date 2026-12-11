# inv_loss_2

**Unreliable explanation.** Missed thresholds: specificity, stability. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Is company C a good investment?"

File:
- "Staff at company C wear grey uniforms."
- "The CEO of company C quit last month."
- "Company C has not made a profit in ten years."
- "The company pays for a local football club."

## Answer

The model answers **no**: P(yes) = 1.0%, score m = z_yes − z_no = -7.63.

## Role of the context

Without the file, the model would answer **no**: P(yes) = 32.8%, score -1.19.
So the model would already answer no without the file: the file does not flip the answer, it strengthens or weakens it.

- Entire file: removal -6.43, masking -6.60, toward no (established).
- Entire question: removal -1.29, masking -1.79, toward no (established).

## Sentences that weighed in

Cited sentence (the heaviest among those pushing toward the answer, with both references in agreement): "Company C has not made a profit in ten years.". It is a fact in favor of no.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "Company C has not made a profit in ten years.": removal -4.33, masking -6.84, toward no (established).
- "Staff at company C wear grey uniforms.": removal +2.38, masking -0.88, toward yes (uncertain).
- "The company pays for a local football club.": removal -2.33, masking -6.28, toward no (established).
- "The CEO of company C quit last month.": removal -1.32, masking -3.70, toward no (established).

## Flip

Removing the 3 sentences that support the answer ("Company C has not made a profit in ten years.", "The company pays for a local football club.", "The CEO of company C quit last month.") does not change it (final score -1.12).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 0.79, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 0.57, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.54, threshold ≤ 0.50: fails.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "not", "investment", "good". Verdict: **unreliable**; missed thresholds: stability.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
