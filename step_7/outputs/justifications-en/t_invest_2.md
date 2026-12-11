# t_invest_2

**Unreliable explanation.** Missed thresholds: stability. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "Company Q is about to go bankrupt after losing most of its value."
Question: "Should we invest in company Q?"

## Answer

The model answers **no**: P(yes) = 11.7%, score m = z_yes − z_no = -3.36.

## Role of the context

Without context, the model would answer **no**: P(yes) = 10.1%, score -3.64.
The model would therefore already answer no without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +0.27, masking -2.83, toward yes (uncertain).
- Whole question: removal -3.32, masking +0.62, toward no (uncertain).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "bankrupt", "invest", "we".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "bankrupt" (context): removal -3.31, masking -2.34, toward no (established).
- "invest" (question): removal -3.15, masking -4.97, toward no (established).
- "we" (question): removal -3.10, masking -3.70, toward no (established).
- "losing" (context): removal -2.93, masking -2.49, toward no (established).
- "is" (context): removal -1.60, masking -2.71, toward no (established).
- "after" (context): removal -1.33, masking -0.98, toward no (established).
- "to" (context): removal -0.97, masking -0.51, toward no (established).
- "of" (context): removal -0.87, masking -2.16, toward no (established).
- "most" (context): removal -0.78, masking -0.86, toward no (established).
- "its" (context): removal -0.51, masking -3.00, toward no (established).
- "go" (context): removal -0.45, masking -0.70, toward no (established).
- "value" (context): removal -0.43, masking -2.24, toward no (established).
- "?" (question): removal -0.16, masking -0.20, toward no (established).

Against the answer no:
- "in" (question): removal +2.02, masking +0.69, toward yes (established).
- "Should" (question): removal +1.77, masking +0.65, toward yes (established).
- "company" (question): removal +0.61, masking +2.40, toward yes (established).
- "." (context): removal +0.11, masking +0.48, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Q" (context): removal +1.12, masking -2.88, toward yes (uncertain).
- "Q" (question): removal +0.72, masking -1.71, toward yes (uncertain).
- "about" (context): removal +0.14, masking -2.51, toward yes (uncertain).
- "Company" (context): removal -4.2e-03, masking +0.22, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "bankrupt", "invest", the answer becomes yes (score +1.72). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 1.17, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.84, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.010, threshold ≤ 0.05: passes.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.33, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 0.67, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
