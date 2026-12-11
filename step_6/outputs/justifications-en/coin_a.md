# coin_a

Context: "The coin landed on heads."
Question: "Did the coin land on heads?"

## Answer

The model answers **yes**: P(yes) = 98.7%, score m = z_yes − z_no = +7.27.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 90.4%, score +3.74.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +3.53, masking +6.90, toward yes (established).
- Whole question: removal +1.30, masking +5.85, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "heads" (context): removal +5.32, masking +5.80, toward yes (established).
- "heads" (question): removal +4.35, masking +14.56, toward yes (established).
- "coin" (context): removal +2.59, masking +1.55, toward yes (established).
- "landed" (context): removal +2.47, masking +0.78, toward yes (established).
- "Did" (question): removal +2.44, masking +2.02, toward yes (established).
- "on" (question): removal +1.78, masking +10.80, toward yes (established).
- "land" (question): removal +1.77, masking +2.01, toward yes (established).
- "on" (context): removal +1.30, masking +10.22, toward yes (established).
- "coin" (question): removal +0.77, masking +3.28, toward yes (established).
- "the" (question): removal +0.62, masking +5.49, toward yes (established).
- "The" (context): removal +0.31, masking +0.31, toward yes (established).
- "?" (question): removal +0.27, masking +5.93, toward yes (established).

Against the answer yes:
- no word.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "." (context): removal -0.36, masking +7.95, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "heads", "heads", "coin", the answer becomes no (score -0.28). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("heads", "heads", "coin") moves the score back by +7.55 toward the other answer; the sum of their individual weights is +12.26.
Out of 100 removals of 3 randomly drawn words, 9 move the score back at least as much: p = 0.099.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
