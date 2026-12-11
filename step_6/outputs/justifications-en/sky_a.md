# sky_a

Context: "The sky is blue."
Question: "Is the sky blue?"

## Answer

The model answers **yes**: P(yes) = 99.7%, score m = z_yes − z_no = +9.90.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 97.0%, score +5.78.
So the model would already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +4.12, masking +11.17, toward yes (established).
- Whole question: removal +0.36, masking +4.93, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "blue" (context): removal +4.50, masking +3.86, toward yes (established).
- "sky" (context): removal +3.09, masking +2.61, toward yes (established).
- "blue" (question): removal +1.35, masking +5.73, toward yes (established).
- "is" (context): removal +0.91, masking +3.10, toward yes (established).
- "?" (question): removal +0.80, masking +3.33, toward yes (established).
- "Is" (question): removal +0.70, masking +0.40, toward yes (established).
- "sky" (question): removal +0.32, masking +3.15, toward yes (established).
- "The" (context): removal +0.08, masking +0.83, toward yes (established).

Against the answer yes:
- no words.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "the" (question): removal -0.55, masking +1.31, toward no (uncertain).
- "." (context): removal -0.15, masking +0.11, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "blue", "sky", "blue" makes the answer become no (score -1.68). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("blue", "sky", "blue") moves the score back by +11.59 toward the other answer; the sum of their individual weights is +8.94.
Out of 100 removals of 3 randomly drawn words, 2 move the score back at least as much: p = 0.030.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
