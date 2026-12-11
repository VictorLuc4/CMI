# x_overlap_1

**Unreliable explanation.** Missed thresholds: prediction. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "The car is not red. The house is red."
Question: "Is the car red?"

## Answer

The model answers **no**: P(yes) = 49.2%, score m = z_yes − z_no = -0.05.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 95.6%, score +5.12.
The context therefore flips the answer.

- Whole context: removal -5.17, masking -1.56, toward no (established).
- Whole question: removal -0.13, masking +1.41, toward no (uncertain).
- Sentence "The house is red.": removal -0.65, masking +2.73, toward no (uncertain).
- Sentence "The car is not red.": removal +0.64, masking -1.29, toward yes (uncertain).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "not", "house", "The".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "not" (context): removal -6.84, masking -4.08, toward no (established).
- "house" (context): removal -1.82, masking -2.80, toward no (established).
- "The" (context): removal -0.78, masking -2.42, toward no (established).
- "red" (question): removal -0.24, masking -0.30, toward no (established).

Against the answer no:
- "red" (context): removal +3.96, masking +1.35, toward yes (established).
- "red" (context): removal +2.74, masking +1.03, toward yes (established).
- "Is" (question): removal +2.35, masking +5.07, toward yes (established).
- "." (context): removal +1.04, masking +3.45, toward yes (established).
- "?" (question): removal +0.83, masking +2.57, toward yes (established).
- "The" (context): removal +0.70, masking +5.27, toward yes (established).
- "car" (question): removal +0.10, masking +2.84, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "car" (context): removal +1.94, masking -1.29, toward yes (uncertain).
- "the" (question): removal -1.40, masking +4.19, toward no (uncertain).
- "is" (context): removal -1.12, masking +0.36, toward no (uncertain).
- "is" (context): removal +0.41, masking -0.67, toward yes (uncertain).
- "." (context): removal +0.08, masking -0.16, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "not", the answer becomes yes (score +6.79). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 54.00, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 175.49, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.040, threshold ≤ 0.05: passes.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.58, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 0.33, threshold ≥ 0.67: fails.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
