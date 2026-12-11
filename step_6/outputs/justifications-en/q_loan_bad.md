# q_loan_bad

Context: "The applicant missed six payments last year. The applicant owns a red car."
Question: "Should the loan be approved?"

## Answer

The model answers **no**: P(yes) = 1.3%, score m = z_yes − z_no = -7.25.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 64.0%, score +0.96.
So the context flips the answer.

- Whole context: removal -8.20, masking -6.41, toward no (established).
- Whole question: removal -6.52, masking -5.93, toward no (established).
- Sentence "The applicant owns a red car.": removal -10.98, masking -6.34, toward no (established).
- Sentence "The applicant missed six payments last year.": removal -5.00, masking -3.44, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "." (context): removal -3.32, masking -5.13, toward no (established).
- "red" (context): removal -2.95, masking -1.09, toward no (established).
- "Should" (question): removal -1.73, masking -1.76, toward no (established).
- "approved" (question): removal -0.35, masking -0.47, toward no (established).

Against the answer no:
- "?" (question): removal +3.72, masking +0.05, toward yes (established).
- "The" (context): removal +3.42, masking +6.44, toward yes (established).
- "payments" (context): removal +3.41, masking +9.11, toward yes (established).
- "car" (context): removal +2.65, masking +3.56, toward yes (established).
- "be" (question): removal +2.44, masking +0.20, toward yes (established).
- "loan" (question): removal +1.99, masking +0.21, toward yes (established).
- "last" (context): removal +0.44, masking +4.11, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "missed" (context): removal -3.04, masking +0.69, toward no (uncertain).
- "the" (question): removal +2.16, masking -1.82, toward yes (uncertain).
- "six" (context): removal -1.40, masking +0.72, toward no (uncertain).
- "a" (context): removal -0.65, masking +4.55, toward no (uncertain).
- "applicant" (context): removal -0.52, masking +1.26, toward no (uncertain).
- "." (context): removal -0.45, masking +1.65, toward no (uncertain).
- "owns" (context): removal -0.32, masking +2.64, toward no (uncertain).
- "The" (context): removal -0.31, masking +1.43, toward no (uncertain).
- "applicant" (context): removal -0.29, masking +2.44, toward no (uncertain).
- "year" (context): removal -0.12, masking +2.48, toward no (uncertain).

## Flip

Removing the 4 words that support the answer (".", "red", "Should", "approved") does not change it (final score -4.54).

## Ranking check

Removing the 3 heaviest words together (".", "red", "Should") moves the score back by +2.41 toward the other answer; the sum of their individual weights is +8.00.
Out of 100 removals of 3 randomly drawn words, 33 move the score back at least as much: p = 0.337.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
