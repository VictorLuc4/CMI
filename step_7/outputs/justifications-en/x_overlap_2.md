# x_overlap_2

**Unreliable explanation.** Missed thresholds: sufficiency, specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "The house is red, but the car is not."
Question: "Is the car red?"

## Answer

The model answers **no**: P(yes) = 24.2%, score m = z_yes − z_no = -1.91.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 95.6%, score +5.12.
The context therefore flips the answer.

- Whole context: removal -7.02, masking -3.42, toward no (established).
- Whole question: removal +3.51, masking +1.20, toward yes (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "house", "the", "car".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "house" (context): removal -4.42, masking -6.61, toward no (established).
- "the" (context): removal -2.36, masking -1.27, toward no (established).
- "car" (context): removal -2.11, masking -3.24, toward no (established).
- "car" (question): removal -1.59, masking -2.15, toward no (established).
- "Is" (question): removal -0.86, masking -2.08, toward no (established).
- "not" (context): removal -0.84, masking -5.92, toward no (established).

Against the answer no:
- "red" (question): removal +6.75, masking +5.39, toward yes (established).
- "red" (context): removal +5.87, masking +5.30, toward yes (established).
- "?" (question): removal +2.20, masking +1.65, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "is" (context): removal +4.50, masking -0.44, toward yes (uncertain).
- "the" (question): removal +3.95, masking -2.64, toward yes (uncertain).
- "." (context): removal +2.36, masking -0.89, toward yes (uncertain).
- "," (context): removal +2.30, masking -3.52, toward yes (uncertain).
- "is" (context): removal +0.79, masking -1.82, toward yes (uncertain).
- "but" (context): removal -0.47, masking +1.67, toward no (uncertain).
- "The" (context): removal +0.09, masking -6.7e-03, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "house", the answer becomes yes (score +2.51). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): -2.78, threshold > 0.00: fails.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.11, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.337, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.50, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 0.67, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
