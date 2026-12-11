# x_invest_noise_2

**Unreliable explanation.** Missed thresholds: specificity, stability, prediction. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "This year, the profits of company W doubled. Its CEO is fond of red cars."
Question: "Should we invest in company W?"

## Answer

The model answers **no**: P(yes) = 17.5%, score m = z_yes − z_no = -2.59.

## Role of the context

Without context, the model would answer **no**: P(yes) = 48.2%, score -0.12.
The model would therefore already answer no without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -2.47, masking -3.07, toward no (established).
- Whole question: removal -0.20, masking +2.30, toward no (uncertain).
- Sentence "Its CEO is fond of red cars.": removal -6.39, masking -8.68, toward no (established).
- Sentence "This year, the profits of company W doubled.": removal -1.11, masking -2.10, toward no (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "fond", "year", "red".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "fond" (context): removal -1.94, masking -1.13, toward no (established).
- "year" (context): removal -1.06, masking -2.03, toward no (established).
- "red" (context): removal -0.91, masking -0.83, toward no (established).
- "Should" (question): removal -0.73, masking -0.39, toward no (established).
- "W" (question): removal -0.66, masking -0.11, toward no (established).
- "is" (context): removal -0.62, masking -3.09, toward no (established).
- "." (context): removal -0.49, masking -1.38, toward no (established).
- "company" (context): removal -0.25, masking -0.72, toward no (established).
- "profits" (context): removal -0.19, masking -0.87, toward no (established).

Against the answer no:
- "company" (question): removal +1.53, masking +2.18, toward yes (established).
- "invest" (question): removal +1.20, masking +1.16, toward yes (established).
- "in" (question): removal +0.24, masking +1.21, toward yes (established).
- "cars" (context): removal +0.17, masking +0.42, toward yes (established).
- "CEO" (context): removal +0.13, masking +0.32, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "W" (context): removal +2.32, masking -3.88, toward yes (uncertain).
- "This" (context): removal +1.88, masking -1.96, toward yes (uncertain).
- "Its" (context): removal +0.65, masking -0.67, toward yes (uncertain).
- "." (context): removal +0.47, masking -2.49, toward yes (uncertain).
- "doubled" (context): removal +0.36, masking -1.61, toward yes (uncertain).
- "we" (question): removal +0.34, masking -0.72, toward yes (uncertain).
- "of" (context): removal +0.32, masking -0.96, toward yes (uncertain).
- "the" (context): removal +0.24, masking -2.26, toward yes (uncertain).
- "?" (question): removal -0.15, masking +0.78, toward no (uncertain).
- "," (context): removal +0.08, masking -1.15, toward yes (uncertain).
- "of" (context): removal +0.02, masking -1.12, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "fond", "year", "red", "Should", "W", "is", ".", the answer becomes yes (score +0.33). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 2.14, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 0.66, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.079, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 0.33, threshold ≥ 0.67: fails.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
