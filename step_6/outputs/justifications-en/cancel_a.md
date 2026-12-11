# cancel_a

Context: "Please cancel my subscription."
Question: "Does the customer want to cancel?"

## Answer

The model answers **yes**: P(yes) = 99.3%, score m = z_yes − z_no = +8.26.

## Role of the context

Without context, the model would answer **no**: P(yes) = 10.0%, score -3.65.
The context therefore flips the answer.

- Whole context: removal +11.92, masking +15.45, toward yes (established).
- Whole question: removal +0.34, masking +4.36, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "cancel" (context): removal +8.02, masking +1.55, toward yes (established).
- "subscription" (context): removal +5.65, masking +6.82, toward yes (established).
- "Does" (question): removal +1.81, masking +1.43, toward yes (established).
- "Please" (context): removal +0.88, masking +1.60, toward yes (established).
- "cancel" (question): removal +0.83, masking +10.82, toward yes (established).

Against the answer yes:
- "." (context): removal -1.20, masking -1.42, toward no (established).
- "want" (question): removal -1.01, masking -2.78, toward no (established).
- "to" (question): removal -0.93, masking -0.10, toward no (established).
- "customer" (question): removal -0.93, masking -0.64, toward no (established).
- "?" (question): removal -0.04, masking -1.7e-04, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "the" (question): removal +0.52, masking -0.99, toward yes (uncertain).
- "my" (context): removal -0.19, masking +0.49, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "cancel", "subscription", the answer becomes no (score -0.43). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("cancel", "subscription", "Does") moves the score back by +10.70 toward the other answer; the sum of their individual weights is +15.47.
Out of 100 removals of 3 randomly drawn words, 6 move the score back at least as much: p = 0.069.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
