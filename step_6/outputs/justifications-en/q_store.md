# q_store

Context: "The store opens at 9 am. The manager is called Luis."
Question: "Is the store open at 8 am?"

## Answer

The model answers **no**: P(yes) = 47.8%, score m = z_yes − z_no = -0.15.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 96.6%, score +5.55.
So the context flips the answer.

- Whole context: removal -5.70, masking +0.07, toward no (uncertain).
- Whole question: removal -3.18, masking -1.39, toward no (established).
- Sentence "The manager is called Luis.": removal -3.39, masking -2.75, toward no (established).
- Sentence "The store opens at 9 am.": removal +1.45, masking +3.44, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "8" (question): removal -6.15, masking -2.06, toward no (established).
- "Luis" (context): removal -2.82, masking -1.60, toward no (established).
- "9" (context): removal -1.76, masking -7.10, toward no (established).
- "store" (context): removal -1.57, masking -1.48, toward no (established).
- "." (context): removal -1.49, masking -1.48, toward no (established).
- "called" (context): removal -0.63, masking -1.85, toward no (established).
- "the" (question): removal -0.54, masking -1.35, toward no (established).

Against the answer no:
- "open" (question): removal +1.01, masking +1.17, toward yes (established).
- "Is" (question): removal +0.91, masking +0.35, toward yes (established).
- "manager" (context): removal +0.78, masking +0.44, toward yes (established).
- "?" (question): removal +0.74, masking +1.62, toward yes (established).
- "store" (question): removal +0.19, masking +0.06, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "am" (context): removal +4.01, masking -1.36, toward yes (uncertain).
- "is" (context): removal -3.21, masking +0.03, toward no (uncertain).
- "opens" (context): removal +1.41, masking -3.51, toward yes (uncertain).
- "at" (question): removal +0.85, masking -1.26, toward yes (uncertain).
- "The" (context): removal +0.84, masking -3.05, toward yes (uncertain).
- "." (context): removal +0.59, masking -1.08, toward yes (uncertain).
- "at" (context): removal +0.55, masking -0.84, toward yes (uncertain).
- "am" (question): removal -0.43, masking +5.16, toward no (uncertain).
- "The" (context): removal -0.36, masking +0.35, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "8" makes the answer become yes (score +6.00). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("8", "Luis", "9") moves the score back by +7.09 toward the other answer; the sum of their individual weights is +10.73.
Out of 100 removals of 3 randomly drawn words, 4 move the score back at least as much: p = 0.050.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
