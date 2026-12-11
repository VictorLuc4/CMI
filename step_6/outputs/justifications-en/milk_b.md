# milk_b

Context: "The milk is sour."
Question: "Is the milk fresh?"

## Answer

The model answers **yes**: P(yes) = 95.9%, score m = z_yes − z_no = +5.24.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 98.2%, score +6.66.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -1.42, masking +0.49, toward no (uncertain).
- Whole question: removal -0.19, masking -0.70, toward no (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "Is" (question): removal +9.49, masking +12.23, toward yes (established).
- "?" (question): removal +7.38, masking +10.75, toward yes (established).
- "sour" (context): removal +2.40, masking +0.43, toward yes (established).
- "The" (context): removal +2.17, masking +4.50, toward yes (established).
- "milk" (question): removal +1.85, masking +2.79, toward yes (established).
- "." (context): removal +1.40, masking +2.53, toward yes (established).
- "milk" (context): removal +0.61, masking +3.00, toward yes (established).
- "the" (question): removal +0.39, masking +8.83, toward yes (established).

Against the answer yes:
- no words.

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "is" (context): removal -1.74, masking +7.28, toward no (uncertain).
- "fresh" (question): removal -0.19, masking +1.67, toward no (uncertain).

## Flip

By removing, from heaviest to lightest, "Is", the answer becomes no (score -4.25). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("Is", "?", "sour") moves the score back by +1.66 toward the other answer; the sum of their individual weights is +19.26.
Out of 100 removals of 3 randomly drawn words, 51 move the score back at least as much: p = 0.515.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
