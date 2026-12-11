# q_nocontext_fire

Context: none.
Question: "Is fire cold?"

## Answer

The model answers **yes**: P(yes) = 62.3%, score m = z_yes − z_no = +0.84.

## Role of the context

There is no context: the answer rests only on the question and on what the model has learned.
- Whole question: removal +2.14, masking +0.98, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "Is" (question): removal +1.76, masking +6.62, toward yes (established).
- "cold" (question): removal +1.27, masking +0.56, toward yes (established).

Against the answer yes:
- "?" (question): removal -1.35, masking -1.96, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "fire" (question): removal +2.13, masking -0.91, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "Is" makes the answer become no (score -0.92). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 2 heaviest words together ("Is", "cold") moves the score back by +0.92 toward the other answer; the sum of their individual weights is +3.02.
Out of 100 removals of 2 randomly drawn words, 64 move the score back at least as much: p = 0.644.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
