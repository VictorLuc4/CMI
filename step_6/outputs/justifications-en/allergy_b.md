# allergy_b

Context: "Mia is allergic to milk."
Question: "Is Mia allergic to eggs?"

## Answer

The model answers **no**: P(yes) = 7.5%, score m = z_yes − z_no = -4.19.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 69.5%, score +1.37.
The context therefore flips the answer.

- Whole context: removal -5.56, masking -5.00, toward no (established).
- Whole question: removal -7.99, masking -9.28, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "eggs" (question): removal -9.45, masking -8.34, toward no (established).
- "milk" (context): removal -6.28, masking -9.53, toward no (established).
- "to" (context): removal -3.64, masking -3.73, toward no (established).
- "allergic" (context): removal -3.48, masking -3.12, toward no (established).
- "allergic" (question): removal -2.85, masking -2.79, toward no (established).
- "is" (context): removal -1.44, masking -2.29, toward no (established).
- "to" (question): removal -0.68, masking -1.69, toward no (established).
- "?" (question): removal -0.19, masking -0.87, toward no (established).

Against the answer no:
- "Is" (question): removal +1.88, masking +0.84, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Mia" (question): removal -1.96, masking +0.45, toward no (uncertain).
- "Mia" (context): removal +1.77, masking -1.85, toward yes (uncertain).
- "." (context): removal +0.37, masking -1.77, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "eggs", the answer becomes yes (score +5.26). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("eggs", "milk", "to") moves the score back by +5.30 toward the other answer; the sum of their individual weights is +19.37.
Out of 100 removals of 3 randomly drawn words, 25 move the score back at least as much: p = 0.257.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
