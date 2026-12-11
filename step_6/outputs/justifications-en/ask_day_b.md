# ask_day_b

Context: "The meeting was moved to Friday."
Question: "Is the meeting on Monday?"

## Answer

The model answers **no**: P(yes) = 42.5%, score m = z_yes − z_no = -0.50.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 96.6%, score +5.55.
The context therefore flips the answer.

- Whole context: removal -6.06, masking -4.93, toward no (established).
- Whole question: removal -8.47, masking -0.77, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "Monday" (question): removal -5.44, masking -1.54, toward no (established).
- "on" (question): removal -3.54, masking -3.64, toward no (established).
- "meeting" (question): removal -3.29, masking -1.11, toward no (established).
- "?" (question): removal -2.91, masking -2.22, toward no (established).
- "Is" (question): removal -2.04, masking -2.33, toward no (established).
- "Friday" (context): removal -1.98, masking -1.58, toward no (established).
- "the" (question): removal -1.84, masking -1.88, toward no (established).
- "The" (context): removal -1.03, masking -0.35, toward no (established).
- "." (context): removal -0.74, masking -1.59, toward no (established).

Against the answer no:
- "was" (context): removal +0.63, masking +0.39, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "moved" (context): removal -2.21, masking +2.16, toward no (uncertain).
- "meeting" (context): removal -1.34, masking +0.36, toward no (uncertain).
- "to" (context): removal +1.00, masking -1.09, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "Monday", the answer becomes yes (score +4.94). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("Monday", "on", "meeting") moves the score back by +5.51 toward the other answer; the sum of their individual weights is +12.26.
Out of 100 removals of 3 randomly drawn words, 6 move the score back at least as much: p = 0.069.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
