# x_negation_1

**Unreliable explanation.** Missed thresholds: specificity, stability. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "The package did not arrive on time."
Question: "Did the package arrive on time?"

## Answer

The model answers **no**: P(yes) = 1.3%, score m = z_yes − z_no = -7.24.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 92.4%, score +4.16.
The context therefore flips the answer.

- Whole context: removal -11.40, masking -5.20, toward no (established).
- Whole question: removal -11.00, masking -6.74, toward no (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "not", "time", "Did".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "not" (context): removal -15.00, masking -6.03, toward no (established).
- "time" (context): removal -5.63, masking -2.52, toward no (established).
- "Did" (question): removal -5.07, masking -0.56, toward no (established).
- "arrive" (question): removal -4.13, masking -1.86, toward no (established).
- "on" (context): removal -2.92, masking -1.41, toward no (established).
- "package" (question): removal -2.19, masking -1.36, toward no (established).
- "package" (context): removal -1.63, masking -0.87, toward no (established).
- "did" (context): removal -1.12, masking -5.41, toward no (established).
- "the" (question): removal -1.08, masking -1.68, toward no (established).
- "arrive" (context): removal -0.62, masking -6.72, toward no (established).

Against the answer no:
- "?" (question): removal +5.06, masking +1.91, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "on" (question): removal +3.93, masking -3.11, toward yes (uncertain).
- "time" (question): removal -3.28, masking +1.12, toward no (uncertain).
- "The" (context): removal -2.21, masking +1.26, toward no (uncertain).
- "." (context): removal +1.21, masking -1.09, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "not", the answer becomes yes (score +7.76). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.35, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.44, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.168, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.25, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 0.67, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
