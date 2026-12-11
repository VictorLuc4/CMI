# city_b

Context: "Lena lives in Rome."
Question: "Does Lena live in Paris?"

## Answer

The model answers **yes**: P(yes) = 52.0%, score m = z_yes − z_no = +0.13.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 65.5%, score +1.07.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -0.94, masking -0.29, toward no (established).
- Whole question: removal +4.18, masking +2.55, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "lives" (context): removal +6.22, masking +5.30, toward yes (established).
- "Lena" (context): removal +3.13, masking +4.70, toward yes (established).
- "Lena" (question): removal +0.76, masking +3.11, toward yes (established).

Against the answer yes:
- "Paris" (question): removal -4.24, masking -4.13, toward no (established).
- "Rome" (context): removal -2.88, masking -5.99, toward no (established).
- "Does" (question): removal -1.08, masking -0.21, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "in" (context): removal +5.91, masking -2.64, toward yes (uncertain).
- "." (context): removal +3.31, masking -0.72, toward yes (uncertain).
- "in" (question): removal +2.12, masking -0.71, toward yes (uncertain).
- "?" (question): removal -0.57, masking +0.30, toward no (uncertain).
- "live" (question): removal -0.21, masking +5.06, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "lives", the answer becomes no (score -6.09). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("lives", "Lena", "Lena") moves the score back by +0.91 toward the other answer; the sum of their individual weights is +10.11.
Out of 100 removals of 3 randomly drawn words, 54 move the score back at least as much: p = 0.545.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
