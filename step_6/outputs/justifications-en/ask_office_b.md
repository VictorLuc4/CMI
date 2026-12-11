# ask_office_b

Context: "{"employee": "E-55", "office": "Berlin"}"
Question: "Is the office in Madrid?"

## Answer

The model answers **no**: P(yes) = 33.2%, score m = z_yes − z_no = -1.17.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 59.9%, score +0.67.
The context therefore flips the answer.

- Whole context: removal -1.83, masking +0.05, toward no (uncertain).
- Whole question: removal +3.21, masking +0.90, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "Madrid" (question): removal -2.49, masking -1.86, toward no (established).
- "office" (context): removal -1.05, masking -0.74, toward no (established).
- "":" (context): removal -0.94, masking -1.58, toward no (established).
- ""," (context): removal -0.57, masking -0.78, toward no (established).

Against the answer no:
- "Berlin" (context): removal +2.83, masking +1.66, toward yes (established).
- """ (context): removal +2.11, masking +6.00, toward yes (established).
- "55" (context): removal +0.61, masking +0.10, toward yes (established).
- "Is" (question): removal +0.61, masking +3.20, toward yes (established).
- "E" (context): removal +0.54, masking +1.28, toward yes (established).
- "office" (question): removal +0.39, masking +2.03, toward yes (established).
- "{"" (context): removal +0.15, masking +3.20, toward yes (established).
- "":" (context): removal +0.08, masking +0.63, toward yes (established).
- """ (context): removal +0.04, masking +6.24, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "in" (question): removal +9.23, masking -0.12, toward yes (uncertain).
- "-" (context): removal -1.58, masking +1.66, toward no (uncertain).
- "?" (question): removal -1.45, masking +3.13, toward no (uncertain).
- "the" (question): removal -1.18, masking +2.83, toward no (uncertain).
- "}" (context): removal -1.01, masking +0.80, toward no (uncertain).
- """ (context): removal +0.71, masking -1.3e-03, toward yes (uncertain).
- """ (context): removal +0.38, masking -0.97, toward yes (uncertain).
- "employee" (context): removal +0.06, masking -0.67, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "Madrid", the answer becomes yes (score +1.32). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("Madrid", "office", "":") moves the score back by +1.04 toward the other answer; the sum of their individual weights is +4.48.
Out of 100 removals of 3 randomly drawn words, 30 move the score back at least as much: p = 0.307.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
