# exam_b

Context: "The student failed the exam."
Question: "Did the student pass the exam?"

## Answer

The model answers **no**: P(yes) = 2.4%, score m = z_yes − z_no = -6.17.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 91.8%, score +4.03.
The context therefore flips the answer.

- Whole context: removal -10.20, masking -7.21, toward no (established).
- Whole question: removal -14.56, masking -11.17, toward no (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "pass" (question): removal -10.88, masking -7.61, toward no (established).
- "Did" (question): removal -8.02, masking -6.02, toward no (established).
- "failed" (context): removal -6.81, masking -7.44, toward no (established).
- "exam" (context): removal -3.75, masking -2.27, toward no (established).
- "exam" (question): removal -3.38, masking -2.03, toward no (established).
- "The" (context): removal -2.27, masking -4.31, toward no (established).
- "student" (context): removal -2.18, masking -2.62, toward no (established).
- "student" (question): removal -1.08, masking -1.80, toward no (established).
- "?" (question): removal -1.01, masking -0.16, toward no (established).
- "." (context): removal -0.71, masking -1.57, toward no (established).

Against the answer no:
- no words.

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "the" (context): removal -4.34, masking +2.12, toward no (uncertain).
- "the" (question): removal -1.09, masking +2.31, toward no (uncertain).
- "the" (question): removal -0.13, masking +0.66, toward no (uncertain).

## Flip

By removing, from heaviest to lightest, "pass", the answer becomes yes (score +4.71). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("pass", "Did", "failed") moves the score back by +9.50 toward the other answer; the sum of their individual weights is +25.70.
Out of 100 removals of 3 randomly drawn words, 23 move the score back at least as much: p = 0.238.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
