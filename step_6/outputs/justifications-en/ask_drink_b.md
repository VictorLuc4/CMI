# ask_drink_b

Context: "Anna ordered tea."
Question: "Did Anna order coffee?"

## Answer

The model answers **no**: P(yes) = 38.5%, score m = z_yes − z_no = -0.78.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 96.0%, score +5.29.
The context therefore flips the answer.

- Whole context: removal -6.07, masking -6.20, toward no (established).
- Whole question: removal -9.09, masking -7.99, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "coffee" (question): removal -7.93, masking -4.76, toward no (established).
- "tea" (context): removal -4.75, masking -4.13, toward no (established).
- "Did" (question): removal -3.01, masking -2.16, toward no (established).
- "?" (question): removal -2.19, masking -2.22, toward no (established).
- "Anna" (context): removal -2.11, masking -1.20, toward no (established).

Against the answer no:
- no word.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Anna" (question): removal -3.14, masking +2.81, toward no (uncertain).
- "." (context): removal -0.64, masking +1.72, toward no (uncertain).
- "order" (question): removal -0.42, masking +1.32, toward no (uncertain).
- "ordered" (context): removal -0.31, masking +0.43, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "coffee", the answer becomes yes (score +7.14). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("coffee", "tea", "Did") moves the score back by +7.70 toward the other answer; the sum of their individual weights is +15.69.
Out of 100 removals of 3 randomly drawn words, 10 move the score back at least as much: p = 0.109.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
