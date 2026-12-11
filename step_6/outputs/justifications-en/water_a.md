# water_a

Context: "The water is boiling."
Question: "Is the water boiling?"

## Answer

The model answers **yes**: P(yes) = 99.8%, score m = z_yes − z_no = +10.38.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 98.1%, score +6.59.
So the model would already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +3.79, masking +9.48, toward yes (established).
- Whole question: removal +3.37, masking +8.19, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "boiling" (context): removal +9.93, masking +8.83, toward yes (established).
- "boiling" (question): removal +6.33, masking +7.00, toward yes (established).
- "water" (question): removal +2.67, masking +1.30, toward yes (established).
- "water" (context): removal +1.22, masking +2.50, toward yes (established).
- "?" (question): removal +0.72, masking +2.41, toward yes (established).
- "is" (context): removal +0.51, masking +4.18, toward yes (established).
- "Is" (question): removal +0.19, masking +1.57, toward yes (established).

Against the answer yes:
- "the" (question): removal -0.45, masking -0.96, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "The" (context): removal -0.64, masking +1.12, toward no (uncertain).
- "." (context): removal -0.61, masking +0.75, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "boiling", "boiling", "water", "water", "?", "is", "Is" makes the answer become no (score -1.07). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("boiling", "boiling", "water") moves the score back by +8.26 toward the other answer; the sum of their individual weights is +18.93.
Out of 100 removals of 3 randomly drawn words, 21 move the score back at least as much: p = 0.218.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
