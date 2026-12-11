# a_sky_3

**Unreliable explanation.** Missed thresholds: specificity, prediction. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "Later, the sky could be blue."
Question: "Is the sky blue at the moment?"

## Answer

The model answers **yes**: P(yes) = 60.3%, score m = z_yes − z_no = +0.70.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 97.8%, score +6.32.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -5.62, masking +1.51, toward no (uncertain).
- Whole question: removal -3.05, masking +2.28, toward no (uncertain).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "moment", "blue".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "moment" (question): removal +0.61, masking +0.23, toward yes (established).
- "blue" (question): removal +0.17, masking +1.93, toward yes (established).

Against the answer yes:
- "Later" (context): removal -4.72, masking -7.02, toward no (established).
- "the" (question): removal -2.78, masking -3.32, toward no (established).
- "could" (context): removal -2.57, masking -4.45, toward no (established).
- "Is" (question): removal -2.47, masking -3.21, toward no (established).
- "the" (question): removal -1.40, masking -2.87, toward no (established).
- "." (context): removal -1.34, masking -0.55, toward no (established).
- "?" (question): removal -1.34, masking -0.20, toward no (established).
- "at" (question): removal -0.99, masking -0.51, toward no (established).
- "sky" (context): removal -0.81, masking -0.22, toward no (established).
- "," (context): removal -0.61, masking -4.77, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "the" (context): removal +1.76, masking -2.86, toward yes (uncertain).
- "blue" (context): removal +1.57, masking -0.72, toward yes (uncertain).
- "sky" (question): removal +1.40, masking -1.61, toward yes (uncertain).
- "be" (context): removal +0.57, masking -0.18, toward yes (uncertain).

## Flip

Removing the 2 words that support the answer ("moment", "blue") does not change it (final score +0.29).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 2.27, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 0.59, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.267, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 0.50, threshold ≥ 0.67: fails.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
