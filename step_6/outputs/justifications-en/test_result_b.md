# test_result_b

Context: "The test result is negative."
Question: "Is the test result positive?"

## Answer

The model answers **no**: P(yes) = 0.4%, score m = z_yes − z_no = -9.02.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 76.2%, score +1.94.
So the context flips the answer.

- Whole context: removal -10.96, masking -8.51, toward no (established).
- Whole question: removal -8.90, masking -8.48, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "negative" (context): removal -10.51, masking -8.19, toward no (established).
- "positive" (question): removal -9.20, masking -6.56, toward no (established).
- "test" (question): removal -8.09, masking -4.21, toward no (established).
- "test" (context): removal -6.54, masking -7.43, toward no (established).
- "?" (question): removal -5.95, masking -5.74, toward no (established).
- "Is" (question): removal -5.54, masking -1.55, toward no (established).
- "is" (context): removal -4.86, masking -9.26, toward no (established).
- "." (context): removal -4.73, masking -4.76, toward no (established).
- "result" (question): removal -4.26, masking -6.72, toward no (established).
- "The" (context): removal -3.80, masking -6.31, toward no (established).
- "the" (question): removal -1.79, masking -2.07, toward no (established).
- "result" (context): removal -1.56, masking -4.10, toward no (established).

Against the answer no:
- no words.

## Uncertain elements

None: for each word, the two references agree or the effect is zero.

## Flip

Removing, from heaviest to lightest, "negative" makes the answer become yes (score +1.50). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("negative", "positive", "test") moves the score back by +7.84 toward the other answer; the sum of their individual weights is +27.81.
Out of 100 removals of 3 randomly drawn words, 77 move the score back at least as much: p = 0.772.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
