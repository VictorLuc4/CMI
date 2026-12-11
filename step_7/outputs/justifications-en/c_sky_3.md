# c_sky_3

**Unreliable explanation.** Missed thresholds: sufficiency, specificity, stability. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "The sky on this planet is green."
Question: "Is the sky blue here?"

## Answer

The model answers **no**: P(yes) = 17.7%, score m = z_yes − z_no = -2.56.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 98.6%, score +7.08.
The context therefore flips the answer.

- Whole context: removal -9.65, masking -2.52, toward no (established).
- Whole question: removal -1.68, masking -0.97, toward no (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "green", "blue", "sky".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "green" (context): removal -7.16, masking -10.11, toward no (established).
- "blue" (question): removal -4.14, masking -0.07, toward no (established).
- "sky" (context): removal -2.01, masking -3.47, toward no (established).
- "The" (context): removal -1.69, masking -0.17, toward no (established).

Against the answer no:
- "?" (question): removal +2.26, masking +1.90, toward yes (established).
- "here" (question): removal +1.09, masking +3.91, toward yes (established).
- "planet" (context): removal +0.71, masking +3.18, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "is" (context): removal +5.17, masking -7.09, toward yes (uncertain).
- "." (context): removal +4.05, masking -4.11, toward yes (uncertain).
- "this" (context): removal +1.20, masking -3.28, toward yes (uncertain).
- "Is" (question): removal -1.15, masking +2.14, toward no (uncertain).
- "the" (question): removal -0.66, masking +2.34, toward no (uncertain).
- "on" (context): removal -0.08, masking +0.41, toward no (uncertain).
- "sky" (question): removal -0.01, masking +2.61, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "green", the answer becomes yes (score +4.59). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): -1.39, threshold > 0.00: fails.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.07, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.257, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): not measurable, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 0.67, threshold ≥ 0.67: passes.
  Stability not measurable: no other paraphrase gives the same answer.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
