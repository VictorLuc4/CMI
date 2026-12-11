# ask_day_a

Context: "The meeting was moved to Friday."
Question: "Is the meeting on Friday?"

## Answer

The model answers **yes**: P(yes) = 91.5%, score m = z_yes − z_no = +3.95.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 96.2%, score +5.39.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -1.44, masking -1.19, toward no (established).
- Whole question: removal -4.02, masking +3.69, toward no (uncertain).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "to" (context): removal +3.48, masking +1.99, toward yes (established).
- "Friday" (context): removal +2.69, masking +2.94, toward yes (established).
- "meeting" (context): removal +1.53, masking +0.10, toward yes (established).
- "on" (question): removal +0.65, masking +0.37, toward yes (established).
- "." (context): removal +0.31, masking +1.62, toward yes (established).

Against the answer yes:
- "meeting" (question): removal -3.36, masking -1.77, toward no (established).
- "was" (context): removal -2.55, masking -1.55, toward no (established).
- "moved" (context): removal -2.25, masking -2.91, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "?" (question): removal -2.48, masking +1.48, toward no (uncertain).
- "The" (context): removal +1.39, masking -0.82, toward yes (uncertain).
- "Is" (question): removal +1.14, masking -1.27, toward yes (uncertain).
- "Friday" (question): removal -0.98, masking +2.92, toward no (uncertain).
- "the" (question): removal +0.77, masking -1.00, toward yes (uncertain).

## Flip

Removing the 5 words that support the answer ("to", "Friday", "meeting", "on", ".") does not change it (final score +3.01).

## Ranking check

Removing the 3 heaviest words together ("to", "Friday", "meeting") moves the score back by +2.06 toward the other answer; the sum of their individual weights is +7.69.
Out of 100 removals of 3 randomly drawn words, 22 move the score back at least as much: p = 0.228.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
