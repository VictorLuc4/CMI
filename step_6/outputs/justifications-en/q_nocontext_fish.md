# q_nocontext_fish

Context: none.
Question: "Can fish fly?"

## Answer

The model answers **yes**: P(yes) = 94.6%, score m = z_yes − z_no = +4.76.

## Role of the context

There is no context: the answer rests only on the question and on what the model has learned.
- Whole question: removal +6.06, masking +4.90, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "fish" (question): removal +3.06, masking +3.09, toward yes (established).
- "Can" (question): removal +2.55, masking +4.42, toward yes (established).

Against the answer yes:
- no words.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "?" (question): removal +0.84, masking -1.80, toward yes (uncertain).
- "fly" (question): removal +0.70, masking -2.07, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "fish", "Can" makes the answer become no (score -1.25). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 2 heaviest words together ("fish", "Can") moves the score back by +6.00 toward the other answer; the sum of their individual weights is +5.61.
Out of 100 removals of 2 randomly drawn words, 21 move the score back at least as much: p = 0.218.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
