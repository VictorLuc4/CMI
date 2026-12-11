# rain_b

Context: "It is snowing in Oslo."
Question: "Is it raining in Oslo?"

## Answer

The model answers **yes**: P(yes) = 98.1%, score m = z_yes − z_no = +6.53.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 91.9%, score +4.06.
So the model would already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +2.48, masking +4.81, toward yes (established).
- Whole question: removal -1.71, masking +5.41, toward no (uncertain).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "snowing" (context): removal +7.89, masking +8.05, toward yes (established).
- "It" (context): removal +2.53, masking +0.15, toward yes (established).
- "Oslo" (question): removal +1.68, masking +2.32, toward yes (established).
- "in" (context): removal +0.11, masking +1.15, toward yes (established).

Against the answer yes:
- "raining" (question): removal -2.16, masking -0.52, toward no (established).
- "." (context): removal -0.39, masking -0.14, toward no (established).
- "Is" (question): removal -0.26, masking -1.10, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "in" (question): removal +1.55, masking -0.25, toward yes (uncertain).
- "it" (question): removal -1.14, masking +1.32, toward no (uncertain).
- "is" (context): removal -0.46, masking +1.83, toward no (uncertain).
- "Oslo" (context): removal +0.42, masking -0.39, toward yes (uncertain).
- "?" (question): removal +0.32, masking -0.13, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "snowing" makes the answer become no (score -1.35). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("snowing", "It", "Oslo") moves the score back by +9.54 toward the other answer; the sum of their individual weights is +12.10.
Out of 100 removals of 3 randomly drawn words, 6 move the score back at least as much: p = 0.069.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
