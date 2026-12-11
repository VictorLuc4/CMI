# refund_b

Context: "The ticket cannot be refunded."
Question: "Can the ticket be refunded?"

## Answer

The model answers **no**: P(yes) = 5.0%, score m = z_yes − z_no = -4.91.

## Role of the context

Without context, the model would answer **no**: P(yes) = 34.0%, score -1.10.
So the model would already answer no without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -3.81, masking -1.36, toward no (established).
- Whole question: removal -8.29, masking -4.60, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "cannot" (context): removal -8.81, masking -8.20, toward no (established).
- "refunded" (question): removal -4.72, masking -6.35, toward no (established).
- "be" (question): removal -4.72, masking -3.98, toward no (established).
- "Can" (question): removal -4.63, masking -3.74, toward no (established).
- "be" (context): removal -2.41, masking -4.20, toward no (established).
- "refunded" (context): removal -1.04, masking -1.59, toward no (established).

Against the answer no:
- "ticket" (context): removal +0.06, masking +0.43, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "The" (context): removal -2.94, masking +0.99, toward no (uncertain).
- "the" (question): removal +1.32, masking -0.96, toward yes (uncertain).
- "?" (question): removal +0.76, masking -1.51, toward yes (uncertain).
- "." (context): removal -0.30, masking +1.18, toward no (uncertain).
- "ticket" (question): removal +0.16, masking -1.84, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "cannot" makes the answer become yes (score +3.90). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("cannot", "refunded", "be") moves the score back by +5.89 toward the other answer; the sum of their individual weights is +18.26.
Out of 100 removals of 3 randomly drawn words, 25 move the score back at least as much: p = 0.257.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
