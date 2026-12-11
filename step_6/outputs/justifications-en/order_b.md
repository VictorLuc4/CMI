# order_b

Context: "{"order": "A-17", "status": "returned"}"
Question: "Has the order been shipped?"

## Answer

The model answers **no**: P(yes) = 7.0%, score m = z_yes − z_no = -4.30.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 91.1%, score +3.88.
The context therefore flips the answer.

- Whole context: removal -8.18, masking -4.51, toward no (established).
- Whole question: removal -5.15, masking -3.63, toward no (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "returned" (context): removal -5.35, masking -5.98, toward no (established).
- "shipped" (question): removal -0.63, masking -1.32, toward no (established).
- """ (context): removal -7.8e-03, masking -2.20, toward no (established).

Against the answer no:
- "Has" (question): removal +5.34, masking +1.19, toward yes (established).
- ""," (context): removal +4.22, masking +3.48, toward yes (established).
- "{"" (context): removal +4.01, masking +1.86, toward yes (established).
- "order" (context): removal +3.89, masking +2.68, toward yes (established).
- "17" (context): removal +2.63, masking +1.59, toward yes (established).
- "status" (context): removal +2.37, masking +4.07, toward yes (established).
- "":" (context): removal +2.22, masking +0.05, toward yes (established).
- "order" (question): removal +2.02, masking +8.62, toward yes (established).
- "the" (question): removal +1.72, masking +0.68, toward yes (established).
- "-" (context): removal +0.96, masking +1.62, toward yes (established).
- """ (context): removal +0.90, masking +3.34, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "":" (context): removal +6.64, masking -3.38, toward yes (uncertain).
- "?" (question): removal +2.26, masking -0.54, toward yes (uncertain).
- "been" (question): removal +2.02, masking -0.12, toward yes (uncertain).
- """ (context): removal +1.78, masking -3.76, toward yes (uncertain).
- "A" (context): removal +0.73, masking -0.99, toward yes (uncertain).
- """ (context): removal +0.52, masking -3.24, toward yes (uncertain).
- "}" (context): removal +0.14, masking -2.76, toward yes (uncertain).

## Flip

By removing, from heaviest to lightest, "returned", the answer becomes yes (score +1.05). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("returned", "shipped", """) moves the score back by +5.75 toward the other answer; the sum of their individual weights is +5.98.
Out of 100 removals of 3 randomly drawn words, 2 move the score back at least as much: p = 0.030.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
