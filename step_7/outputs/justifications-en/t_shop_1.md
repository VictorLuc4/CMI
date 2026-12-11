# t_shop_1

**Unreliable explanation.** Missed thresholds: sufficiency, specificity, stability. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "The shop is closed today."
Question: "Is the shop open today?"

## Answer

The model answers **no**: P(yes) = 1.7%, score m = z_yes − z_no = -6.80.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 93.0%, score +4.31.
The context therefore flips the answer.

- Whole context: removal -11.12, masking -8.65, toward no (established).
- Whole question: removal -9.82, masking -8.04, toward no (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "closed", "open", "shop".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "closed" (context): removal -12.47, masking -11.67, toward no (established).
- "open" (question): removal -9.27, masking -6.93, toward no (established).
- "shop" (context): removal -2.83, masking -2.48, toward no (established).
- "today" (context): removal -2.61, masking -0.06, toward no (established).
- "shop" (question): removal -2.60, masking -4.43, toward no (established).
- "The" (context): removal -2.53, masking -3.92, toward no (established).
- "Is" (question): removal -2.42, masking -0.46, toward no (established).
- "." (context): removal -1.96, masking -4.36, toward no (established).
- "today" (question): removal -1.54, masking -0.25, toward no (established).
- "is" (context): removal -0.22, masking -9.19, toward no (established).

Against the answer no:
- no word.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "?" (question): removal +3.39, masking -0.89, toward yes (uncertain).
- "the" (question): removal +0.73, masking -2.38, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "closed", the answer becomes yes (score +5.67). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): -0.22, threshold > 0.00: fails.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.14, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.347, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.25, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
