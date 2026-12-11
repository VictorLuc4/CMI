# sky_b

Context: "The sky is green."
Question: "Is the sky blue?"

## Answer

The model answers **yes**: P(yes) = 64.9%, score m = z_yes − z_no = +1.02.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 97.0%, score +5.78.
So the model would already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -4.76, masking +2.29, toward no (uncertain).
- Whole question: removal +2.32, masking +3.42, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "?" (question): removal +4.15, masking +2.77, toward yes (established).
- "blue" (question): removal +3.43, masking +3.49, toward yes (established).
- "sky" (context): removal +1.95, masking +1.76, toward yes (established).
- "sky" (question): removal +0.63, masking +3.72, toward yes (established).
- "The" (context): removal +0.32, masking +0.45, toward yes (established).

Against the answer yes:
- "green" (context): removal -4.38, masking -5.03, toward no (established).
- "Is" (question): removal -1.30, masking -0.17, toward no (established).
- "is" (context): removal -0.25, masking -0.92, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "the" (question): removal -2.09, masking +0.52, toward no (uncertain).
- "." (context): removal +0.19, masking -2.68, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "?" makes the answer become no (score -3.13). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("?", "blue", "sky") moves the score back by +4.41 toward the other answer; the sum of their individual weights is +9.53.
Out of 100 removals of 3 randomly drawn words, 9 move the score back at least as much: p = 0.099.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
