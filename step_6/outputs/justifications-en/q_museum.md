# q_museum

Context: "The museum is closed on Mondays. Today is a sunny day."
Question: "Is the museum closed on Mondays?"

## Answer

The model answers **yes**: P(yes) = 93.8%, score m = z_yes − z_no = +4.53.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 79.5%, score +2.26.
So the model would already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +2.27, masking +9.95, toward yes (established).
- Whole question: removal +8.89, masking +8.83, toward yes (established).
- Sentence "The museum is closed on Mondays.": removal +5.63, masking +11.48, toward yes (established).
- Sentence "Today is a sunny day.": removal -1.45, masking -1.55, toward no (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "closed" (context): removal +12.85, masking +6.31, toward yes (established).
- "Mondays" (context): removal +3.94, masking +0.61, toward yes (established).
- "closed" (question): removal +2.68, masking +0.69, toward yes (established).
- "is" (context): removal +2.15, masking +3.65, toward yes (established).
- "The" (context): removal +1.67, masking +0.28, toward yes (established).
- "." (context): removal +1.10, masking +0.33, toward yes (established).

Against the answer yes:
- "sunny" (context): removal -3.43, masking -3.74, toward no (established).
- "." (context): removal -3.08, masking -1.17, toward no (established).
- "?" (question): removal -1.58, masking -2.55, toward no (established).
- "the" (question): removal -1.58, masking -1.80, toward no (established).
- "museum" (question): removal -1.40, masking -1.13, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Mondays" (question): removal -3.78, masking +3.14, toward no (uncertain).
- "Today" (context): removal +3.69, masking -1.30, toward yes (uncertain).
- "day" (context): removal +3.48, masking -3.84, toward yes (uncertain).
- "museum" (context): removal +2.42, masking -1.31, toward yes (uncertain).
- "a" (context): removal +2.27, masking -1.93, toward yes (uncertain).
- "on" (context): removal -2.03, masking +0.05, toward no (uncertain).
- "on" (question): removal -0.82, masking +1.71, toward no (uncertain).
- "Is" (question): removal +0.46, masking -2.10, toward yes (uncertain).
- "is" (context): removal +0.12, masking -1.53, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "closed" makes the answer become no (score -8.32). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("closed", "Mondays", "closed") moves the score back by +8.34 toward the other answer; the sum of their individual weights is +19.46.
Out of 100 removals of 3 randomly drawn words, 9 move the score back at least as much: p = 0.099.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
