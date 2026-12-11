# q_invest_bad

Context: "Company Y has lost money for five years. Its CEO resigned last week."
Question: "Should we invest in company Y?"

## Answer

The model answers **no**: P(yes) = 39.5%, score m = z_yes − z_no = -0.71.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 67.1%, score +1.19.
The context therefore flips the answer.

- Whole context: removal -1.90, masking -0.63, toward no (established).
- Whole question: removal +1.65, masking +2.40, toward yes (established).
- Sentence "Its CEO resigned last week.": removal -5.46, masking -1.46, toward no (established).
- Sentence "Company Y has lost money for five years.": removal -5.21, masking -4.26, toward no (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "we" (question): removal -0.94, masking -1.42, toward no (established).
- "?" (question): removal -0.93, masking -1.37, toward no (established).
- "Company" (context): removal -0.85, masking -3.89, toward no (established).
- "CEO" (context): removal -0.73, masking -1.10, toward no (established).
- "." (context): removal -0.55, masking -0.04, toward no (established).
- "resigned" (context): removal -0.54, masking -0.86, toward no (established).
- "week" (context): removal -0.46, masking -1.23, toward no (established).
- "last" (context): removal -0.13, masking -0.03, toward no (established).

Against the answer no:
- "invest" (question): removal +3.35, masking +0.64, toward yes (established).
- "Y" (question): removal +1.17, masking +2.37, toward yes (established).
- "in" (question): removal +1.06, masking +1.74, toward yes (established).
- "company" (question): removal +0.75, masking +2.13, toward yes (established).
- "for" (context): removal +0.44, masking +1.18, toward yes (established).
- "Its" (context): removal +0.30, masking +0.64, toward yes (established).
- "has" (context): removal +0.30, masking +0.06, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "Should" (question): removal -1.01, masking +0.05, toward no (uncertain).
- "money" (context): removal +0.92, masking -0.64, toward yes (uncertain).
- "years" (context): removal +0.40, masking -1.39, toward yes (uncertain).
- "five" (context): removal -0.31, masking +0.12, toward no (uncertain).
- "Y" (context): removal +0.29, masking -3.36, toward yes (uncertain).
- "lost" (context): removal +0.21, masking -0.45, toward yes (uncertain).
- "." (context): removal +0.09, masking -0.93, toward yes (uncertain).

## Flip

By removing, from heaviest to lightest, "we", the answer becomes yes (score +0.23). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("we", "?", "Company") moves the score back by +2.59 toward the other answer; the sum of their individual weights is +2.72.
Out of 100 removals of 3 randomly drawn words, 4 move the score back at least as much: p = 0.050.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
