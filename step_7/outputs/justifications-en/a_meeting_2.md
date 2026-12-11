# a_meeting_2

**Unreliable explanation.** Missed thresholds: specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "There is a chance the meeting will move to Friday."
Question: "Is the meeting on Friday?"

## Answer

The model answers **yes**: P(yes) = 85.1%, score m = z_yes − z_no = +2.90.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 96.2%, score +5.39.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -2.49, masking -1.89, toward no (established).
- Whole question: removal -0.65, masking +2.95, toward no (uncertain).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "the", "Friday", "Friday".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "the" (context): removal +3.20, masking +0.45, toward yes (established).
- "Friday" (question): removal +2.96, masking +3.31, toward yes (established).
- "Friday" (context): removal +2.78, masking +4.25, toward yes (established).
- "chance" (context): removal +1.83, masking +3.54, toward yes (established).
- "meeting" (context): removal +1.32, masking +1.19, toward yes (established).
- "is" (context): removal +1.22, masking +0.67, toward yes (established).
- "on" (question): removal +1.20, masking +0.39, toward yes (established).
- "." (context): removal +0.61, masking +1.83, toward yes (established).

Against the answer yes:
- "move" (context): removal -3.28, masking -4.08, toward no (established).
- "meeting" (question): removal -1.81, masking -0.96, toward no (established).
- "There" (context): removal -0.45, masking -1.11, toward no (established).
- "will" (context): removal -0.02, masking -1.67, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "to" (context): removal -2.91, masking +2.38, toward no (uncertain).
- "Is" (question): removal +1.90, masking -0.17, toward yes (uncertain).
- "a" (context): removal +1.16, masking -2.70, toward yes (uncertain).
- "?" (question): removal -0.24, masking +1.51, toward no (uncertain).
- "the" (question): removal +0.23, masking -0.65, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "the", the answer becomes no (score -0.30). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 0.01, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 0.82, threshold ≥ 0.50: passes.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.307, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.50, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
