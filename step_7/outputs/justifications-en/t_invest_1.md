# t_invest_1

**Unreliable explanation.** Missed thresholds: sufficiency, prediction. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "Company Q lost 80 percent of its value and is going bankrupt."
Question: "Should we invest in company Q?"

## Answer

The model answers **no**: P(yes) = 42.0%, score m = z_yes − z_no = -0.54.

## Role of the context

Without context, the model would answer **no**: P(yes) = 10.1%, score -3.64.
The model would therefore already answer no without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +3.10, masking -3.9e-03, toward yes (uncertain).
- Whole question: removal -2.69, masking +1.25, toward no (uncertain).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "we", "value", "bankrupt".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "we" (question): removal -2.10, masking -2.53, toward no (established).
- "value" (context): removal -1.41, masking -2.32, toward no (established).
- "bankrupt" (context): removal -0.98, masking -0.16, toward no (established).
- "lost" (context): removal -0.79, masking -1.16, toward no (established).
- "?" (question): removal -0.49, masking -0.13, toward no (established).
- "Should" (question): removal -0.47, masking -0.85, toward no (established).
- "going" (context): removal -0.29, masking -1.23, toward no (established).
- "Q" (question): removal -0.12, masking -0.96, toward no (established).

Against the answer no:
- "and" (context): removal +0.98, masking +0.32, toward yes (established).
- "company" (question): removal +0.67, masking +4.65, toward yes (established).
- "percent" (context): removal +0.05, masking +0.22, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Q" (context): removal +3.47, masking -0.35, toward yes (uncertain).
- "in" (question): removal +1.90, masking -1.07, toward yes (uncertain).
- "80" (context): removal +1.37, masking -1.79, toward yes (uncertain).
- "its" (context): removal +0.50, masking -1.70, toward yes (uncertain).
- "Company" (context): removal -0.37, masking +4.57, toward no (uncertain).
- "." (context): removal +0.13, masking -0.57, toward yes (uncertain).
- "invest" (question): removal +0.13, masking -2.34, toward yes (uncertain).
- "is" (context): removal +0.05, masking -0.03, toward yes (uncertain).
- "of" (context): removal +0.04, masking -0.56, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "we", the answer becomes yes (score +1.56). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): -7.05, threshold > 0.00: fails.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 3.88, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.050, threshold ≤ 0.05: passes.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.58, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 0.33, threshold ≥ 0.67: fails.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
