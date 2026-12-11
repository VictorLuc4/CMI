# drink_a

Context: "Anna ordered coffee, not tea."
Question: "Did Anna order coffee?"

## Answer

The model answers **yes**: P(yes) = 96.2%, score m = z_yes − z_no = +5.37.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 96.0%, score +5.29.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +0.08, masking -0.13, toward yes (uncertain).
- Whole question: removal -0.43, masking +0.18, toward no (uncertain).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "coffee" (context): removal +8.30, masking +8.02, toward yes (established).
- "order" (question): removal +3.99, masking +2.76, toward yes (established).
- "ordered" (context): removal +2.28, masking +6.40, toward yes (established).
- "not" (context): removal +1.52, masking +1.28, toward yes (established).
- "," (context): removal +1.23, masking +3.44, toward yes (established).
- "coffee" (question): removal +0.33, masking +2.12, toward yes (established).

Against the answer yes:
- "Anna" (question): removal -2.51, masking -2.28, toward no (established).
- "." (context): removal -1.09, masking -0.93, toward no (established).
- "Did" (question): removal -0.39, masking -0.77, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "tea" (context): removal +2.17, masking -0.95, toward yes (uncertain).
- "Anna" (context): removal +0.59, masking -1.04, toward yes (uncertain).
- "?" (question): removal -0.10, masking +3.50, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "coffee", the answer becomes no (score -2.93). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("coffee", "order", "ordered") moves the score back by +9.87 toward the other answer; the sum of their individual weights is +14.57.
Out of 100 removals of 3 randomly drawn words, 3 move the score back at least as much: p = 0.040.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
