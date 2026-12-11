# baby_b

Context: "The baby is awake."
Question: "Is the baby asleep?"

## Answer

The model answers **no**: P(yes) = 27.3%, score m = z_yes − z_no = -1.64.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 51.4%, score +0.09.
The context therefore flips the answer.

- Whole context: removal -1.73, masking +1.41, toward no (uncertain).
- Whole question: removal -12.12, masking -11.92, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "asleep" (question): removal -10.19, masking -9.27, toward no (established).
- "Is" (question): removal -9.60, masking -3.32, toward no (established).
- "baby" (question): removal -9.42, masking -8.10, toward no (established).
- "?" (question): removal -8.71, masking -1.20, toward no (established).
- "The" (context): removal -5.73, masking -5.48, toward no (established).
- "is" (context): removal -4.85, masking -4.26, toward no (established).
- "." (context): removal -1.63, masking -0.66, toward no (established).
- "baby" (context): removal -0.33, masking -0.76, toward no (established).

Against the answer no:
- "awake" (context): removal +1.03, masking +0.04, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "the" (question): removal -6.95, masking +3.01, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "asleep", the answer becomes yes (score +8.56). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("asleep", "Is", "baby") moves the score back by +10.10 toward the other answer; the sum of their individual weights is +29.21.
Out of 100 removals of 3 randomly drawn words, 9 move the score back at least as much: p = 0.099.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
