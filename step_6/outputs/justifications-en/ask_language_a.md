# ask_language_a

Context: "Leo speaks Spanish."
Question: "Does Leo speak Spanish?"

## Answer

The model answers **yes**: P(yes) = 99.0%, score m = z_yes − z_no = +7.71.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 77.6%, score +2.07.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +5.64, masking +6.62, toward yes (established).
- Whole question: removal +0.51, masking +5.06, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "Spanish" (context): removal +5.97, masking +5.08, toward yes (established).
- "speaks" (context): removal +4.83, masking +6.97, toward yes (established).
- "speak" (question): removal +4.33, masking +2.88, toward yes (established).
- "Spanish" (question): removal +2.88, masking +0.56, toward yes (established).
- "Does" (question): removal +2.20, masking +2.10, toward yes (established).
- "Leo" (context): removal +2.01, masking +5.29, toward yes (established).
- "?" (question): removal +0.13, masking +4.65, toward yes (established).
- "." (context): removal +0.06, masking +1.54, toward yes (established).

Against the answer yes:
- no word.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Leo" (question): removal +0.13, masking -1.11, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "Spanish", "speaks", "speak", the answer becomes no (score -4.83). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("Spanish", "speaks", "speak") moves the score back by +12.54 toward the other answer; the sum of their individual weights is +15.13.
Out of 100 removals of 3 randomly drawn words, 1 moves the score back at least as much: p = 0.020.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
