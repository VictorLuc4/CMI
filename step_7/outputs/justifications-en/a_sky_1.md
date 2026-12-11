# a_sky_1

**Unreliable explanation.** Missed thresholds: specificity, stability. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "The sky might be blue later."
Question: "Is the sky blue now?"

## Answer

The model answers **yes**: P(yes) = 91.6%, score m = z_yes − z_no = +3.98.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 95.9%, score +5.26.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -1.28, masking +3.20, toward no (uncertain).
- Whole question: removal -0.63, masking +4.80, toward no (uncertain).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "blue", "be", "The".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "blue" (context): removal +5.47, masking +5.39, toward yes (established).
- "be" (context): removal +1.31, masking +4.06, toward yes (established).
- "The" (context): removal +1.01, masking +0.93, toward yes (established).
- "sky" (question): removal +0.96, masking +0.72, toward yes (established).
- "later" (context): removal +0.75, masking +0.28, toward yes (established).
- "." (context): removal +0.04, masking +2.77, toward yes (established).

Against the answer yes:
- "might" (context): removal -1.87, masking -3.00, toward no (established).
- "the" (question): removal -0.95, masking -2.20, toward no (established).
- "Is" (question): removal -0.27, masking -0.41, toward no (established).
- "?" (question): removal -0.22, masking -1.55, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "blue" (question): removal -2.55, masking +1.07, toward no (uncertain).
- "now" (question): removal -0.99, masking +4.95, toward no (uncertain).
- "sky" (context): removal -0.23, masking +0.54, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "blue", the answer becomes no (score -1.49). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.13, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.91, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.139, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.33, threshold ≥ 0.50: fails.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
