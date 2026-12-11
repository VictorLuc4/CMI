# c_sky_1

**Unreliable explanation.** Missed thresholds: sufficiency, specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "In this world, the sky is green."
Question: "Is the sky blue?"

## Answer

The model answers **yes**: P(yes) = 63.9%, score m = z_yes − z_no = +0.95.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 97.0%, score +5.78.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -4.83, masking +2.65, toward no (uncertain).
- Whole question: removal -0.29, masking +2.03, toward no (uncertain).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "?", "sky", "sky".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "?" (question): removal +3.28, masking +3.18, toward yes (established).
- "sky" (question): removal +1.72, masking +5.49, toward yes (established).
- "sky" (context): removal +1.52, masking +3.43, toward yes (established).
- "," (context): removal +0.82, masking +2.64, toward yes (established).
- "world" (context): removal +0.82, masking +2.07, toward yes (established).
- "this" (context): removal +0.09, masking +4.59, toward yes (established).

Against the answer yes:
- "green" (context): removal -2.60, masking -6.33, toward no (established).
- "is" (context): removal -0.38, masking -3.96, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Is" (question): removal -1.60, masking +0.56, toward no (uncertain).
- "In" (context): removal +1.13, masking -0.28, toward yes (uncertain).
- "." (context): removal +0.68, masking -4.49, toward yes (uncertain).
- "the" (context): removal -0.65, masking +1.47, toward no (uncertain).
- "the" (question): removal -0.57, masking +1.65, toward no (uncertain).
- "blue" (question): removal -0.18, masking +2.46, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "?", the answer becomes no (score -2.33). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): -0.45, threshold > 0.00: fails.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 3.79, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.119, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
