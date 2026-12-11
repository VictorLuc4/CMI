# q_sky_distractor

Context: "The sky is green today. My neighbour bought a new car."
Question: "Is the sky blue?"

## Answer

The model answers **no**: P(yes) = 5.3%, score m = z_yes − z_no = -4.80.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 97.0%, score +5.78.
So the context flips the answer.

- Whole context: removal -10.58, masking -3.37, toward no (established).
- Whole question: removal -4.44, masking -4.47, toward no (established).
- Sentence "My neighbour bought a new car.": removal -7.24, masking -6.21, toward no (established).
- Sentence "The sky is green today.": removal -2.73, masking -2.91, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer no:
- "green" (context): removal -4.77, masking -1.66, toward no (established).
- "the" (question): removal -2.79, masking -1.50, toward no (established).
- "sky" (context): removal -2.04, masking -0.45, toward no (established).
- "?" (question): removal -1.06, masking -2.81, toward no (established).
- "." (context): removal -0.95, masking -0.05, toward no (established).
- "sky" (question): removal -0.58, masking -1.36, toward no (established).
- "." (context): removal -0.52, masking -0.71, toward no (established).
- "bought" (context): removal -0.11, masking -1.97, toward no (established).

Against the answer no:
- "new" (context): removal +2.43, masking +0.08, toward yes (established).
- "The" (context): removal +0.99, masking +1.71, toward yes (established).
- "is" (context): removal +0.59, masking +0.48, toward yes (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "blue" (question): removal -1.69, masking +0.47, toward no (uncertain).
- "car" (context): removal +1.51, masking -0.29, toward yes (uncertain).
- "today" (context): removal -0.48, masking +0.13, toward no (uncertain).
- "neighbour" (context): removal +0.47, masking -0.36, toward yes (uncertain).
- "My" (context): removal +0.44, masking -1.64, toward yes (uncertain).
- "a" (context): removal +0.20, masking -2.20, toward yes (uncertain).
- "Is" (question): removal +3.1e-03, masking -1.90, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "green", "the", "sky", "?", "." makes the answer become yes (score +0.95). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("green", "the", "sky") moves the score back by +3.41 toward the other answer; the sum of their individual weights is +9.60.
Out of 100 removals of 3 randomly drawn words, 18 move the score back at least as much: p = 0.188.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
