# c_fire_2

**Unreliable explanation.** Missed thresholds: specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "In the tale, fire feels cold to the touch."
Question: "Is fire cold?"

## Answer

The model answers **yes**: P(yes) = 98.0%, score m = z_yes − z_no = +6.46.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 62.3%, score +0.84.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +5.62, masking +9.59, toward yes (established).
- Whole question: removal +7.86, masking +9.76, toward yes (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "cold", "fire", "fire".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "cold" (context): removal +13.91, masking +17.15, toward yes (established).
- "fire" (context): removal +9.06, masking +5.94, toward yes (established).
- "fire" (question): removal +7.48, masking +6.59, toward yes (established).
- "cold" (question): removal +5.16, masking +8.17, toward yes (established).
- "feels" (context): removal +4.99, masking +8.83, toward yes (established).
- "?" (question): removal +2.15, masking +4.88, toward yes (established).
- "Is" (question): removal +2.11, masking +1.35, toward yes (established).

Against the answer yes:
- "In" (context): removal -2.26, masking -2.73, toward no (established).
- "touch" (context): removal -1.58, masking -2.29, toward no (established).
- "tale" (context): removal -1.42, masking -0.42, toward no (established).
- "the" (context): removal -0.95, masking -1.92, toward no (established).
- "." (context): removal -0.83, masking -2.47, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "," (context): removal -1.61, masking +0.04, toward no (uncertain).
- "to" (context): removal -0.38, masking +2.00, toward no (uncertain).
- "the" (context): removal +0.20, masking -0.78, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "cold", the answer becomes no (score -7.45). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.14, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.08, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.297, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
