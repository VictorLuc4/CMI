# city_a

Context: "Lena lives in Paris."
Question: "Does Lena live in Paris?"

## Answer

The model answers **yes**: P(yes) = 99.8%, score m = z_yes − z_no = +10.65.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 65.5%, score +1.07.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +9.59, masking +10.23, toward yes (established).
- Whole question: removal +12.12, masking +11.51, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "Paris" (context): removal +7.65, masking +4.54, toward yes (established).
- "Paris" (question): removal +4.77, masking +5.47, toward yes (established).
- "Lena" (question): removal +3.35, masking +8.24, toward yes (established).
- "Lena" (context): removal +3.31, masking +5.23, toward yes (established).
- "lives" (context): removal +2.44, masking +1.04, toward yes (established).
- "in" (question): removal +1.93, masking +6.46, toward yes (established).
- "in" (context): removal +1.68, masking +5.91, toward yes (established).
- "Does" (question): removal +1.41, masking +2.87, toward yes (established).
- "live" (question): removal +0.65, masking +0.06, toward yes (established).

Against the answer yes:
- no word.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "." (context): removal -1.36, masking +1.55, toward no (uncertain).
- "?" (question): removal -0.18, masking +6.95, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "Paris", "Paris", "Lena", "Lena", "lives", the answer becomes no (score -0.12). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("Paris", "Paris", "Lena") moves the score back by +7.48 toward the other answer; the sum of their individual weights is +15.77.
Out of 100 removals of 3 randomly drawn words, 39 move the score back at least as much: p = 0.396.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
