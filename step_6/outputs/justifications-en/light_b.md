# light_b

Context: "The kitchen light is off."
Question: "Is the kitchen light on?"

## Answer

The model answers **no**: P(yes) = 19.8%, score m = z_yes − z_no = -2.33.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 98.5%, score +7.02.
The context therefore flips the answer.

- Whole context: removal -9.34, masking -7.06, toward no (established).
- Whole question: removal -13.41, masking -8.72, toward no (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "off" (context): removal -10.75, masking -11.55, toward no (established).
- "on" (question): removal -10.10, masking -7.27, toward no (established).
- "Is" (question): removal -3.68, masking -6.66, toward no (established).
- "?" (question): removal -2.33, masking -3.99, toward no (established).
- "light" (context): removal -2.32, masking -4.40, toward no (established).
- "kitchen" (context): removal -2.30, masking -5.87, toward no (established).
- "." (context): removal -1.96, masking -5.10, toward no (established).
- "the" (question): removal -1.42, masking -3.31, toward no (established).
- "The" (context): removal -0.63, masking -5.02, toward no (established).
- "is" (context): removal -0.34, masking -9.80, toward no (established).

Against the answer no:
- "light" (question): removal +2.25, masking +2.62, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "kitchen" (question): removal +1.24, masking -0.69, toward yes (uncertain).

## Flip

By removing, from heaviest to lightest, "off", the answer becomes yes (score +8.43). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("off", "on", "Is") moves the score back by +9.48 toward the other answer; the sum of their individual weights is +24.54.
Out of 100 removals of 3 randomly drawn words, 21 move the score back at least as much: p = 0.218.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
