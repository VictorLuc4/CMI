# ask_drink_a

Context: "Anna ordered tea."
Question: "Did Anna order tea?"

## Answer

The model answers **yes**: P(yes) = 99.0%, score m = z_yes − z_no = +7.67.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 94.4%, score +4.70.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +2.97, masking +1.58, toward yes (established).
- Whole question: removal -0.64, masking +0.47, toward no (uncertain).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "order" (question): removal +4.16, masking +5.78, toward yes (established).
- "tea" (context): removal +3.64, masking +3.76, toward yes (established).
- "ordered" (context): removal +2.53, masking +6.36, toward yes (established).
- "Anna" (context): removal +1.21, masking +1.79, toward yes (established).
- "tea" (question): removal +0.53, masking +3.70, toward yes (established).
- "?" (question): removal +0.44, masking +5.16, toward yes (established).

Against the answer yes:
- "Anna" (question): removal -1.72, masking -0.10, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "." (context): removal -1.54, masking +0.99, toward no (uncertain).
- "Did" (question): removal -0.27, masking +0.18, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "order", "tea", "ordered", "Anna", "tea", the answer becomes no (score -1.26). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("order", "tea", "ordered") moves the score back by +3.62 toward the other answer; the sum of their individual weights is +10.33.
Out of 100 removals of 3 randomly drawn words, 31 move the score back at least as much: p = 0.317.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
