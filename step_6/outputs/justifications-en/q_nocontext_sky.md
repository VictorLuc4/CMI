# q_nocontext_sky

Context: none.
Question: "Is the sky blue?"

## Answer

The model answers **yes**: P(yes) = 97.0%, score m = z_yes − z_no = +5.78.

## Role of the context

There is no context: the answer rests only on the question and on what the model has learned.
- Whole question: removal +7.09, masking +5.93, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "sky" (question): removal +9.15, masking +6.54, toward yes (established).
- "blue" (question): removal +7.47, masking +5.17, toward yes (established).
- "the" (question): removal +6.63, masking +4.69, toward yes (established).
- "?" (question): removal +1.55, masking +3.83, toward yes (established).
- "Is" (question): removal +0.60, masking +9.77, toward yes (established).

Against the answer yes:
- no words.

## Uncertain elements

None: for each word, the two references agree or the effect is zero.

## Flip

Removing, from heaviest to lightest, "sky" makes the answer become no (score -3.37). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("sky", "blue", "the") moves the score back by +6.10 toward the other answer; the sum of their individual weights is +23.25.
Out of 100 removals of 3 randomly drawn words, 46 move the score back at least as much: p = 0.465.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
