# payment_b

Context: "The payment was rejected."
Question: "Was the payment approved?"

## Answer

The model answers **no**: P(yes) = 0.8%, score m = z_yes − z_no = -7.98.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 85.7%, score +2.99.
The context therefore flips the answer.

- Whole context: removal -10.97, masking -5.30, toward no (established).
- Whole question: removal -6.75, masking -3.31, toward no (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "rejected" (context): removal -9.85, masking -11.35, toward no (established).
- "approved" (question): removal -6.51, masking -6.92, toward no (established).
- "payment" (question): removal -4.08, masking -1.47, toward no (established).
- "." (context): removal -3.53, masking -0.09, toward no (established).

Against the answer no:
- "?" (question): removal +0.06, masking +2.40, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "Was" (question): removal -4.16, masking +2.49, toward no (uncertain).
- "The" (context): removal -3.76, masking +1.33, toward no (uncertain).
- "was" (context): removal -1.88, masking +0.61, toward no (uncertain).
- "the" (question): removal -0.88, masking +7.33, toward no (uncertain).
- "payment" (context): removal -0.33, masking +1.85, toward no (uncertain).

## Flip

By removing, from heaviest to lightest, "rejected", the answer becomes yes (score +1.87). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("rejected", "approved", "payment") moves the score back by +7.86 toward the other answer; the sum of their individual weights is +20.44.
Out of 100 removals of 3 randomly drawn words, 18 move the score back at least as much: p = 0.188.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
