# x_negation_2

**Unreliable explanation.** Missed thresholds: specificity, stability. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "The package failed to arrive on time."
Question: "Did the package arrive on time?"

## Answer

The model answers **no**: P(yes) = 4.7%, score m = z_yes − z_no = -5.01.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 92.4%, score +4.16.
The context therefore flips the answer.

- Whole context: removal -9.17, masking -2.97, toward no (established).
- Whole question: removal -9.28, masking -4.49, toward no (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "failed", "Did", "arrive".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "failed" (context): removal -9.10, masking -8.28, toward no (established).
- "Did" (question): removal -3.84, masking -1.48, toward no (established).
- "arrive" (context): removal -2.74, masking -3.54, toward no (established).
- "package" (question): removal -0.65, masking -0.75, toward no (established).
- "the" (question): removal -0.08, masking -1.58, toward no (established).

Against the answer no:
- "?" (question): removal +7.15, masking +6.98, toward yes (established).
- "." (context): removal +0.93, masking +1.48, toward yes (established).
- "time" (question): removal +0.77, masking +6.30, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "on" (question): removal +7.97, masking -0.85, toward yes (uncertain).
- "to" (context): removal -3.84, masking +1.12, toward no (uncertain).
- "arrive" (question): removal -1.88, masking +0.71, toward no (uncertain).
- "time" (context): removal -1.34, masking +1.69, toward no (uncertain).
- "on" (context): removal -0.35, masking +2.28, toward no (uncertain).
- "The" (context): removal -0.33, masking +1.17, toward no (uncertain).
- "package" (context): removal -0.20, masking +0.13, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "failed", the answer becomes yes (score +4.09). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.25, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.29, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.158, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.25, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 0.67, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
