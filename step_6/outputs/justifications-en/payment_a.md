# payment_a

Context: "The payment was approved."
Question: "Was the payment approved?"

## Answer

The model answers **yes**: P(yes) = 98.9%, score m = z_yes − z_no = +7.56.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 85.7%, score +2.99.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +4.57, masking +10.23, toward yes (established).
- Whole question: removal +1.37, masking +6.21, toward yes (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "approved" (context): removal +5.68, masking +4.19, toward yes (established).
- "payment" (context): removal +4.68, masking +6.09, toward yes (established).
- "approved" (question): removal +3.32, masking +4.56, toward yes (established).
- "payment" (question): removal +3.09, masking +2.53, toward yes (established).
- "was" (context): removal +2.30, masking +2.70, toward yes (established).
- "the" (question): removal +1.87, masking +1.64, toward yes (established).
- "?" (question): removal +0.08, masking +1.22, toward yes (established).
- "Was" (question): removal +0.08, masking +0.91, toward yes (established).

Against the answer yes:
- "." (context): removal -1.15, masking -1.10, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "The" (context): removal -0.39, masking +1.74, toward no (uncertain).

## Flip

By removing, from heaviest to lightest, "approved", "payment", "approved", the answer becomes no (score -3.58). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("approved", "payment", "approved") moves the score back by +11.14 toward the other answer; the sum of their individual weights is +13.68.
Out of 100 removals of 3 randomly drawn words, 2 move the score back at least as much: p = 0.030.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
