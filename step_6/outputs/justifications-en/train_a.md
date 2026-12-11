# train_a

Context: "The train is late."
Question: "Is the train late?"

## Answer

The model answers **yes**: P(yes) = 99.8%, score m = z_yes − z_no = +10.11.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 50.7%, score +0.05.
So the model would already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +10.06, masking +15.59, toward yes (established).
- Whole question: removal +4.36, masking +11.09, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "late" (context): removal +13.89, masking +8.44, toward yes (established).
- "late" (question): removal +9.70, masking +10.57, toward yes (established).
- "train" (context): removal +4.17, masking +3.17, toward yes (established).
- "train" (question): removal +3.68, masking +1.86, toward yes (established).
- "is" (context): removal +2.01, masking +6.46, toward yes (established).
- "Is" (question): removal +1.77, masking +2.25, toward yes (established).
- "The" (context): removal +1.74, masking +2.47, toward yes (established).
- "?" (question): removal +0.96, masking +4.15, toward yes (established).
- "the" (question): removal +0.09, masking +0.61, toward yes (established).

Against the answer yes:
- no words.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "." (context): removal -0.85, masking +0.90, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "late" makes the answer become no (score -3.78). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("late", "late", "train") moves the score back by +11.62 toward the other answer; the sum of their individual weights is +27.76.
Out of 100 removals of 3 randomly drawn words, 14 move the score back at least as much: p = 0.149.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
