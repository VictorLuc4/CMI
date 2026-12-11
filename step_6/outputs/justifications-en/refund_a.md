# refund_a

Context: "The ticket can be refunded."
Question: "Can the ticket be refunded?"

## Answer

The model answers **yes**: P(yes) = 97.7%, score m = z_yes − z_no = +6.25.

## Role of the context

Without context, the model would answer **no**: P(yes) = 34.0%, score -1.10.
So the context flips the answer.

- Whole context: removal +7.36, masking +9.80, toward yes (established).
- Whole question: removal +6.53, masking +8.83, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "ticket" (context): removal +5.68, masking +3.33, toward yes (established).
- "refunded" (context): removal +5.41, masking +6.85, toward yes (established).
- "can" (context): removal +2.35, masking +2.96, toward yes (established).
- "Can" (question): removal +2.17, masking +3.32, toward yes (established).
- "ticket" (question): removal +1.99, masking +3.66, toward yes (established).
- "refunded" (question): removal +1.69, masking +6.07, toward yes (established).
- "be" (question): removal +1.27, masking +1.38, toward yes (established).
- "the" (question): removal +0.78, masking +0.73, toward yes (established).

Against the answer yes:
- "." (context): removal -0.84, masking -0.34, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "be" (context): removal -2.33, masking +0.28, toward no (uncertain).
- "The" (context): removal -0.27, masking +4.03, toward no (uncertain).
- "?" (question): removal -6.4e-03, masking +1.24, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "ticket", "refunded" makes the answer become no (score -3.53). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("ticket", "refunded", "can") moves the score back by +12.27 toward the other answer; the sum of their individual weights is +13.44.
Out of 100 removals of 3 randomly drawn words, 2 move the score back at least as much: p = 0.030.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
