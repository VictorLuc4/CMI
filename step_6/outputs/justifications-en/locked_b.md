# locked_b

Context: "{"account": "u-9", "locked": false}"
Question: "Is the account locked?"

## Answer

The model answers **no**: P(yes) = 34.0%, score m = z_yes − z_no = -1.10.

## Role of the context

Without context, the model would answer **no**: P(yes) = 12.1%, score -3.30.
The model would therefore already answer no without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +2.20, masking +4.29, toward yes (established).
- Whole question: removal +1.77, masking +0.47, toward yes (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "false" (context): removal -3.23, masking -1.90, toward no (established).
- "Is" (question): removal -2.25, masking -1.54, toward no (established).
- "account" (question): removal -1.78, masking -2.65, toward no (established).
- "?" (question): removal -1.22, masking -2.05, toward no (established).
- "":" (context): removal -1.10, masking -3.93, toward no (established).
- "9" (context): removal -0.71, masking -0.53, toward no (established).

Against the answer no:
- "account" (context): removal +7.37, masking +8.75, toward yes (established).
- "locked" (context): removal +6.28, masking +2.58, toward yes (established).
- "locked" (question): removal +3.54, masking +0.40, toward yes (established).
- "the" (question): removal +1.83, masking +1.37, toward yes (established).
- "u" (context): removal +1.31, masking +0.12, toward yes (established).
- """ (context): removal +0.59, masking +0.57, toward yes (established).
- "{"" (context): removal +0.31, masking +3.01, toward yes (established).
- ""," (context): removal +0.30, masking +0.17, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "}" (context): removal +1.05, masking -1.43, toward yes (uncertain).
- "-" (context): removal -0.56, masking +1.05, toward no (uncertain).
- "":" (context): removal -0.48, masking +1.55, toward no (uncertain).
- """ (context): removal -0.13, masking +0.73, toward no (uncertain).

## Flip

By removing, from heaviest to lightest, "false", the answer becomes yes (score +2.13). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("false", "Is", "account") moves the score back by +1.47 toward the other answer; the sum of their individual weights is +7.26.
Out of 100 removals of 3 randomly drawn words, 22 move the score back at least as much: p = 0.228.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
