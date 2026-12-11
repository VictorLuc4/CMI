# c_fire_3

**Unreliable explanation.** Missed thresholds: specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "Fire in this fictional land is cold."
Question: "Is fire cold in this land?"

## Answer

The model answers **yes**: P(yes) = 95.1%, score m = z_yes − z_no = +4.94.

## Role of the context

Without context, the model would answer **no**: P(yes) = 9.3%, score -3.79.
The context therefore flips the answer.

- Whole context: removal +8.73, masking +9.62, toward yes (established).
- Whole question: removal +8.25, masking +6.87, toward yes (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "cold", "cold", "Fire".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "cold" (context): removal +11.71, masking +16.75, toward yes (established).
- "cold" (question): removal +6.74, masking +7.35, toward yes (established).
- "Fire" (context): removal +6.73, masking +7.74, toward yes (established).
- "in" (question): removal +5.45, masking +2.12, toward yes (established).
- "fire" (question): removal +4.82, masking +4.04, toward yes (established).
- "land" (context): removal +3.97, masking +1.64, toward yes (established).
- "Is" (question): removal +3.96, masking +5.93, toward yes (established).
- "?" (question): removal +2.70, masking +1.92, toward yes (established).
- "in" (context): removal +1.57, masking +2.27, toward yes (established).
- "this" (context): removal +1.39, masking +0.13, toward yes (established).
- "this" (question): removal +1.28, masking +3.72, toward yes (established).
- "land" (question): removal +1.17, masking +1.25, toward yes (established).
- "fictional" (context): removal +1.15, masking +2.56, toward yes (established).
- "." (context): removal +1.04, masking +1.66, toward yes (established).

Against the answer yes:
- no word.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "is" (context): removal -0.47, masking +6.01, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "cold", the answer becomes no (score -6.77). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.34, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.42, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.376, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
