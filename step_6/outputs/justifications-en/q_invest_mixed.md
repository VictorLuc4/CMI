# q_invest_mixed

Context: "Company Z has strong sales. Company Z is under investigation for fraud."
Question: "Should we invest in company Z?"

## Answer

The model answers **no**: P(yes) = 37.8%, score m = z_yes − z_no = -0.83.

## Role of the context

Without context, the model would answer **no**: P(yes) = 12.5%, score -3.25.
So the model would already answer no without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +2.41, masking +0.36, toward yes (established).
- Whole question: removal +2.83, masking +3.32, toward yes (established).
- Sentence "Company Z is under investigation for fraud.": removal -2.90, masking -4.94, toward no (established).
- Sentence "Company Z has strong sales.": removal +2.66, masking +4.31, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "Z" (context): removal -0.98, masking -2.96, toward no (established).
- "." (context): removal -0.81, masking -0.68, toward no (established).

Against the answer no:
- "fraud" (context): removal +6.67, masking +1.68, toward yes (established).
- "invest" (question): removal +6.32, masking +3.79, toward yes (established).
- "Z" (context): removal +4.62, masking +4.02, toward yes (established).
- "Company" (context): removal +2.75, masking +4.75, toward yes (established).
- "for" (context): removal +2.55, masking +1.34, toward yes (established).
- "we" (question): removal +2.39, masking +8.6e-03, toward yes (established).
- "strong" (context): removal +1.60, masking +1.79, toward yes (established).
- "company" (question): removal +1.59, masking +1.05, toward yes (established).
- "Z" (question): removal +1.24, masking +0.71, toward yes (established).
- "under" (context): removal +1.22, masking +0.11, toward yes (established).
- "investigation" (context): removal +1.13, masking +1.44, toward yes (established).
- "is" (context): removal +0.45, masking +1.58, toward yes (established).
- "sales" (context): removal +0.36, masking +2.07, toward yes (established).
- "in" (question): removal +0.26, masking +1.05, toward yes (established).
- "." (context): removal +0.02, masking +2.66, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Company" (context): removal -0.64, masking +1.05, toward no (uncertain).
- "Should" (question): removal -0.56, masking +1.20, toward no (uncertain).
- "has" (context): removal -0.49, masking +2.46, toward no (uncertain).
- "?" (question): removal -0.09, masking +2.00, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "Z" makes the answer become yes (score +0.15). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 2 heaviest words together ("Z", ".") moves the score back by +1.40 toward the other answer; the sum of their individual weights is +1.79.
Out of 100 removals of 2 randomly drawn words, 2 move the score back at least as much: p = 0.030.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
