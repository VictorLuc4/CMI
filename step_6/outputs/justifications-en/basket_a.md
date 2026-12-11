# basket_a

Context: "There are no apples in the basket."
Question: "Is the basket empty?"

## Answer

The model answers **no**: P(yes) = 49.5%, score m = z_yes − z_no = -0.03.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 97.2%, score +5.90.
The context therefore flips the answer.

- Whole context: removal -5.94, masking -2.88, toward no (established).
- Whole question: removal -1.43, masking +1.75, toward no (uncertain).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "apples" (context): removal -1.76, masking -2.43, toward no (established).
- "basket" (question): removal -1.31, masking -1.65, toward no (established).
- "are" (context): removal -1.25, masking -0.37, toward no (established).
- "in" (context): removal -0.92, masking -3.63, toward no (established).
- "?" (question): removal -0.65, masking -1.18, toward no (established).
- "Is" (question): removal -0.51, masking -1.09, toward no (established).
- "the" (question): removal -0.34, masking -1.46, toward no (established).

Against the answer no:
- "basket" (context): removal +0.76, masking +0.84, toward yes (established).
- "There" (context): removal +0.30, masking +0.96, toward yes (established).
- "empty" (question): removal +0.27, masking +1.89, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "no" (context): removal -0.83, masking +0.74, toward no (uncertain).
- "." (context): removal +0.39, masking -1.48, toward yes (uncertain).
- "the" (context): removal +0.18, masking -0.60, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "apples", the answer becomes yes (score +1.72). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("apples", "basket", "are") moves the score back by -2.20 toward the other answer; the sum of their individual weights is +4.32.
Out of 100 removals of 3 randomly drawn words, 88 move the score back at least as much: p = 0.881.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
