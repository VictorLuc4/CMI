# t_door_3

**Unreliable explanation.** Missed thresholds: necessity, specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "Someone left the door open."
Question: "Is the door open right now?"

## Answer

The model answers **yes**: P(yes) = 96.7%, score m = z_yes − z_no = +5.62.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 98.8%, score +7.39.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -1.76, masking +6.45, toward no (uncertain).
- Whole question: removal -0.27, masking +2.01, toward no (uncertain).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "open", "?", "now".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "open" (question): removal +2.75, masking +1.33, toward yes (established).
- "?" (question): removal +0.75, masking +0.60, toward yes (established).
- "now" (question): removal +0.67, masking +0.20, toward yes (established).
- "left" (context): removal +0.59, masking +0.17, toward yes (established).
- "door" (context): removal +0.17, masking +1.23, toward yes (established).

Against the answer yes:
- "Is" (question): removal -0.67, masking -1.01, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "right" (question): removal +2.08, masking -0.14, toward yes (uncertain).
- "open" (context): removal +1.36, masking -2.26, toward yes (uncertain).
- "the" (question): removal -1.35, masking +0.64, toward no (uncertain).
- "door" (question): removal +0.80, masking -0.62, toward yes (uncertain).
- "Someone" (context): removal +0.63, masking -0.04, toward yes (uncertain).
- "." (context): removal +0.50, masking -0.78, toward yes (uncertain).
- "the" (context): removal -0.14, masking +0.77, toward no (uncertain).

## Flip

Removing the 5 words that support the answer ("open", "?", "now", "left", "door") does not change it (final score +1.04).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.03, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 0.42, threshold ≥ 0.50: fails.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.356, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.50, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
