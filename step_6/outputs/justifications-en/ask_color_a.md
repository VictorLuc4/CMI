# ask_color_a

Context: "The car is red."
Question: "Is the car red?"

## Answer

The model answers **yes**: P(yes) = 99.6%, score m = z_yes − z_no = +9.27.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 95.6%, score +5.12.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +4.16, masking +6.67, toward yes (established).
- Whole question: removal +2.36, masking +7.99, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "red" (context): removal +5.26, masking +5.78, toward yes (established).
- "red" (question): removal +4.12, masking +8.48, toward yes (established).
- "car" (context): removal +3.19, masking +1.79, toward yes (established).
- "is" (context): removal +1.70, masking +5.20, toward yes (established).
- "car" (question): removal +1.31, masking +4.93, toward yes (established).
- "?" (question): removal +1.12, masking +4.56, toward yes (established).
- "Is" (question): removal +0.92, masking +1.04, toward yes (established).
- "." (context): removal +0.26, masking +1.29, toward yes (established).
- "the" (question): removal +0.05, masking +1.17, toward yes (established).

Against the answer yes:
- no word.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "The" (context): removal -0.31, masking +0.41, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "red", "red", "car", the answer becomes no (score -0.59). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("red", "red", "car") moves the score back by +9.87 toward the other answer; the sum of their individual weights is +12.56.
Out of 100 removals of 3 randomly drawn words, 4 move the score back at least as much: p = 0.050.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
