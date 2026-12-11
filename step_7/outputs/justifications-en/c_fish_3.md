# c_fish_3

**Unreliable explanation.** Missed thresholds: specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "This game lets fish fly."
Question: "Can fish fly in this game?"

## Answer

The model answers **yes**: P(yes) = 97.2%, score m = z_yes − z_no = +5.93.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 58.2%, score +0.55.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +5.38, masking +9.61, toward yes (established).
- Whole question: removal +5.20, masking +6.68, toward yes (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "fish", "Can", "fish".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "fish" (context): removal +10.61, masking +5.04, toward yes (established).
- "Can" (question): removal +5.09, masking +5.38, toward yes (established).
- "fish" (question): removal +4.84, masking +3.10, toward yes (established).
- "lets" (context): removal +2.26, masking +3.69, toward yes (established).
- "in" (question): removal +1.23, masking +1.50, toward yes (established).
- "." (context): removal +0.69, masking +1.76, toward yes (established).
- "fly" (question): removal +0.59, masking +0.73, toward yes (established).
- "This" (context): removal +0.45, masking +3.93, toward yes (established).
- "game" (context): removal +0.43, masking +1.82, toward yes (established).
- "this" (question): removal +0.12, masking +0.86, toward yes (established).

Against the answer yes:
- no word.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "fly" (context): removal +8.51, masking -0.39, toward yes (uncertain).
- "game" (question): removal -0.77, masking +0.41, toward no (uncertain).
- "?" (question): removal +0.35, masking -0.36, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "fish", the answer becomes no (score -4.68). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.99, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 0.52, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.614, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.50, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
