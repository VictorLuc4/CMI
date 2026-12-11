# baby_a

Context: "The baby is asleep."
Question: "Is the baby asleep?"

## Answer

The model answers **yes**: P(yes) = 99.4%, score m = z_yes − z_no = +8.50.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 51.4%, score +0.09.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +8.40, masking +11.54, toward yes (established).
- Whole question: removal +2.31, masking +4.84, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "asleep" (context): removal +11.16, masking +10.18, toward yes (established).
- "asleep" (question): removal +5.59, masking +4.65, toward yes (established).
- "baby" (context): removal +4.36, masking +3.83, toward yes (established).
- "is" (context): removal +2.79, masking +2.00, toward yes (established).
- "Is" (question): removal +1.39, masking +1.54, toward yes (established).
- "baby" (question): removal +1.03, masking +2.21, toward yes (established).
- "The" (context): removal +0.63, masking +0.25, toward yes (established).
- "the" (question): removal +0.47, masking +0.30, toward yes (established).

Against the answer yes:
- "." (context): removal -0.69, masking -1.22, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "?" (question): removal -0.43, masking +1.37, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "asleep", the answer becomes no (score -2.66). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("asleep", "asleep", "baby") moves the score back by +9.96 toward the other answer; the sum of their individual weights is +21.11.
Out of 100 removals of 3 randomly drawn words, 15 move the score back at least as much: p = 0.158.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
