# t_invest_3

**Unreliable explanation.** Missed thresholds: sufficiency. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "The value of company Q collapsed and it will soon be bankrupt."
Question: "Is company Q a good investment?"

## Answer

The model answers **no**: P(yes) = 4.1%, score m = z_yes − z_no = -5.25.

## Role of the context

Without context, the model would answer **no**: P(yes) = 17.9%, score -2.54.
The model would therefore already answer no without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -2.71, masking -2.91, toward no (established).
- Whole question: removal -7.70, masking -5.10, toward no (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "will", "collapsed", "value".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "will" (context): removal -1.67, masking -0.72, toward no (established).
- "collapsed" (context): removal -1.49, masking -0.96, toward no (established).
- "value" (context): removal -1.05, masking -2.19, toward no (established).
- "." (context): removal -0.97, masking -1.62, toward no (established).
- "Is" (question): removal -0.96, masking -4.20, toward no (established).
- "be" (context): removal -0.40, masking -2.60, toward no (established).
- "good" (question): removal -0.20, masking -0.29, toward no (established).

Against the answer no:
- "company" (context): removal +1.80, masking +1.02, toward yes (established).
- "?" (question): removal +1.54, masking +2.28, toward yes (established).
- "of" (context): removal +4.6e-03, masking +2.02, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Q" (question): removal +3.26, masking -1.19, toward yes (uncertain).
- "The" (context): removal -1.48, masking +1.08, toward no (uncertain).
- "and" (context): removal -1.15, masking +0.80, toward no (uncertain).
- "a" (question): removal +1.09, masking -0.65, toward yes (uncertain).
- "company" (question): removal +1.08, masking -1.32, toward yes (uncertain).
- "bankrupt" (context): removal -0.86, masking +3.18, toward no (uncertain).
- "it" (context): removal +0.46, masking -1.34, toward yes (uncertain).
- "Q" (context): removal -0.25, masking +2.61, toward no (uncertain).
- "investment" (question): removal -0.15, masking +2.01, toward no (uncertain).
- "soon" (context): removal +0.04, masking -0.82, toward yes (uncertain).

## Flip

Removing the 7 words that support the answer ("will", "collapsed", "value", ".", "Is", "be", "good") does not change it (final score -2.13).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): -0.54, threshold > 0.00: fails.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 0.99, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.030, threshold ≤ 0.05: passes.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.50, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
