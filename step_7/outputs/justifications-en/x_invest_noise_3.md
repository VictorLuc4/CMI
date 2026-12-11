# x_invest_noise_3

**Unreliable explanation.** Missed thresholds: stability. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "The CEO of company W likes red cars, and the company doubled its profits this year."
Question: "Is company W a good investment?"

## Answer

The model answers **no**: P(yes) = 20.8%, score m = z_yes − z_no = -2.23.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 53.4%, score +0.23.
The context therefore flips the answer.

- Whole context: removal -2.45, masking -0.25, toward no (established).
- Whole question: removal +1.00, masking +0.44, toward yes (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "investment", "company", "of".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "investment" (question): removal -3.06, masking -2.87, toward no (established).
- "company" (context): removal -1.72, masking -1.41, toward no (established).
- "of" (context): removal -1.64, masking -2.38, toward no (established).
- "Is" (question): removal -1.22, masking -1.87, toward no (established).
- "W" (context): removal -1.10, masking -1.58, toward no (established).
- "year" (context): removal -1.05, masking -0.61, toward no (established).
- "likes" (context): removal -0.92, masking -0.86, toward no (established).
- "red" (context): removal -0.46, masking -0.62, toward no (established).
- "W" (question): removal -0.44, masking -0.34, toward no (established).
- "this" (context): removal -0.40, masking -0.86, toward no (established).
- "cars" (context): removal -0.31, masking -0.49, toward no (established).
- "good" (question): removal -0.12, masking -0.89, toward no (established).
- "company" (context): removal -0.11, masking -1.56, toward no (established).
- "CEO" (context): removal -0.05, masking -0.66, toward no (established).

Against the answer no:
- "profits" (context): removal +0.95, masking +0.15, toward yes (established).
- "and" (context): removal +0.42, masking +1.57, toward yes (established).
- "the" (context): removal +0.34, masking +0.25, toward yes (established).
- "company" (question): removal +0.19, masking +2.59, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "." (context): removal +2.44, masking -0.34, toward yes (uncertain).
- "?" (question): removal +0.85, masking -0.60, toward yes (uncertain).
- "its" (context): removal +0.55, masking -1.50, toward yes (uncertain).
- "," (context): removal +0.37, masking -0.37, toward yes (uncertain).
- "a" (question): removal +0.28, masking -0.47, toward yes (uncertain).
- "The" (context): removal -0.21, masking +1.74, toward no (uncertain).
- "doubled" (context): removal +0.17, masking -0.48, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "investment", the answer becomes yes (score +0.83). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.67, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.46, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.020, threshold ≤ 0.05: passes.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
