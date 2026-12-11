# pet_a

Context: "Tom has a dog."
Question: "Does Tom have a dog?"

## Answer

The model answers **yes**: P(yes) = 98.3%, score m = z_yes − z_no = +6.81.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 95.0%, score +4.92.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +1.89, masking +1.99, toward yes (established).
- Whole question: removal +2.21, masking +5.89, toward yes (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "dog" (context): removal +2.31, masking +3.38, toward yes (established).
- "dog" (question): removal +2.05, masking +2.82, toward yes (established).
- "has" (context): removal +1.97, masking +4.40, toward yes (established).
- "Tom" (context): removal +1.33, masking +4.32, toward yes (established).
- "a" (context): removal +1.28, masking +1.59, toward yes (established).
- "a" (question): removal +0.58, masking +0.42, toward yes (established).
- "Tom" (question): removal +0.42, masking +5.55, toward yes (established).
- "have" (question): removal +0.07, masking +5.02, toward yes (established).

Against the answer yes:
- "." (context): removal -0.76, masking -1.31, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "Does" (question): removal -0.72, masking +10.26, toward no (uncertain).
- "?" (question): removal -0.36, masking +1.44, toward no (uncertain).

## Flip

By removing, from heaviest to lightest, "dog", "dog", "has", the answer becomes no (score -0.75). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("dog", "dog", "has") moves the score back by +7.56 toward the other answer; the sum of their individual weights is +6.33.
Out of 100 removals of 3 randomly drawn words, 3 move the score back at least as much: p = 0.040.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
