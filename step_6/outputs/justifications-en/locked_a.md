# locked_a

Context: "{"account": "u-9", "locked": true}"
Question: "Is the account locked?"

## Answer

The model answers **yes**: P(yes) = 79.6%, score m = z_yes − z_no = +2.26.

## Role of the context

Without context, the model would answer **no**: P(yes) = 12.1%, score -3.30.
The context therefore flips the answer.

- Whole context: removal +5.57, masking +7.65, toward yes (established).
- Whole question: removal +0.30, masking +3.26, toward yes (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "locked" (context): removal +9.04, masking +6.48, toward yes (established).
- "account" (context): removal +8.12, masking +7.68, toward yes (established).
- "Is" (question): removal +2.98, masking +0.55, toward yes (established).
- "locked" (question): removal +2.64, masking +1.28, toward yes (established).
- ""," (context): removal +2.45, masking +1.95, toward yes (established).
- "u" (context): removal +1.85, masking +1.19, toward yes (established).
- "{"" (context): removal +1.03, masking +3.48, toward yes (established).
- "":" (context): removal +0.60, masking +2.76, toward yes (established).
- "}" (context): removal +0.24, masking +1.18, toward yes (established).
- "true" (context): removal +0.13, masking +1.47, toward yes (established).
- """ (context): removal +0.08, masking +1.72, toward yes (established).

Against the answer yes:
- "account" (question): removal -1.34, masking -1.75, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "the" (question): removal +1.65, masking -1.08, toward yes (uncertain).
- "?" (question): removal +1.19, masking -0.70, toward yes (uncertain).
- "-" (context): removal -0.55, masking +0.68, toward no (uncertain).
- """ (context): removal -0.51, masking +1.03, toward no (uncertain).
- "":" (context): removal -0.47, masking +0.57, toward no (uncertain).
- "9" (context): removal -0.42, masking +0.70, toward no (uncertain).

## Flip

By removing, from heaviest to lightest, "locked", the answer becomes no (score -6.77). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("locked", "account", "Is") moves the score back by +4.17 toward the other answer; the sum of their individual weights is +20.13.
Out of 100 removals of 3 randomly drawn words, 36 move the score back at least as much: p = 0.366.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
