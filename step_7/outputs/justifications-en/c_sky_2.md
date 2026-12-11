# c_sky_2

**Unreliable explanation.** Missed thresholds: specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "Here the sky is always green."
Question: "Is the sky blue?"

## Answer

The model answers **yes**: P(yes) = 65.3%, score m = z_yes − z_no = +1.05.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 97.0%, score +5.78.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -4.73, masking +2.76, toward no (uncertain).
- Whole question: removal +2.79, masking +2.54, toward yes (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "blue", "?", "sky".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "blue" (question): removal +2.53, masking +5.33, toward yes (established).
- "?" (question): removal +1.48, masking +3.31, toward yes (established).
- "sky" (context): removal +0.76, masking +1.88, toward yes (established).

Against the answer yes:
- "." (context): removal -1.49, masking -3.13, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Here" (context): removal +2.43, masking -0.74, toward yes (uncertain).
- "always" (context): removal +1.00, masking -3.02, toward yes (uncertain).
- "the" (question): removal -0.93, masking +2.86, toward no (uncertain).
- "is" (context): removal -0.60, masking +1.31, toward no (uncertain).
- "Is" (question): removal -0.41, masking +2.35, toward no (uncertain).
- "green" (context): removal +0.39, masking -2.68, toward yes (uncertain).
- "the" (context): removal -0.31, masking +1.32, toward no (uncertain).
- "sky" (question): removal -0.22, masking +7.69, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "blue", the answer becomes no (score -1.48). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 8.51, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 3.81, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.089, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.67, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
