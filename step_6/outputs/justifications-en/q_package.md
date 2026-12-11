# q_package

Context: "The package did not arrive on time."
Question: "Did the package arrive on time?"

## Answer

The model answers **no**: P(yes) = 1.3%, score m = z_yes − z_no = -7.24.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 92.4%, score +4.16.
So the context flips the answer.

- Whole context: removal -11.40, masking -5.20, toward no (established).
- Whole question: removal -11.00, masking -6.74, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "not" (context): removal -15.00, masking -6.03, toward no (established).
- "time" (context): removal -5.63, masking -2.52, toward no (established).
- "Did" (question): removal -5.07, masking -0.56, toward no (established).
- "arrive" (question): removal -4.13, masking -1.86, toward no (established).
- "on" (context): removal -2.92, masking -1.41, toward no (established).
- "package" (question): removal -2.19, masking -1.36, toward no (established).
- "package" (context): removal -1.63, masking -0.87, toward no (established).
- "did" (context): removal -1.12, masking -5.41, toward no (established).
- "the" (question): removal -1.08, masking -1.68, toward no (established).
- "arrive" (context): removal -0.62, masking -6.72, toward no (established).

Against the answer no:
- "?" (question): removal +5.06, masking +1.91, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "on" (question): removal +3.93, masking -3.11, toward yes (uncertain).
- "time" (question): removal -3.28, masking +1.12, toward no (uncertain).
- "The" (context): removal -2.21, masking +1.26, toward no (uncertain).
- "." (context): removal +1.21, masking -1.09, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "not" makes the answer become yes (score +7.76). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("not", "time", "Did") moves the score back by +10.41 toward the other answer; the sum of their individual weights is +25.69.
Out of 100 removals of 3 randomly drawn words, 16 move the score back at least as much: p = 0.168.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
