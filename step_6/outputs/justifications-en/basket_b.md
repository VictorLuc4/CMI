# basket_b

Context: "There are three apples in the basket."
Question: "Is the basket empty?"

## Answer

The model answers **yes**: P(yes) = 56.2%, score m = z_yes − z_no = +0.42.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 97.2%, score +5.90.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -5.49, masking -2.43, toward no (established).
- Whole question: removal -5.39, masking -4.55, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "apples" (context): removal +0.83, masking +3.72, toward yes (established).
- "basket" (question): removal +0.80, masking +0.93, toward yes (established).
- "in" (context): removal +0.63, masking +0.39, toward yes (established).

Against the answer yes:
- "empty" (question): removal -2.03, masking -1.40, toward no (established).
- "There" (context): removal -0.81, masking -3.38, toward no (established).
- "." (context): removal -0.24, masking -2.85, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "?" (question): removal -1.57, masking +0.84, toward no (uncertain).
- "basket" (context): removal +1.08, masking -0.51, toward yes (uncertain).
- "the" (question): removal -0.78, masking +0.54, toward no (uncertain).
- "Is" (question): removal -0.75, masking +1.07, toward no (uncertain).
- "are" (context): removal +0.57, masking -2.40, toward yes (uncertain).
- "the" (context): removal +0.39, masking -2.12, toward yes (uncertain).
- "three" (context): removal -0.38, masking +1.19, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "apples", the answer becomes no (score -0.41). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("apples", "basket", "in") moves the score back by +1.75 toward the other answer; the sum of their individual weights is +2.25.
Out of 100 removals of 3 randomly drawn words, 19 move the score back at least as much: p = 0.198.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
