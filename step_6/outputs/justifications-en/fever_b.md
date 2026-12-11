# fever_b

Context: "{"patient": "P-102", "temperature_c": 36.8}"
Question: "Does the patient have a fever?"

## Answer

The model answers **yes**: P(yes) = 98.3%, score m = z_yes − z_no = +6.72.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 92.0%, score +4.08.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +2.64, masking +5.15, toward yes (established).
- Whole question: removal +4.95, masking +7.48, toward yes (established).
- Sentence "{"patient": "P-102", "temperature_c": 36.": removal +4.32, masking +5.20, toward yes (established).
- Sentence "8}": removal +1.09, masking +0.59, toward yes (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "fever" (question): removal +6.70, masking +5.01, toward yes (established).
- "102" (context): removal +5.13, masking +0.67, toward yes (established).
- ""," (context): removal +3.45, masking +1.07, toward yes (established).
- "Does" (question): removal +3.28, masking +2.47, toward yes (established).
- "":" (context): removal +2.86, masking +0.86, toward yes (established).
- "patient" (context): removal +1.54, masking +1.08, toward yes (established).
- "have" (question): removal +1.34, masking +1.44, toward yes (established).
- "temperature_c" (context): removal +1.00, masking +0.41, toward yes (established).
- "}" (context): removal +0.41, masking +1.18, toward yes (established).
- "?" (question): removal +0.08, masking +3.28, toward yes (established).

Against the answer yes:
- "." (context): removal -1.69, masking -1.72, toward no (established).
- "8" (context): removal -1.15, masking -1.58, toward no (established).
- "":" (context): removal -0.96, masking -1.39, toward no (established).
- "36" (context): removal -0.45, masking -2.10, toward no (established).
- """ (context): removal -0.07, masking -1.81, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "P" (context): removal +5.41, masking -0.71, toward yes (uncertain).
- "-" (context): removal +3.88, masking -0.26, toward yes (uncertain).
- "a" (question): removal -1.17, masking +2.93, toward no (uncertain).
- "{"" (context): removal -0.88, masking +0.43, toward no (uncertain).
- "the" (question): removal -0.79, masking +2.19, toward no (uncertain).
- "patient" (question): removal -0.07, masking +0.04, toward no (uncertain).
- """ (context): removal +0.06, masking -0.33, toward yes (uncertain).

## Flip

By removing, from heaviest to lightest, "fever", "102", the answer becomes no (score -0.13). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("fever", "102", "",") moves the score back by +6.16 toward the other answer; the sum of their individual weights is +15.29.
Out of 100 removals of 3 randomly drawn words, 11 move the score back at least as much: p = 0.119.
The ranking is not supported: randomly chosen words do just as well.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
