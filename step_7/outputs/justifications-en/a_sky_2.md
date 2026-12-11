# a_sky_2

**Unreliable explanation.** Missed thresholds: sufficiency, specificity, stability, prediction. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "It is possible that the sky turns blue later."
Question: "Is the sky blue now?"

## Answer

The model answers **no**: P(yes) = 43.9%, score m = z_yes − z_no = -0.41.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 95.9%, score +5.26.
The context therefore flips the answer.

- Whole context: removal -5.67, masking +0.62, toward no (uncertain).
- Whole question: removal -5.51, masking +0.79, toward no (uncertain).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "turns", "now", "sky".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "turns" (context): removal -5.00, masking -3.85, toward no (established).
- "now" (question): removal -3.39, masking -4.92, toward no (established).
- "sky" (context): removal -2.62, masking -3.35, toward no (established).
- "sky" (question): removal -0.34, masking -4.48, toward no (established).
- "blue" (question): removal -0.16, masking -1.46, toward no (established).

Against the answer no:
- "possible" (context): removal +4.64, masking +2.66, toward yes (established).
- "." (context): removal +1.71, masking +0.54, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "the" (question): removal -4.26, masking +0.63, toward no (uncertain).
- "later" (context): removal +2.16, masking -5.49, toward yes (uncertain).
- "blue" (context): removal +1.68, masking -1.70, toward yes (uncertain).
- "the" (context): removal +1.63, masking -0.79, toward yes (uncertain).
- "?" (question): removal -1.58, masking +3.76, toward no (uncertain).
- "is" (context): removal -1.58, masking +2.76, toward no (uncertain).
- "that" (context): removal -0.47, masking +0.09, toward no (uncertain).
- "It" (context): removal +0.20, masking -3.20, toward yes (uncertain).
- "Is" (question): removal -0.10, masking +1.12, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "turns", the answer becomes yes (score +4.59). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): -0.66, threshold > 0.00: fails.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 4.06, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.455, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): not measurable, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 0.33, threshold ≥ 0.67: fails.
  Stability not measurable: no other paraphrase gives the same answer.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
