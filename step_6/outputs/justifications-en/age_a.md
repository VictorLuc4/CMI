# age_a

Context: "Paul is older than Marie."
Question: "Is Paul older than Marie?"

## Answer

The model answers **yes**: P(yes) = 84.3%, score m = z_yes − z_no = +2.80.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 85.5%, score +2.95.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -0.15, masking -0.68, toward no (established).
- Whole question: removal +0.02, masking +2.92, toward yes (established).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "Paul" (question): removal +3.85, masking +1.40, toward yes (established).
- "older" (context): removal +2.02, masking +0.38, toward yes (established).
- "Is" (question): removal +1.62, masking +0.58, toward yes (established).
- "older" (question): removal +1.03, masking +1.12, toward yes (established).
- "?" (question): removal +0.53, masking +1.83, toward yes (established).
- "Marie" (question): removal +0.13, masking +0.19, toward yes (established).

Against the answer yes:
- "." (context): removal -1.22, masking -0.93, toward no (established).
- "is" (context): removal -0.38, masking -0.62, toward no (established).
- "than" (context): removal -0.15, masking -1.78, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "Marie" (context): removal +1.48, masking -0.43, toward yes (uncertain).
- "than" (question): removal +1.03, masking -1.22, toward yes (uncertain).
- "Paul" (context): removal +0.52, masking -0.26, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "Paul", the answer becomes no (score -1.05). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("Paul", "older", "Is") moves the score back by +3.77 toward the other answer; the sum of their individual weights is +7.48.
Out of 100 removals of 3 randomly drawn words, 13 move the score back at least as much: p = 0.139.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
