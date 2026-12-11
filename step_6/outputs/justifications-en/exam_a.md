# exam_a

Context: "The student passed the exam."
Question: "Did the student pass the exam?"

## Answer

The model answers **yes**: P(yes) = 99.7%, score m = z_yes − z_no = +9.51.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 91.8%, score +4.03.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +5.48, masking +8.46, toward yes (established).
- Whole question: removal +1.37, masking +3.51, toward yes (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "passed" (context): removal +8.87, masking +8.24, toward yes (established).
- "pass" (question): removal +4.16, masking +6.48, toward yes (established).
- "exam" (context): removal +4.00, masking +1.99, toward yes (established).
- "exam" (question): removal +2.81, masking +4.51, toward yes (established).
- "student" (context): removal +2.76, masking +2.62, toward yes (established).
- "student" (question): removal +1.66, masking +2.58, toward yes (established).
- "the" (context): removal +1.31, masking +4.09, toward yes (established).
- "Did" (question): removal +1.19, masking +1.38, toward yes (established).
- "the" (question): removal +0.34, masking +2.68, toward yes (established).
- "The" (context): removal +0.07, masking +1.90, toward yes (established).

Against the answer yes:
- no words.

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "." (context): removal -2.98, masking +0.08, toward no (uncertain).
- "the" (question): removal -0.89, masking +0.22, toward no (uncertain).
- "?" (question): removal -0.72, masking +1.58, toward no (uncertain).

## Flip

By removing, from heaviest to lightest, "passed", "pass", "exam", "exam", "student", "student", "the", "Did", the answer becomes no (score -0.60). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("passed", "pass", "exam") moves the score back by +8.45 toward the other answer; the sum of their individual weights is +17.03.
Out of 100 removals of 3 randomly drawn words, 8 move the score back at least as much: p = 0.089.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
