# drink_b

Context: "Anna ordered tea, not coffee."
Question: "Did Anna order coffee?"

## Answer

The model answers **no**: P(yes) = 42.3%, score m = z_yes − z_no = -0.51.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 96.0%, score +5.29.
The context therefore flips the answer.

- Whole context: removal -5.80, masking -6.01, toward no (established).
- Whole question: removal -6.51, masking -6.05, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "coffee" (question): removal -3.32, masking -2.46, toward no (established).
- "," (context): removal -0.84, masking -0.79, toward no (established).

Against the answer no:
- "coffee" (context): removal +2.98, masking +3.03, toward yes (established).
- "Did" (question): removal +1.98, masking +0.06, toward yes (established).
- "tea" (context): removal +0.99, masking +0.68, toward yes (established).
- "ordered" (context): removal +0.50, masking +0.08, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "not" (context): removal -3.19, masking +0.58, toward no (uncertain).
- "." (context): removal +0.60, masking -1.16, toward yes (uncertain).
- "order" (question): removal +0.27, masking -0.73, toward yes (uncertain).
- "Anna" (context): removal +0.23, masking -3.79, toward yes (uncertain).
- "Anna" (question): removal -0.19, masking +3.68, toward no (uncertain).
- "?" (question): removal +0.06, masking -0.74, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "coffee", the answer becomes yes (score +2.81). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 2 heaviest words together ("coffee", ",") moves the score back by +3.29 toward the other answer; the sum of their individual weights is +4.16.
Out of 100 removals of 2 randomly drawn words, 16 move the score back at least as much: p = 0.168.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
