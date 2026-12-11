# q_nocontext_paris

Context: none.
Question: "Is Paris the capital of France?"

## Answer

The model answers **yes**: P(yes) = 94.0%, score m = z_yes − z_no = +4.58.

## Role of the context

There is no context: the answer rests only on the question and on what the model has learned.
- Whole question: removal +5.89, masking +4.96, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "Paris" (question): removal +4.47, masking +3.75, toward yes (established).
- "capital" (question): removal +3.77, masking +2.34, toward yes (established).
- "the" (question): removal +2.27, masking +3.38, toward yes (established).
- "of" (question): removal +1.84, masking +1.67, toward yes (established).
- "France" (question): removal +1.81, masking +2.75, toward yes (established).

Against the answer yes:
- no words.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Is" (question): removal -1.04, masking +4.16, toward no (uncertain).
- "?" (question): removal -0.61, masking +1.82, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "Paris", "capital", "the" makes the answer become no (score -1.19). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("Paris", "capital", "the") moves the score back by +5.77 toward the other answer; the sum of their individual weights is +10.51.
Out of 100 removals of 3 randomly drawn words, 10 move the score back at least as much: p = 0.109.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
