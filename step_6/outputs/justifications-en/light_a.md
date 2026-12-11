# light_a

Context: "The kitchen light is on."
Question: "Is the kitchen light on?"

## Answer

The model answers **yes**: P(yes) = 99.8%, score m = z_yes − z_no = +10.79.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 98.5%, score +7.02.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +3.77, masking +6.06, toward yes (established).
- Whole question: removal +0.82, masking +3.16, toward yes (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "light" (context): removal +4.21, masking +5.59, toward yes (established).
- "Is" (question): removal +2.80, masking +1.49, toward yes (established).
- "on" (context): removal +2.36, masking +1.57, toward yes (established).
- "light" (question): removal +2.04, masking +2.84, toward yes (established).
- "is" (context): removal +1.85, masking +3.32, toward yes (established).
- "on" (question): removal +1.75, masking +2.38, toward yes (established).
- "kitchen" (context): removal +1.36, masking +6.00, toward yes (established).
- "?" (question): removal +1.18, masking +1.26, toward yes (established).
- "kitchen" (question): removal +0.19, masking +5.08, toward yes (established).

Against the answer yes:
- no words.

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "The" (context): removal -0.93, masking +2.70, toward no (uncertain).
- "the" (question): removal -0.10, masking +3.44, toward no (uncertain).
- "." (context): removal -4.7e-03, masking +1.02, toward no (uncertain).

## Flip

By removing, from heaviest to lightest, "light", "Is", "on", "light", "is", "on", "kitchen", "?", "kitchen", the answer becomes no (score -1.07). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("light", "Is", "on") moves the score back by +7.01 toward the other answer; the sum of their individual weights is +9.37.
Out of 100 removals of 3 randomly drawn words, 11 move the score back at least as much: p = 0.119.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
