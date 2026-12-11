# x_invest_noise_1

**Unreliable explanation.** Missed thresholds: stability, prediction. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "Company W doubled its profits this year. The CEO likes red cars."
Question: "Should we invest in company W?"

## Answer

The model answers **no**: P(yes) = 24.8%, score m = z_yes − z_no = -1.85.

## Role of the context

Without context, the model would answer **no**: P(yes) = 48.2%, score -0.12.
The model would therefore already answer no without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -1.73, masking -2.25, toward no (established).
- Whole question: removal -3.35, masking -0.18, toward no (established).
- Sentence "The CEO likes red cars.": removal -6.18, masking -5.47, toward no (established).
- Sentence "Company W doubled its profits this year.": removal -0.16, masking -0.18, toward no (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "this", "its", "W".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "this" (context): removal -1.05, masking -0.91, toward no (established).
- "its" (context): removal -1.01, masking -1.67, toward no (established).
- "W" (question): removal -0.93, masking -0.92, toward no (established).
- "?" (question): removal -0.85, masking -0.90, toward no (established).
- "doubled" (context): removal -0.71, masking -1.95, toward no (established).
- "The" (context): removal -0.48, masking -0.35, toward no (established).
- "year" (context): removal -0.47, masking -0.63, toward no (established).
- "cars" (context): removal -0.23, masking -0.63, toward no (established).
- "Should" (question): removal -0.14, masking -1.07, toward no (established).
- "." (context): removal -0.05, masking -1.06, toward no (established).

Against the answer no:
- "invest" (question): removal +1.55, masking +1.11, toward yes (established).
- "company" (question): removal +0.73, masking +2.25, toward yes (established).
- "profits" (context): removal +0.59, masking +0.15, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "likes" (context): removal +1.78, masking -0.44, toward yes (uncertain).
- "W" (context): removal +1.41, masking -1.58, toward yes (uncertain).
- "Company" (context): removal -0.44, masking +1.88, toward no (uncertain).
- "CEO" (context): removal +0.29, masking -0.89, toward yes (uncertain).
- "we" (question): removal +0.24, masking -0.66, toward yes (uncertain).
- "in" (question): removal +0.05, masking -0.72, toward yes (uncertain).
- "." (context): removal +0.04, masking -1.73, toward yes (uncertain).
- "red" (context): removal +7.2e-04, masking -0.66, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "this", "its", "W", the answer becomes yes (score +0.51). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.09, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.28, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.030, threshold ≤ 0.05: passes.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 0.33, threshold ≥ 0.67: fails.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
