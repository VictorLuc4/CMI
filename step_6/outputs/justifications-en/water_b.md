# water_b

Context: "The water is frozen."
Question: "Is the water boiling?"

## Answer

The model answers **no**: P(yes) = 6.4%, score m = z_yes − z_no = -4.48.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 98.1%, score +6.59.
So the context flips the answer.

- Whole context: removal -11.07, masking -5.37, toward no (established).
- Whole question: removal -12.86, masking -7.81, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "boiling" (question): removal -9.38, masking -8.04, toward no (established).
- "frozen" (context): removal -4.92, masking -6.02, toward no (established).
- "The" (context): removal -2.63, masking -0.24, toward no (established).
- "water" (question): removal -1.32, masking -2.32, toward no (established).
- "water" (context): removal -0.92, masking -0.23, toward no (established).

Against the answer no:
- no words.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "the" (question): removal -1.43, masking +1.39, toward no (uncertain).
- "is" (context): removal +1.26, masking -0.18, toward yes (uncertain).
- "." (context): removal -0.44, masking +1.68, toward no (uncertain).
- "?" (question): removal -0.18, masking +3.40, toward no (uncertain).
- "Is" (question): removal -0.16, masking +2.60, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "boiling" makes the answer become yes (score +4.91). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("boiling", "frozen", "The") moves the score back by +9.73 toward the other answer; the sum of their individual weights is +16.93.
Out of 100 removals of 3 randomly drawn words, 22 move the score back at least as much: p = 0.228.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
