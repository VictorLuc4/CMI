# ask_office_a

Context: "{"employee": "E-55", "office": "Berlin"}"
Question: "Is the office in Berlin?"

## Answer

The model answers **yes**: P(yes) = 89.9%, score m = z_yes − z_no = +3.63.

## Role of the context

Without context, the model would answer **no**: P(yes) = 49.0%, score -0.06.
The context therefore flips the answer.

- Whole context: removal +3.70, masking +4.14, toward yes (established).
- Whole question: removal +8.01, masking +5.70, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "Berlin" (context): removal +7.71, masking +5.77, toward yes (established).
- "Is" (question): removal +4.06, masking +2.30, toward yes (established).
- "employee" (context): removal +2.34, masking +0.89, toward yes (established).
- "Berlin" (question): removal +2.31, masking +2.94, toward yes (established).
- "office" (context): removal +2.01, masking +1.46, toward yes (established).
- "office" (question): removal +1.90, masking +0.64, toward yes (established).
- "":" (context): removal +1.87, masking +0.99, toward yes (established).
- "?" (question): removal +1.55, masking +6.92, toward yes (established).
- "E" (context): removal +1.44, masking +0.23, toward yes (established).
- "}" (context): removal +1.14, masking +2.20, toward yes (established).
- "the" (question): removal +0.38, masking +0.07, toward yes (established).
- "55" (context): removal +0.22, masking +0.55, toward yes (established).

Against the answer yes:
- "{"" (context): removal -1.21, masking -0.24, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- """ (context): removal -1.44, masking +5.40, toward no (uncertain).
- "-" (context): removal -0.83, masking +0.93, toward no (uncertain).
- ""," (context): removal -0.82, masking +1.21, toward no (uncertain).
- "":" (context): removal +0.68, masking -0.98, toward yes (uncertain).
- """ (context): removal -0.25, masking +0.21, toward no (uncertain).
- """ (context): removal -0.20, masking +7.50, toward no (uncertain).
- """ (context): removal +0.07, masking -0.20, toward yes (uncertain).
- "in" (question): removal -0.06, masking +3.74, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "Berlin", the answer becomes no (score -4.08). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("Berlin", "Is", "employee") moves the score back by +8.94 toward the other answer; the sum of their individual weights is +14.11.
Out of 100 removals of 3 randomly drawn words, 2 move the score back at least as much: p = 0.030.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
