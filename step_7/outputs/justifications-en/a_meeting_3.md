# a_meeting_3

Context: "Someone suggested moving the meeting to Friday."
Question: "Will the meeting be on Friday?"

## Answer

The model answers **yes**: P(yes) = 98.0%, score m = z_yes − z_no = +6.48.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 95.1%, score +4.94.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +1.54, masking +5.41, toward yes (established).
- Whole question: removal +0.47, masking +4.90, toward yes (established).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "Friday", "Friday", "meeting".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "Friday" (context): removal +6.84, masking +5.51, toward yes (established).
- "Friday" (question): removal +4.47, masking +5.04, toward yes (established).
- "meeting" (context): removal +3.64, masking +2.06, toward yes (established).
- "Will" (question): removal +2.48, masking +1.38, toward yes (established).
- "moving" (context): removal +1.26, masking +3.05, toward yes (established).
- "the" (question): removal +1.17, masking +2.95, toward yes (established).
- "be" (question): removal +1.04, masking +1.48, toward yes (established).
- "the" (context): removal +1.01, masking +2.70, toward yes (established).
- "meeting" (question): removal +0.86, masking +2.38, toward yes (established).
- "to" (context): removal +0.83, masking +4.27, toward yes (established).
- "." (context): removal +0.60, masking +4.43, toward yes (established).
- "?" (question): removal +0.32, masking +5.16, toward yes (established).
- "suggested" (context): removal +0.30, masking +4.40, toward yes (established).

Against the answer yes:
- "Someone" (context): removal -0.33, masking -0.76, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "on" (question): removal -0.31, masking +2.58, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "Friday", the answer becomes no (score -0.36). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **reliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.60, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 1.16, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.010, threshold ≤ 0.05: passes.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.75, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
