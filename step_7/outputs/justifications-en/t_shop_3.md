# t_shop_3

**Unreliable explanation.** Missed thresholds: sufficiency, stability. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "The shop has shut its doors for the day."
Question: "Is the shop open today?"

## Answer

The model answers **no**: P(yes) = 0.7%, score m = z_yes − z_no = -8.29.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 93.0%, score +4.31.
The context therefore flips the answer.

- Whole context: removal -12.60, masking -9.17, toward no (established).
- Whole question: removal -15.78, masking -10.85, toward no (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "shut", "today", "?".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "shut" (context): removal -14.25, masking -11.54, toward no (established).
- "today" (question): removal -12.67, masking -1.85, toward no (established).
- "?" (question): removal -11.62, masking -8.47, toward no (established).
- "its" (context): removal -9.29, masking -6.58, toward no (established).
- "shop" (context): removal -6.90, masking -8.88, toward no (established).
- "open" (question): removal -5.38, masking -11.38, toward no (established).
- "shop" (question): removal -4.92, masking -3.12, toward no (established).
- "doors" (context): removal -2.67, masking -1.09, toward no (established).
- "Is" (question): removal -2.50, masking -3.08, toward no (established).
- "The" (context): removal -1.89, masking -3.33, toward no (established).

Against the answer no:
- "has" (context): removal +2.48, masking +2.15, toward yes (established).
- "the" (context): removal +0.04, masking +0.61, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "day" (context): removal -3.45, masking +4.69, toward no (uncertain).
- "for" (context): removal +2.67, masking -0.37, toward yes (uncertain).
- "the" (question): removal +2.08, masking -2.58, toward yes (uncertain).
- "." (context): removal -1.48, masking +2.83, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "shut", the answer becomes yes (score +5.96). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): -0.23, threshold > 0.00: fails.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.75, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.030, threshold ≤ 0.05: passes.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
