# subscribed_b

Context: "{"user": "u-31", "subscribed": false}"
Question: "Is the user subscribed?"

## Answer

The model answers **no**: P(yes) = 6.4%, score m = z_yes − z_no = -4.48.

## Role of the context

Without context, the model would answer **no**: P(yes) = 25.5%, score -1.79.
So the model would already answer no without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -2.70, masking -3.26, toward no (established).
- Whole question: removal +4.31, masking -3.10, toward yes (uncertain).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- ""," (context): removal -4.10, masking -2.08, toward no (established).
- "31" (context): removal -3.00, masking -3.05, toward no (established).
- "":" (context): removal -2.20, masking -0.87, toward no (established).
- """ (context): removal -1.48, masking -0.84, toward no (established).
- "subscribed" (context): removal -1.44, masking -1.65, toward no (established).
- "-" (context): removal -0.77, masking -2.08, toward no (established).
- """ (context): removal -0.68, masking -0.89, toward no (established).

Against the answer no:
- "subscribed" (question): removal +4.72, masking +5.24, toward yes (established).
- "?" (question): removal +1.77, masking +3.68, toward yes (established).
- "user" (question): removal +1.54, masking +2.26, toward yes (established).
- "Is" (question): removal +1.36, masking +2.72, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "user" (context): removal +2.87, masking -0.08, toward yes (uncertain).
- "false" (context): removal +2.05, masking -6.16, toward yes (uncertain).
- "}" (context): removal +1.74, masking -5.14, toward yes (uncertain).
- "":" (context): removal +1.55, masking -3.57, toward yes (uncertain).
- "{"" (context): removal -1.41, masking +1.36, toward no (uncertain).
- "the" (question): removal -1.18, masking +0.87, toward no (uncertain).
- "u" (context): removal +0.11, masking -1.13, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "",", "31", "":" makes the answer become yes (score +0.06). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("",", "31", "":") moves the score back by +4.54 toward the other answer; the sum of their individual weights is +9.29.
Out of 100 removals of 3 randomly drawn words, 5 move the score back at least as much: p = 0.059.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
