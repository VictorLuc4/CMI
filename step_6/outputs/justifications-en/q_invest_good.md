# q_invest_good

Context: "Company X doubled its revenue this year. Its main competitor went bankrupt."
Question: "Should we invest in company X?"

## Answer

The model answers **no**: P(yes) = 10.4%, score m = z_yes − z_no = -3.58.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 80.2%, score +2.33.
The context therefore flips the answer.

- Whole context: removal -5.92, masking -3.95, toward no (established).
- Whole question: removal +4.11, masking +1.66, toward yes (established).
- Sentence "Its main competitor went bankrupt.": removal -7.38, masking -8.00, toward no (established).
- Sentence "Company X doubled its revenue this year.": removal -3.83, masking -3.64, toward no (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "its" (context): removal -2.92, masking -3.50, toward no (established).
- "doubled" (context): removal -2.88, masking -3.51, toward no (established).
- "competitor" (context): removal -2.58, masking -4.77, toward no (established).
- "Should" (question): removal -2.52, masking -1.02, toward no (established).
- "bankrupt" (context): removal -2.49, masking -3.06, toward no (established).
- "main" (context): removal -2.21, masking -3.36, toward no (established).
- "revenue" (context): removal -2.01, masking -1.07, toward no (established).
- "this" (context): removal -1.48, masking -2.69, toward no (established).
- "." (context): removal -0.98, masking -4.41, toward no (established).
- "year" (context): removal -0.91, masking -1.42, toward no (established).
- "went" (context): removal -0.52, masking -2.57, toward no (established).

Against the answer no:
- "invest" (question): removal +3.64, masking +3.97, toward yes (established).
- "we" (question): removal +1.97, masking +2.62, toward yes (established).
- "X" (question): removal +0.43, masking +1.33, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "?" (question): removal -2.53, masking +0.99, toward no (uncertain).
- "X" (context): removal +2.14, masking -0.98, toward yes (uncertain).
- "Company" (context): removal -0.70, masking +3.34, toward no (uncertain).
- "company" (question): removal -0.59, masking +4.31, toward no (uncertain).
- "in" (question): removal -0.44, masking +2.19, toward no (uncertain).
- "Its" (context): removal -0.34, masking +0.19, toward no (uncertain).
- "." (context): removal -0.21, masking +0.65, toward no (uncertain).

## Flip

By removing, from heaviest to lightest, "its", "doubled", the answer becomes yes (score +0.60). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("its", "doubled", "competitor") moves the score back by +5.15 toward the other answer; the sum of their individual weights is +8.38.
Out of 100 removals of 3 randomly drawn words, 9 move the score back at least as much: p = 0.099.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
