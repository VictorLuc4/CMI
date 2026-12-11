# pet_b

Context: "Tom has a cat."
Question: "Does Tom have a dog?"

## Answer

The model answers **yes**: P(yes) = 67.6%, score m = z_yes − z_no = +1.22.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 95.0%, score +4.92.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -3.70, masking -3.59, toward no (established).
- Whole question: removal -4.50, masking +0.44, toward no (uncertain).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "a" (question): removal +3.48, masking +4.00, toward yes (established).
- "has" (context): removal +1.94, masking +1.84, toward yes (established).
- "have" (question): removal +0.74, masking +3.52, toward yes (established).
- "Tom" (context): removal +0.60, masking +1.55, toward yes (established).

Against the answer yes:
- "dog" (question): removal -4.73, masking -3.47, toward no (established).
- "cat" (context): removal -3.27, masking -2.21, toward no (established).
- "?" (question): removal -0.34, masking -0.47, toward no (established).
- "." (context): removal -0.08, masking -1.64, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "a" (context): removal +0.62, masking -1.93, toward yes (uncertain).
- "Tom" (question): removal -0.23, masking +4.42, toward no (uncertain).
- "Does" (question): removal -0.21, masking +4.13, toward no (uncertain).

## Flip

By removing, from heaviest to lightest, "a", the answer becomes no (score -2.26). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("a", "has", "have") moves the score back by +7.37 toward the other answer; the sum of their individual weights is +6.17.
Out of 100 removals of 3 randomly drawn words, 1 moves the score back at least as much: p = 0.020.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
