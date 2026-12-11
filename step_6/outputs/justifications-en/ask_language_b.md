# ask_language_b

Context: "Leo speaks Spanish."
Question: "Does Leo speak German?"

## Answer

The model answers **no**: P(yes) = 2.6%, score m = z_yes − z_no = -6.05.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 66.8%, score +1.16.
The context therefore flips the answer.

- Whole context: removal -7.22, masking -6.79, toward no (established).
- Whole question: removal -13.25, masking -8.70, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "German" (question): removal -10.88, masking -13.20, toward no (established).
- "Spanish" (context): removal -9.56, masking -8.42, toward no (established).
- "Leo" (question): removal -6.39, masking -5.44, toward no (established).
- "speaks" (context): removal -3.09, masking -4.35, toward no (established).
- "Leo" (context): removal -2.10, masking -2.53, toward no (established).
- "speak" (question): removal -1.93, masking -2.67, toward no (established).
- "." (context): removal -0.26, masking -6.63, toward no (established).

Against the answer no:
- no word.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "?" (question): removal -3.58, masking +0.40, toward no (uncertain).
- "Does" (question): removal +2.42, masking -0.51, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "German", the answer becomes yes (score +4.82). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("German", "Spanish", "Leo") moves the score back by +11.22 toward the other answer; the sum of their individual weights is +26.83.
Out of 100 removals of 3 randomly drawn words, 10 move the score back at least as much: p = 0.109.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
