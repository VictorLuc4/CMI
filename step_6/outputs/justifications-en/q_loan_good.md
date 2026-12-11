# q_loan_good

Context: "The applicant has a stable job and no debt. The applicant is 34 years old."
Question: "Should the loan be approved?"

## Answer

The model answers **yes**: P(yes) = 74.0%, score m = z_yes − z_no = +1.74.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 64.0%, score +0.96.
So the model would already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +0.78, masking +2.30, toward yes (established).
- Whole question: removal +0.62, masking +2.14, toward yes (established).
- Sentence "The applicant is 34 years old.": removal -1.38, masking +2.68, toward no (uncertain).
- Sentence "The applicant has a stable job and no debt.": removal +0.32, masking +2.12, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "approved" (question): removal +3.18, masking +5.31, toward yes (established).
- "job" (context): removal +2.02, masking +1.03, toward yes (established).
- "years" (context): removal +1.70, masking +1.86, toward yes (established).
- "." (context): removal +1.50, masking +3.42, toward yes (established).
- "?" (question): removal +1.20, masking +0.85, toward yes (established).
- "stable" (context): removal +1.19, masking +1.86, toward yes (established).
- "old" (context): removal +0.94, masking +1.75, toward yes (established).
- "applicant" (context): removal +0.90, masking +1.81, toward yes (established).
- "is" (context): removal +0.90, masking +0.44, toward yes (established).
- "has" (context): removal +0.67, masking +0.99, toward yes (established).
- "The" (context): removal +0.61, masking +0.87, toward yes (established).
- "34" (context): removal +0.35, masking +4.22, toward yes (established).
- "the" (question): removal +0.22, masking +0.10, toward yes (established).
- "applicant" (context): removal +0.13, masking +0.44, toward yes (established).

Against the answer yes:
- "The" (context): removal -1.44, masking -0.06, toward no (established).
- "." (context): removal -0.77, masking -0.74, toward no (established).
- "loan" (question): removal -0.74, masking -0.63, toward no (established).
- "debt" (context): removal -0.03, masking -0.61, toward no (established).
- "no" (context): removal -0.02, masking -0.50, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Should" (question): removal -0.75, masking +1.77, toward no (uncertain).
- "a" (context): removal -0.51, masking +0.43, toward no (uncertain).
- "and" (context): removal -0.42, masking +0.74, toward no (uncertain).
- "be" (question): removal +0.37, masking -0.75, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "approved" makes the answer become no (score -1.44). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("approved", "job", "years") moves the score back by +3.87 toward the other answer; the sum of their individual weights is +6.90.
Out of 100 removals of 3 randomly drawn words, 7 move the score back at least as much: p = 0.079.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
