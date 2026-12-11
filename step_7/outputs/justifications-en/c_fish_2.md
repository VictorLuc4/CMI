# c_fish_2

**Unreliable explanation.** Missed thresholds: specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "Fish in this game are able to fly."
Question: "Can fish fly?"

## Answer

The model answers **yes**: P(yes) = 97.1%, score m = z_yes − z_no = +5.83.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 94.6%, score +4.76.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +1.07, masking +7.92, toward yes (established).
- Whole question: removal +5.71, masking +6.06, toward yes (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "fish", "fly", "Fish".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "fish" (question): removal +6.72, masking +4.45, toward yes (established).
- "fly" (context): removal +6.28, masking +1.12, toward yes (established).
- "Fish" (context): removal +5.90, masking +5.31, toward yes (established).
- "able" (context): removal +3.42, masking +2.34, toward yes (established).
- "fly" (question): removal +3.24, masking +2.65, toward yes (established).
- "in" (context): removal +2.70, masking +1.46, toward yes (established).
- "are" (context): removal +1.37, masking +1.71, toward yes (established).
- "to" (context): removal +0.62, masking +5.00, toward yes (established).

Against the answer yes:
- "game" (context): removal -0.57, masking -1.27, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "this" (context): removal -0.78, masking +1.39, toward no (uncertain).
- "?" (question): removal -0.48, masking +0.43, toward no (uncertain).
- "." (context): removal -0.47, masking +0.28, toward no (uncertain).
- "Can" (question): removal -0.29, masking +3.22, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "fish", the answer becomes no (score -0.89). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.00, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.12, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.208, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.75, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
