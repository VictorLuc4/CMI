# train_b

Context: "The train is early."
Question: "Is the train late?"

## Answer

The model answers **yes**: P(yes) = 67.5%, score m = z_yes − z_no = +1.22.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 50.7%, score +0.05.
So the model would already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +1.17, masking +6.70, toward yes (established).
- Whole question: removal -5.48, masking +2.17, toward no (uncertain).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "the" (question): removal +0.99, masking +4.16, toward yes (established).

Against the answer yes:
- "train" (context): removal -1.48, masking -1.63, toward no (established).
- "is" (context): removal -0.92, masking -1.33, toward no (established).
- "train" (question): removal -0.64, masking -2.31, toward no (established).
- "?" (question): removal -0.54, masking -1.69, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "early" (context): removal +5.00, masking -0.45, toward yes (uncertain).
- "late" (question): removal -1.06, masking +3.27, toward no (uncertain).
- "." (context): removal -0.61, masking +1.07, toward no (uncertain).
- "The" (context): removal -0.39, masking +2.31, toward no (uncertain).
- "Is" (question): removal -0.10, masking +4.29, toward no (uncertain).

## Flip

Removing the 1 words that support the answer ("the") does not change it (final score +0.22).

## Ranking check

Removing the 1 heaviest words together ("the") moves the score back by +0.99 toward the other answer; the sum of their individual weights is +0.99.
Out of 100 removals of 1 randomly drawn words, 16 move the score back at least as much: p = 0.168.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
