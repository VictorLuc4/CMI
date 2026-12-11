# x_negation_3

**Unreliable explanation.** Missed thresholds: specificity, stability. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "The package arrived late."
Question: "Did the package arrive on time?"

## Answer

The model answers **no**: P(yes) = 10.1%, score m = z_yes − z_no = -3.64.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 92.4%, score +4.16.
The context therefore flips the answer.

- Whole context: removal -7.80, masking -2.71, toward no (established).
- Whole question: removal -2.00, masking -0.07, toward no (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "late", "on", "package".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "late" (context): removal -8.63, masking -8.63, toward no (established).
- "on" (question): removal -2.50, masking -3.05, toward no (established).
- "package" (context): removal -0.83, masking -2.30, toward no (established).
- "the" (question): removal -0.62, masking -0.53, toward no (established).
- "time" (question): removal -0.61, masking -1.69, toward no (established).
- "package" (question): removal -0.60, masking -1.47, toward no (established).
- "arrived" (context): removal -0.50, masking -1.52, toward no (established).

Against the answer no:
- "Did" (question): removal +1.75, masking +2.98, toward yes (established).
- "." (context): removal +0.97, masking +2.40, toward yes (established).
- "?" (question): removal +0.50, masking +3.44, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "arrive" (question): removal -0.53, masking +0.58, toward no (uncertain).
- "The" (context): removal -0.35, masking +2.62, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "late", the answer becomes yes (score +4.99). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 1.59, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.32, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.228, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
