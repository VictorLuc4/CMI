# q_car_color

Context: "The car is red."
Question: "Is the car blue?"

## Answer

The model answers **yes**: P(yes) = 66.3%, score m = z_yes − z_no = +1.13.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 60.8%, score +0.73.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +0.40, masking +1.24, toward yes (established).
- Whole question: removal -5.79, masking -0.16, toward no (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "car" (context): removal +2.95, masking +0.23, toward yes (established).
- "is" (context): removal +2.52, masking +1.18, toward yes (established).
- "red" (context): removal +1.59, masking +3.53, toward yes (established).
- "?" (question): removal +1.44, masking +1.03, toward yes (established).
- "Is" (question): removal +1.25, masking +4.41, toward yes (established).
- "." (context): removal +0.34, masking +1.26, toward yes (established).

Against the answer yes:
- "The" (context): removal -1.43, masking -3.23, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "blue" (question): removal -4.03, masking +0.33, toward no (uncertain).
- "the" (question): removal -1.62, masking +4.14, toward no (uncertain).
- "car" (question): removal -0.37, masking +2.75, toward no (uncertain).

## Flip

By removing, from heaviest to lightest, "car", the answer becomes no (score -1.83). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("car", "is", "red") moves the score back by +2.13 toward the other answer; the sum of their individual weights is +7.07.
Out of 100 removals of 3 randomly drawn words, 22 move the score back at least as much: p = 0.228.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
