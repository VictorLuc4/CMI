# price_a

Context: "The room costs 50 dollars."
Question: "Does the room cost less than 100 dollars?"

## Answer

The model answers **yes**: P(yes) = 60.4%, score m = z_yes − z_no = +0.70.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 93.2%, score +4.36.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -3.66, masking +0.21, toward no (uncertain).
- Whole question: removal -1.57, masking +1.45, toward no (uncertain).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "Does" (question): removal +1.11, masking +1.01, toward yes (established).
- "dollars" (question): removal +0.54, masking +1.23, toward yes (established).
- "than" (question): removal +0.34, masking +0.23, toward yes (established).
- "room" (question): removal +0.24, masking +0.39, toward yes (established).
- "dollars" (context): removal +7.0e-03, masking +0.28, toward yes (established).

Against the answer yes:
- "costs" (context): removal -0.98, masking -0.31, toward no (established).
- "?" (question): removal -0.94, masking -0.64, toward no (established).
- "50" (context): removal -0.75, masking -0.71, toward no (established).
- "The" (context): removal -0.34, masking -0.61, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "less" (question): removal +1.22, masking -0.66, toward yes (uncertain).
- "the" (question): removal -0.80, masking +1.73, toward no (uncertain).
- "cost" (question): removal +0.62, masking -0.72, toward yes (uncertain).
- "room" (context): removal +0.53, masking -0.82, toward yes (uncertain).
- "100" (question): removal +0.45, masking -1.41, toward yes (uncertain).
- "." (context): removal +0.23, masking -0.10, toward yes (uncertain).

## Flip

By removing, from heaviest to lightest, "Does", the answer becomes no (score -0.41). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("Does", "dollars", "than") moves the score back by -0.06 toward the other answer; the sum of their individual weights is +1.99.
Out of 100 removals of 3 randomly drawn words, 69 move the score back at least as much: p = 0.693.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
