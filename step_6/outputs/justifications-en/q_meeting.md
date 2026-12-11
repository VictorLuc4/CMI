# q_meeting

Context: "The meeting room has a projector. The meeting was cancelled."
Question: "Is the meeting still happening?"

## Answer

The model answers **no**: P(yes) = 0.2%, score m = z_yes − z_no = -10.56.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 97.9%, score +6.39.
So the context flips the answer.

- Whole context: removal -16.95, masking -12.01, toward no (established).
- Whole question: removal -3.17, masking -3.07, toward no (established).
- Sentence "The meeting was cancelled.": removal -8.68, masking -7.99, toward no (established).
- Sentence "The meeting room has a projector.": removal +1.22, masking -3.44, toward yes (uncertain).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "cancelled" (context): removal -7.72, masking -8.71, toward no (established).
- "still" (question): removal -5.52, masking -6.86, toward no (established).
- "Is" (question): removal -4.21, masking -2.04, toward no (established).
- "meeting" (question): removal -3.65, masking -2.71, toward no (established).
- "?" (question): removal -3.05, masking -2.77, toward no (established).
- "was" (context): removal -2.31, masking -3.61, toward no (established).
- "happening" (question): removal -2.20, masking -6.37, toward no (established).
- "." (context): removal -1.95, masking -0.56, toward no (established).
- "the" (question): removal -1.84, masking -2.96, toward no (established).
- "projector" (context): removal -1.83, masking -0.95, toward no (established).
- "meeting" (context): removal -1.46, masking -0.09, toward no (established).
- "meeting" (context): removal -1.18, masking -0.37, toward no (established).
- "." (context): removal -0.69, masking -1.96, toward no (established).
- "The" (context): removal -0.58, masking -2.56, toward no (established).

Against the answer no:
- no words.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "The" (context): removal -0.95, masking +1.49, toward no (uncertain).
- "room" (context): removal +0.84, masking -1.31, toward yes (uncertain).
- "has" (context): removal +0.16, masking -0.77, toward yes (uncertain).
- "a" (context): removal +0.06, masking -1.08, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "cancelled", "still", "Is", "meeting", "?", "was" makes the answer become yes (score +0.17). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("cancelled", "still", "Is") moves the score back by +9.83 toward the other answer; the sum of their individual weights is +17.45.
Out of 100 removals of 3 randomly drawn words, 3 move the score back at least as much: p = 0.040.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
