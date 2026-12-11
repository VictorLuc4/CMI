# door_b

Context: "The door is closed."
Question: "Is the door open?"

## Answer

The model answers **yes**: P(yes) = 92.6%, score m = z_yes − z_no = +4.21.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 97.7%, score +6.22.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -2.02, masking +1.39, toward no (uncertain).
- Whole question: removal -3.67, masking -0.73, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "door" (context): removal +3.90, masking +6.89, toward yes (established).
- "Is" (question): removal +3.56, masking +0.25, toward yes (established).
- "is" (context): removal +2.16, masking +0.04, toward yes (established).
- "." (context): removal +1.84, masking +7.14, toward yes (established).

Against the answer yes:
- "closed" (context): removal -2.41, masking -1.87, toward no (established).
- "open" (question): removal -1.22, masking -0.29, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "door" (question): removal -1.79, masking +2.40, toward no (uncertain).
- "The" (context): removal -1.31, masking +1.23, toward no (uncertain).
- "?" (question): removal -0.08, masking +2.97, toward no (uncertain).
- "the" (question): removal -2.7e-04, masking +7.25, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "door", "Is", the answer becomes no (score -0.55). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("door", "Is", "is") moves the score back by +4.13 toward the other answer; the sum of their individual weights is +9.62.
Out of 100 removals of 3 randomly drawn words, 9 move the score back at least as much: p = 0.099.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
