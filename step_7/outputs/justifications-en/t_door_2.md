# t_door_2

**Unreliable explanation.** Missed thresholds: sufficiency, specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "The front door has been left open."
Question: "Is the door open?"

## Answer

The model answers **yes**: P(yes) = 98.1%, score m = z_yes − z_no = +6.53.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 97.7%, score +6.22.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +0.31, masking +3.97, toward yes (established).
- Whole question: removal -0.72, masking -0.58, toward no (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "open", "been", "open".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "open" (context): removal +6.99, masking +4.47, toward yes (established).
- "been" (context): removal +2.86, masking +2.74, toward yes (established).
- "open" (question): removal +2.16, masking +0.61, toward yes (established).
- "door" (context): removal +1.70, masking +3.20, toward yes (established).
- "front" (context): removal +1.45, masking +0.08, toward yes (established).
- "has" (context): removal +1.36, masking +1.67, toward yes (established).
- "The" (context): removal +1.10, masking +0.17, toward yes (established).
- "?" (question): removal +0.75, masking +0.49, toward yes (established).

Against the answer yes:
- "left" (context): removal -2.33, masking -0.19, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Is" (question): removal +1.73, masking -0.64, toward yes (uncertain).
- "the" (question): removal -1.53, masking +0.31, toward no (uncertain).
- "." (context): removal -0.36, masking +0.41, toward no (uncertain).
- "door" (question): removal +0.23, masking -1.08, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "open", the answer becomes no (score -0.46). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): -0.27, threshold > 0.00: fails.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 0.84, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.139, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
