# q_vegetarian

Context: "Sarah is a vegetarian. She lives near the station."
Question: "Does Sarah eat meat?"

## Answer

The model answers **yes**: P(yes) = 50.9%, score m = z_yes − z_no = +0.06.

## Role of the context

Without context, the model would answer **no**: P(yes) = 35.7%, score -0.98.
So the context flips the answer.

- Whole context: removal +1.04, masking -3.28, toward yes (uncertain).
- Whole question: removal +2.80, masking +0.65, toward yes (established).
- Sentence "Sarah is a vegetarian.": removal +3.26, masking +2.74, toward yes (established).
- Sentence "She lives near the station.": removal -1.96, masking -3.48, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "vegetarian" (context): removal +4.32, masking +2.47, toward yes (established).
- "Does" (question): removal +2.44, masking +3.48, toward yes (established).
- "eat" (question): removal +1.84, masking +2.94, toward yes (established).
- "Sarah" (question): removal +1.27, masking +3.03, toward yes (established).

Against the answer yes:
- "?" (question): removal -2.40, masking -1.37, toward no (established).
- "station" (context): removal -1.60, masking -1.45, toward no (established).
- "lives" (context): removal -1.47, masking -1.66, toward no (established).
- "near" (context): removal -1.27, masking -0.21, toward no (established).
- "She" (context): removal -1.04, masking -0.15, toward no (established).
- "." (context): removal -0.95, masking -0.70, toward no (established).
- "is" (context): removal -0.75, masking -2.22, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "." (context): removal -1.63, masking +1.56, toward no (uncertain).
- "the" (context): removal -0.57, masking +0.37, toward no (uncertain).
- "meat" (question): removal -0.23, masking +8.7e-04, toward no (uncertain).
- "Sarah" (context): removal +0.19, masking -1.24, toward yes (uncertain).
- "a" (context): removal -0.11, masking +3.32, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "vegetarian" makes the answer become no (score -4.26). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("vegetarian", "Does", "eat") moves the score back by +5.37 toward the other answer; the sum of their individual weights is +8.60.
Out of 100 removals of 3 randomly drawn words, 5 move the score back at least as much: p = 0.059.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
