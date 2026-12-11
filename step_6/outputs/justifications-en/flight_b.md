# flight_b

Context: "{"flight": "LH-400", "status": "boarding"}"
Question: "Is the flight delayed?"

## Answer

The model answers **no**: P(yes) = 32.4%, score m = z_yes − z_no = -1.23.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 74.1%, score +1.75.
The context therefore flips the answer.

- Whole context: removal -2.98, masking -0.24, toward no (established).
- Whole question: removal -3.19, masking -1.72, toward no (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "delayed" (question): removal -7.17, masking -1.82, toward no (established).
- "flight" (question): removal -4.12, masking -3.09, toward no (established).
- """ (context): removal -2.35, masking -1.44, toward no (established).
- ""," (context): removal -1.71, masking -1.03, toward no (established).
- "400" (context): removal -1.01, masking -0.50, toward no (established).
- "?" (question): removal -0.79, masking -0.68, toward no (established).
- "{"" (context): removal -0.77, masking -1.42, toward no (established).
- """ (context): removal -0.34, masking -0.15, toward no (established).
- "":" (context): removal -0.17, masking -0.90, toward no (established).
- "}" (context): removal -0.03, masking -0.94, toward no (established).

Against the answer no:
- "Is" (question): removal +2.64, masking +0.97, toward yes (established).
- """ (context): removal +2.13, masking +0.14, toward yes (established).
- "status" (context): removal +2.10, masking +3.09, toward yes (established).
- "boarding" (context): removal +0.74, masking +0.11, toward yes (established).
- "LH" (context): removal +0.39, masking +0.04, toward yes (established).
- "the" (question): removal +0.30, masking +0.74, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- """ (context): removal +0.79, masking -0.17, toward yes (uncertain).
- "-" (context): removal -0.71, masking +0.38, toward no (uncertain).
- "":" (context): removal -0.55, masking +0.48, toward no (uncertain).
- "flight" (context): removal -0.24, masking +0.46, toward no (uncertain).

## Flip

By removing, from heaviest to lightest, "delayed", the answer becomes yes (score +5.95). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("delayed", "flight", """) moves the score back by +5.27 toward the other answer; the sum of their individual weights is +13.64.
Out of 100 removals of 3 randomly drawn words, 3 move the score back at least as much: p = 0.040.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
