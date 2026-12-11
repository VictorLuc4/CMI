# price_b

Context: "The room costs 500 dollars."
Question: "Does the room cost less than 100 dollars?"

## Answer

The model answers **no**: P(yes) = 49.6%, score m = z_yes − z_no = -0.03.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 93.2%, score +4.36.
The context therefore flips the answer.

- Whole context: removal -4.38, masking -0.51, toward no (established).
- Whole question: removal -1.41, masking -0.56, toward no (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "500" (context): removal -1.48, masking -1.44, toward no (established).
- "dollars" (context): removal -0.55, masking -0.95, toward no (established).
- "100" (question): removal -0.46, masking -1.75, toward no (established).
- "than" (question): removal -0.17, masking -0.03, toward no (established).

Against the answer no:
- "room" (context): removal +1.25, masking +0.32, toward yes (established).
- "." (context): removal +0.83, masking +0.83, toward yes (established).
- "the" (question): removal +0.38, masking +0.74, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "Does" (question): removal +0.95, masking -0.35, toward yes (uncertain).
- "less" (question): removal -0.48, masking +0.07, toward no (uncertain).
- "?" (question): removal -0.46, masking +0.50, toward no (uncertain).
- "cost" (question): removal +0.36, masking -0.40, toward yes (uncertain).
- "The" (context): removal -0.33, masking +0.17, toward no (uncertain).
- "costs" (context): removal +0.28, masking -0.09, toward yes (uncertain).
- "room" (question): removal +0.22, masking -0.30, toward yes (uncertain).
- "dollars" (question): removal +0.14, masking -0.17, toward yes (uncertain).

## Flip

By removing, from heaviest to lightest, "500", the answer becomes yes (score +1.45). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("500", "dollars", "100") moves the score back by -0.91 toward the other answer; the sum of their individual weights is +2.49.
Out of 100 removals of 3 randomly drawn words, 71 move the score back at least as much: p = 0.713.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
