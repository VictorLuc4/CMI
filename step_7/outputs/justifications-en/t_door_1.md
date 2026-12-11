# t_door_1

Context: "The door is open."
Question: "Is the door open?"

## Answer

The model answers **yes**: P(yes) = 99.9%, score m = z_yes − z_no = +11.17.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 97.7%, score +6.22.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +4.94, masking +8.35, toward yes (established).
- Whole question: removal +1.69, masking +2.74, toward yes (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "door", "open", "open".

Words on which both references agree about the direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "door" (context): removal +5.34, masking +5.36, toward yes (established).
- "open" (context): removal +4.55, masking +5.09, toward yes (established).
- "open" (question): removal +4.17, masking +6.18, toward yes (established).
- "door" (question): removal +2.25, masking +3.66, toward yes (established).
- "Is" (question): removal +1.84, masking +1.60, toward yes (established).
- "is" (context): removal +0.73, masking +4.48, toward yes (established).
- "?" (question): removal +0.18, masking +2.38, toward yes (established).
- "." (context): removal +0.15, masking +1.12, toward yes (established).

Against the answer yes:
- no word.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "The" (context): removal -1.09, masking +2.45, toward no (uncertain).
- "the" (question): removal -0.36, masking +4.17, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "door", "open", "open", the answer becomes no (score -0.65). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **reliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.66, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.06, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.030, threshold ≤ 0.05: passes.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.50, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
