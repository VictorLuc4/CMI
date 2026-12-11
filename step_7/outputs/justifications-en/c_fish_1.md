# c_fish_1

**Unreliable explanation.** Missed thresholds: specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "In this game, fish can fly."
Question: "Can fish fly?"

## Answer

The model answers **yes**: P(yes) = 98.7%, score m = z_yes − z_no = +7.17.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 94.6%, score +4.76.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +2.41, masking +9.31, toward yes (established).
- Whole question: removal +3.65, masking +4.99, toward yes (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "fly", "fish", "fly".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "fly" (context): removal +9.44, masking +3.78, toward yes (established).
- "fish" (context): removal +7.08, masking +4.06, toward yes (established).
- "fly" (question): removal +4.92, masking +1.54, toward yes (established).
- "fish" (question): removal +4.07, masking +5.22, toward yes (established).
- "In" (context): removal +1.98, masking +1.76, toward yes (established).
- "can" (context): removal +1.28, masking +1.66, toward yes (established).
- "." (context): removal +0.89, masking +1.26, toward yes (established).
- "Can" (question): removal +0.70, masking +1.55, toward yes (established).

Against the answer yes:
- "game" (context): removal -1.36, masking -1.86, toward no (established).
- "?" (question): removal -1.08, masking -0.17, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "," (context): removal -1.25, masking +1.21, toward no (uncertain).
- "this" (context): removal -0.36, masking +1.49, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "fly", the answer becomes no (score -2.27). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.06, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 0.88, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.267, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.75, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
