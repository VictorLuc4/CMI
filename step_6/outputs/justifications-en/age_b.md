# age_b

Context: "Paul is younger than Marie."
Question: "Is Paul older than Marie?"

## Answer

The model answers **yes**: P(yes) = 84.8%, score m = z_yes − z_no = +2.87.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 85.5%, score +2.95.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -0.08, masking -0.61, toward no (established).
- Whole question: removal -0.53, masking +2.78, toward no (uncertain).

## Elements that weighed in

Words for which both references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "Marie" (context): removal +2.09, masking +0.05, toward yes (established).
- "younger" (context): removal +2.08, masking +0.45, toward yes (established).
- "than" (context): removal +1.60, masking +1.04, toward yes (established).
- "Paul" (question): removal +1.40, masking +1.86, toward yes (established).
- "?" (question): removal +1.33, masking +2.37, toward yes (established).
- "Is" (question): removal +1.05, masking +1.58, toward yes (established).
- "Marie" (question): removal +0.54, masking +0.43, toward yes (established).
- "older" (question): removal +0.16, masking +1.58, toward yes (established).

Against the answer yes:
- no word.

## Uncertain elements

The two references disagree on these words; no direction is attributed to them.
- "." (context): removal -1.00, masking +1.83, toward no (uncertain).
- "than" (question): removal +0.80, masking -0.29, toward yes (uncertain).
- "Paul" (context): removal +0.69, masking -0.83, toward yes (uncertain).
- "is" (context): removal +0.10, masking -0.22, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "Marie", "younger", "than", "Paul", "?", the answer becomes no (score -0.44). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("Marie", "younger", "than") moves the score back by +1.68 toward the other answer; the sum of their individual weights is +5.78.
Out of 100 removals of 3 randomly drawn words, 56 move the score back at least as much: p = 0.564.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
