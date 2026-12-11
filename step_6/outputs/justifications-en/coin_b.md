# coin_b

Context: "The coin landed on tails."
Question: "Did the coin land on heads?"

## Answer

The model answers **yes**: P(yes) = 91.3%, score m = z_yes − z_no = +3.92.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 90.4%, score +3.74.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +0.18, masking +3.55, toward yes (established).
- Whole question: removal -1.85, masking +2.39, toward no (uncertain).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "tails" (context): removal +1.97, masking +2.46, toward yes (established).
- "landed" (context): removal +1.11, masking +0.56, toward yes (established).
- "heads" (question): removal +0.65, masking +10.21, toward yes (established).
- "land" (question): removal +0.36, masking +1.40, toward yes (established).
- "on" (question): removal +0.26, masking +8.49, toward yes (established).
- "the" (question): removal +0.19, masking +1.80, toward yes (established).
- "coin" (context): removal +0.15, masking +0.71, toward yes (established).
- "?" (question): removal +0.13, masking +7.63, toward yes (established).

Against the answer yes:
- "The" (context): removal -1.64, masking -2.18, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "on" (context): removal -1.31, masking +6.10, toward no (uncertain).
- "." (context): removal -0.43, masking +1.98, toward no (uncertain).
- "coin" (question): removal -0.32, masking +0.40, toward no (uncertain).
- "Did" (question): removal -0.01, masking +0.27, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "tails", "landed", "heads", "land", "on", "the", "coin", the answer becomes no (score -1.30). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("tails", "landed", "heads") moves the score back by +3.57 toward the other answer; the sum of their individual weights is +3.73.
Out of 100 removals of 3 randomly drawn words, 15 move the score back at least as much: p = 0.158.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
