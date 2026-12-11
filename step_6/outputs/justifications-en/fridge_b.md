# fridge_b

Context: "The fridge is empty."
Question: "Is there food in the fridge?"

## Answer

The model answers **yes**: P(yes) = 98.0%, score m = z_yes − z_no = +6.45.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 99.3%, score +8.15.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -1.70, masking -0.47, toward no (established).
- Whole question: removal -1.15, masking +0.11, toward no (uncertain).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "in" (question): removal +5.37, masking +5.04, toward yes (established).
- "fridge" (context): removal +2.66, masking +4.73, toward yes (established).
- "fridge" (question): removal +2.59, masking +3.16, toward yes (established).
- "Is" (question): removal +2.45, masking +1.82, toward yes (established).
- "food" (question): removal +2.40, masking +2.49, toward yes (established).
- "there" (question): removal +1.50, masking +3.16, toward yes (established).
- "." (context): removal +0.80, masking +1.33, toward yes (established).
- "is" (context): removal +0.76, masking +0.81, toward yes (established).
- "?" (question): removal +0.63, masking +1.34, toward yes (established).
- "the" (question): removal +0.09, masking +4.28, toward yes (established).

Against the answer yes:
- "The" (context): removal -0.97, masking -0.67, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "empty" (context): removal -0.27, masking +0.32, toward no (uncertain).

## Flip

By removing, from heaviest to lightest, "in", "fridge", "fridge", "Is", the answer becomes no (score -1.23). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("in", "fridge", "fridge") moves the score back by +4.49 toward the other answer; the sum of their individual weights is +10.61.
Out of 100 removals of 3 randomly drawn words, 14 move the score back at least as much: p = 0.149.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
