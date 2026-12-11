# a_meeting_1

**Unreliable explanation.** Missed thresholds: necessity, specificity. The factors below are what moved the model's score, but they are not established as the causes of its answer.

Context: "The meeting may be moved to Friday."
Question: "Is the meeting on Friday?"

## Answer

The model answers **yes**: P(yes) = 81.9%, score m = z_yes − z_no = +2.52.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 96.2%, score +5.39.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -2.87, masking -2.65, toward no (established).
- Whole question: removal -1.10, masking +2.20, toward no (uncertain).

## Elements that weighed in

Cited factors (the heaviest ones pushing toward the answer): "meeting", "Friday", "be".

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "meeting" (context): removal +2.40, masking +1.86, toward yes (established).
- "Friday" (context): removal +2.36, masking +1.28, toward yes (established).
- "be" (context): removal +2.21, masking +1.27, toward yes (established).
- "The" (context): removal +1.06, masking +0.69, toward yes (established).
- "on" (question): removal +0.81, masking +1.42, toward yes (established).
- "Friday" (question): removal +0.68, masking +2.34, toward yes (established).
- "." (context): removal +0.66, masking +0.21, toward yes (established).
- "Is" (question): removal +0.57, masking +9.1e-03, toward yes (established).
- "may" (context): removal +0.36, masking +0.86, toward yes (established).

Against the answer yes:
- "moved" (context): removal -2.51, masking -1.42, toward no (established).
- "meeting" (question): removal -1.39, masking -0.75, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "?" (question): removal -1.50, masking +1.22, toward no (uncertain).
- "to" (context): removal -0.09, masking +0.57, toward no (uncertain).
- "the" (question): removal +8.3e-03, masking -3.6e-03, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "meeting", "Friday", "be", "The", the answer becomes no (score -1.09). This is not necessarily the smallest set of words that flips the answer.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — do the cited factors, kept alone, give back the same answer? (share of the score recovered): 1.44, threshold > 0.00: passes.
- Necessity — does removing the cited factors erase the score? (share of the score erased): 0.39, threshold ≥ 0.50: fails.
- Specificity — do the cited factors weigh more than randomly chosen words? (p-value): 0.465, threshold ≤ 0.05: fails.
- Stability — do paraphrases of the same question cite the same factors? (share kept): 0.58, threshold ≥ 0.50: passes.
- Prediction — does replacing a cited factor with another word move away from the answer? (share of factors): 1.00, threshold ≥ 0.67: passes.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
