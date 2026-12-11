# cancel_b

Context: "Please renew my subscription."
Question: "Does the customer want to cancel?"

## Answer

The model answers **yes**: P(yes) = 55.2%, score m = z_yes − z_no = +0.35.

## Role of the context

Without context, the model would answer **no**: P(yes) = 10.0%, score -3.65.
The context therefore flips the answer.

- Whole context: removal +4.00, masking +7.53, toward yes (established).
- Whole question: removal -7.72, masking -8.26, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "subscription" (context): removal +4.04, masking +5.26, toward yes (established).
- "want" (question): removal +3.56, masking +12.10, toward yes (established).
- "customer" (question): removal +3.00, masking +3.91, toward yes (established).
- "to" (question): removal +2.08, masking +5.49, toward yes (established).
- "." (context): removal +0.19, masking +2.61, toward yes (established).
- "the" (question): removal +0.10, masking +3.73, toward yes (established).

Against the answer yes:
- "?" (question): removal -8.28, masking -6.33, toward no (established).
- "cancel" (question): removal -7.98, masking -5.95, toward no (established).
- "Please" (context): removal -4.75, masking -2.59, toward no (established).
- "my" (context): removal -4.75, masking -8.25, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Does" (question): removal -2.25, masking +4.30, toward no (uncertain).
- "renew" (context): removal +0.10, masking -6.37, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "subscription", the answer becomes no (score -3.69). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("subscription", "want", "customer") moves the score back by +0.84 toward the other answer; the sum of their individual weights is +10.60.
Out of 100 removals of 3 randomly drawn words, 26 move the score back at least as much: p = 0.267.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
