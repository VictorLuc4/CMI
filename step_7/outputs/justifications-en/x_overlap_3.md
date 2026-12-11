# x_overlap_3

Context: "The car isn't red; the house is."
Question: "Is the car red?"

## Answer

The model answers **no**: P(yes) = 12.7%, score m = z_yes − z_no = -3.21.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 95.6%, score +5.12.
The context therefore flips the answer.

- Whole context: removal -8.32, masking -4.83, toward no (established).
- Whole question: removal -3.71, masking -2.45, toward no (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "isn't", "red", "house".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "isn't" (context): removal -8.44, masking -5.11, toward no (established).
- "red" (question): removal -3.75, masking -2.96, toward no (established).
- "house" (context): removal -3.00, masking -2.95, toward no (established).
- "car" (question): removal -2.49, masking -2.23, toward no (established).
- ";" (context): removal -1.57, masking -1.24, toward no (established).
- "." (context): removal -0.64, masking -1.29, toward no (established).

Against the answer no:
- "red" (context): removal +3.96, masking +4.5e-03, toward yes (established).
- "the" (context): removal +0.84, masking +2.04, toward yes (established).
- "Is" (question): removal +0.71, masking +4.93, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "the" (question): removal -1.92, masking +3.80, toward no (uncertain).
- "?" (question): removal +1.37, masking -0.16, toward yes (uncertain).
- "The" (context): removal -1.11, masking +0.12, toward no (uncertain).
- "is" (context): removal +0.69, masking -2.68, toward yes (uncertain).
- "car" (context): removal +0.33, masking -3.38, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "isn't", the answer becomes yes (score +5.23). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **reliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 1.70, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.95, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.050, threshold ≤ 0.05: passes.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.50, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 0.67, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
