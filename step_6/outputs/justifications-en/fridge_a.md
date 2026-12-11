# fridge_a

Context: "The fridge is full."
Question: "Is there food in the fridge?"

## Answer

The model answers **yes**: P(yes) = 94.8%, score m = z_yes − z_no = +4.85.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 99.3%, score +8.15.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -3.30, masking -2.07, toward no (established).
- Whole question: removal -0.98, masking +2.60, toward no (uncertain).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "in" (question): removal +3.12, masking +0.11, toward yes (established).
- "fridge" (question): removal +2.51, masking +2.31, toward yes (established).
- "fridge" (context): removal +2.27, masking +3.31, toward yes (established).
- "there" (question): removal +2.08, masking +3.26, toward yes (established).
- "food" (question): removal +1.04, masking +4.91, toward yes (established).

Against the answer yes:
- "full" (context): removal -1.87, masking -1.28, toward no (established).
- "The" (context): removal -1.56, masking -1.30, toward no (established).
- "?" (question): removal -0.46, masking -0.91, toward no (established).
- "Is" (question): removal -0.32, masking -0.02, toward no (established).
- "is" (context): removal -0.28, masking -1.56, toward no (established).
- "." (context): removal -0.02, masking -3.04, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "the" (question): removal +1.40, masking -0.72, toward yes (uncertain).

## Flip

Removing the 5 words that support the answer ("in", "fridge", "fridge", "there", "food") does not change it (final score +1.67).

## Ranking check

Removing the 3 heaviest words together ("in", "fridge", "fridge") moves the score back by +4.57 toward the other answer; the sum of their individual weights is +7.90.
Out of 100 removals of 3 randomly drawn words, 6 move the score back at least as much: p = 0.069.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
