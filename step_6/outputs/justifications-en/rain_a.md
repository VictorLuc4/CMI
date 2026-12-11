# rain_a

Context: "It is raining in Oslo."
Question: "Is it raining in Oslo?"

## Answer

The model answers **yes**: P(yes) = 99.3%, score m = z_yes − z_no = +8.20.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 91.9%, score +4.06.
So the model would already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +4.14, masking +6.48, toward yes (established).
- Whole question: removal +1.42, masking +6.38, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "raining" (context): removal +9.55, masking +9.72, toward yes (established).
- "in" (question): removal +4.34, masking +3.28, toward yes (established).
- "raining" (question): removal +2.00, masking +2.42, toward yes (established).
- "Oslo" (context): removal +1.91, masking +2.13, toward yes (established).
- "It" (context): removal +1.88, masking +0.82, toward yes (established).
- "Oslo" (question): removal +1.11, masking +4.14, toward yes (established).
- "is" (context): removal +0.11, masking +2.81, toward yes (established).
- "Is" (question): removal +0.06, masking +0.29, toward yes (established).

Against the answer yes:
- no words.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "it" (question): removal -0.91, masking +1.10, toward no (uncertain).
- "." (context): removal -0.76, masking +2.17, toward no (uncertain).
- "?" (question): removal -0.25, masking +2.80, toward no (uncertain).
- "in" (context): removal -0.01, masking +1.61, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "raining" makes the answer become no (score -1.35). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("raining", "in", "raining") moves the score back by +2.56 toward the other answer; the sum of their individual weights is +15.89.
Out of 100 removals of 3 randomly drawn words, 57 move the score back at least as much: p = 0.574.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
