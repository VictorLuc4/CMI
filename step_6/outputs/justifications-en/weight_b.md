# weight_b

Context: "The box weighs 3 kg."
Question: "Does the box weigh more than 10 kg?"

## Answer

The model answers **yes**: P(yes) = 71.8%, score m = z_yes − z_no = +1.56.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 88.8%, score +3.45.
So the model would already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -1.89, masking -1.35, toward no (established).
- Whole question: removal -4.40, masking -2.16, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "Does" (question): removal +3.14, masking +2.58, toward yes (established).
- "box" (context): removal +1.61, masking +0.33, toward yes (established).
- "kg" (context): removal +1.36, masking +2.12, toward yes (established).
- "." (context): removal +1.30, masking +2.52, toward yes (established).
- "than" (question): removal +1.23, masking +0.03, toward yes (established).
- "weigh" (question): removal +1.22, masking +1.84, toward yes (established).
- "?" (question): removal +1.19, masking +1.97, toward yes (established).
- "kg" (question): removal +1.01, masking +1.80, toward yes (established).
- "box" (question): removal +0.43, masking +0.14, toward yes (established).
- "the" (question): removal +0.09, masking +2.02, toward yes (established).

Against the answer yes:
- "more" (question): removal -1.12, masking -2.27, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "3" (context): removal +2.10, masking -0.52, toward yes (uncertain).
- "The" (context): removal -0.95, masking +0.04, toward no (uncertain).
- "10" (question): removal +0.22, masking -0.78, toward yes (uncertain).
- "weighs" (context): removal -0.13, masking +1.43, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "Does" makes the answer become no (score -1.58). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("Does", "box", "kg") moves the score back by +5.16 toward the other answer; the sum of their individual weights is +6.11.
Out of 100 removals of 3 randomly drawn words, 2 move the score back at least as much: p = 0.030.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
