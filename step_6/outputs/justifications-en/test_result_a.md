# test_result_a

Context: "The test result is positive."
Question: "Is the test result positive?"

## Answer

The model answers **yes**: P(yes) = 98.6%, score m = z_yes − z_no = +7.07.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 76.2%, score +1.94.
So the model would already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +5.13, masking +7.58, toward yes (established).
- Whole question: removal +3.66, masking +6.19, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "positive" (context): removal +5.57, masking +7.90, toward yes (established).
- "positive" (question): removal +5.25, masking +7.39, toward yes (established).
- "is" (context): removal +2.52, masking +5.30, toward yes (established).
- "The" (context): removal +1.74, masking +4.45, toward yes (established).
- "test" (question): removal +0.32, masking +0.15, toward yes (established).
- "the" (question): removal +0.15, masking +1.70, toward yes (established).
- "result" (question): removal +0.06, masking +2.46, toward yes (established).

Against the answer yes:
- "." (context): removal -0.51, masking -0.73, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "result" (context): removal -1.39, masking +3.45, toward no (uncertain).
- "test" (context): removal -0.63, masking +2.40, toward no (uncertain).
- "Is" (question): removal -0.25, masking +0.85, toward no (uncertain).
- "?" (question): removal -0.12, masking +1.80, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "positive", "positive", "is", "The", "test" makes the answer become no (score -0.59). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("positive", "positive", "is") moves the score back by +3.46 toward the other answer; the sum of their individual weights is +13.34.
Out of 100 removals of 3 randomly drawn words, 49 move the score back at least as much: p = 0.495.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
