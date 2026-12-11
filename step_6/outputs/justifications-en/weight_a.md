# weight_a

Context: "The box weighs 30 kg."
Question: "Does the box weigh more than 10 kg?"

## Answer

The model answers **no**: P(yes) = 47.7%, score m = z_yes − z_no = -0.15.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 88.8%, score +3.45.
So the context flips the answer.

- Whole context: removal -3.60, masking -3.06, toward no (established).
- Whole question: removal -5.73, masking -0.93, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "10" (question): removal -0.97, masking -2.58, toward no (established).
- "than" (question): removal -0.80, masking -1.18, toward no (established).
- "." (context): removal -0.75, masking -1.68, toward no (established).
- "Does" (question): removal -0.46, masking -0.55, toward no (established).
- "kg" (question): removal -0.42, masking -0.73, toward no (established).
- "the" (question): removal -0.41, masking -1.29, toward no (established).
- "weighs" (context): removal -0.35, masking -0.94, toward no (established).
- "weigh" (question): removal -0.33, masking -0.65, toward no (established).
- "kg" (context): removal -0.27, masking -0.62, toward no (established).
- "?" (question): removal -0.10, masking -0.64, toward no (established).
- "box" (context): removal -0.10, masking -0.91, toward no (established).
- "The" (context): removal -0.03, masking -0.02, toward no (established).

Against the answer no:
- no words.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "30" (context): removal +0.38, masking -2.23, toward yes (uncertain).
- "box" (question): removal +0.17, masking -1.21, toward yes (uncertain).
- "more" (question): removal +0.04, masking -1.49, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "10" makes the answer become yes (score +0.82). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("10", "than", ".") moves the score back by +1.40 toward the other answer; the sum of their individual weights is +2.53.
Out of 100 removals of 3 randomly drawn words, 20 move the score back at least as much: p = 0.208.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
