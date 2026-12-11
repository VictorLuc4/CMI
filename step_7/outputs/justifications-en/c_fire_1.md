# c_fire_1

**Unreliable explanation.** Missed thresholds: sufficiency, specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "In this story, fire is cold."
Question: "Is fire cold?"

## Answer

The model answers **yes**: P(yes) = 93.1%, score m = z_yes − z_no = +4.34.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 62.3%, score +0.84.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +3.50, masking +6.89, toward yes (established).
- Whole question: removal +5.35, masking +7.13, toward yes (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "cold", "fire", "cold".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "cold" (question): removal +9.56, masking +6.55, toward yes (established).
- "fire" (question): removal +8.71, masking +4.19, toward yes (established).
- "cold" (context): removal +8.58, masking +7.12, toward yes (established).
- "fire" (context): removal +7.42, masking +6.57, toward yes (established).
- "?" (question): removal +3.50, masking +4.52, toward yes (established).
- "In" (context): removal +3.47, masking +4.95, toward yes (established).
- "story" (context): removal +3.26, masking +1.01, toward yes (established).
- "is" (context): removal +3.13, masking +3.97, toward yes (established).
- "Is" (question): removal +3.00, masking +3.47, toward yes (established).
- "," (context): removal +0.83, masking +4.62, toward yes (established).

Against the answer yes:
- "this" (context): removal -0.70, masking -0.14, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "." (context): removal -1.59, masking +0.82, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "cold", the answer becomes no (score -5.22). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): -0.10, threshold > 0.00: fails.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.13, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.703, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
