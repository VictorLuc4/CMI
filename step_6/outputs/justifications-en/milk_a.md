# milk_a

Context: "The milk is fresh."
Question: "Is the milk fresh?"

## Answer

The model answers **yes**: P(yes) = 99.5%, score m = z_yes − z_no = +8.97.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 98.2%, score +6.66.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +2.31, masking +4.21, toward yes (established).
- Whole question: removal +0.51, masking +2.64, toward yes (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "fresh" (context): removal +6.13, masking +4.15, toward yes (established).
- "fresh" (question): removal +2.63, masking +4.87, toward yes (established).
- "Is" (question): removal +1.71, masking +0.98, toward yes (established).
- "milk" (context): removal +1.55, masking +1.01, toward yes (established).
- "is" (context): removal +1.39, masking +2.81, toward yes (established).
- "milk" (question): removal +1.34, masking +2.21, toward yes (established).
- "the" (question): removal +0.16, masking +1.41, toward yes (established).

Against the answer yes:
- "The" (context): removal -0.53, masking -0.02, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "?" (question): removal -0.49, masking +1.27, toward no (uncertain).
- "." (context): removal +0.36, masking -0.55, toward yes (uncertain).

## Flip

By removing, from heaviest to lightest, "fresh", "fresh", "Is", "milk", the answer becomes no (score -1.62). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("fresh", "fresh", "Is") moves the score back by +5.10 toward the other answer; the sum of their individual weights is +10.46.
Out of 100 removals of 3 randomly drawn words, 27 move the score back at least as much: p = 0.277.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
