# t_shop_2

**Unreliable explanation.** Missed thresholds: specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "Today the shop is not open."
Question: "Is the shop open today?"

## Answer

The model answers **no**: P(yes) = 5.2%, score m = z_yes − z_no = -4.83.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 93.0%, score +4.31.
The context therefore flips the answer.

- Whole context: removal -9.15, masking -6.60, toward no (established).
- Whole question: removal -9.52, masking -4.44, toward no (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "not", "open", "open".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "not" (context): removal -11.59, masking -9.21, toward no (established).
- "open" (question): removal -6.24, masking -6.76, toward no (established).
- "open" (context): removal -2.67, masking -0.10, toward no (established).
- "the" (question): removal -0.21, masking -2.72, toward no (established).

Against the answer no:
- "today" (question): removal +1.40, masking +2.05, toward yes (established).
- "?" (question): removal +0.75, masking +5.06, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Is" (question): removal -3.73, masking +1.45, toward no (uncertain).
- "is" (context): removal +2.11, masking -3.38, toward yes (uncertain).
- "the" (context): removal -1.43, masking +0.47, toward no (uncertain).
- "shop" (question): removal +0.81, masking -2.54, toward yes (uncertain).
- "shop" (context): removal +0.73, masking -0.78, toward yes (uncertain).
- "." (context): removal -0.40, masking +5.65, toward no (uncertain).
- "Today" (context): removal -0.25, masking +3.45, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "not", the answer becomes yes (score +6.75). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 1.13, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.88, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.198, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.50, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
