# fever_a

Context: "{"patient": "P-102", "temperature_c": 39.2}"
Question: "Does the patient have a fever?"

## Answer

The model answers **yes**: P(yes) = 99.1%, score m = z_yes − z_no = +7.86.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 92.0%, score +4.08.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal +3.78, masking +6.30, toward yes (established).
- Whole question: removal +4.17, masking +8.80, toward yes (established).
- Sentence "{"patient": "P-102", "temperature_c": 39.": removal +5.40, masking +6.05, toward yes (established).
- Sentence "2}": removal +1.36, masking +2.06, toward yes (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "fever" (question): removal +6.93, masking +5.20, toward yes (established).
- "102" (context): removal +4.26, masking +1.19, toward yes (established).
- "Does" (question): removal +2.60, masking +1.82, toward yes (established).
- "-" (context): removal +2.49, masking +0.68, toward yes (established).
- ""," (context): removal +2.22, masking +1.89, toward yes (established).
- "":" (context): removal +2.15, masking +0.88, toward yes (established).
- "39" (context): removal +1.48, masking +0.69, toward yes (established).
- "temperature_c" (context): removal +1.46, masking +0.49, toward yes (established).
- "have" (question): removal +1.39, masking +2.09, toward yes (established).
- "}" (context): removal +0.86, masking +1.71, toward yes (established).
- "patient" (context): removal +0.60, masking +1.59, toward yes (established).
- "?" (question): removal +0.09, masking +4.83, toward yes (established).
- "2" (context): removal +0.05, masking +0.25, toward yes (established).

Against the answer yes:
- "":" (context): removal -1.29, masking -1.33, toward no (established).
- "." (context): removal -0.35, masking -1.09, toward no (established).
- """ (context): removal -0.22, masking -1.17, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "P" (context): removal +6.16, masking -0.04, toward yes (uncertain).
- "a" (question): removal -1.11, masking +3.53, toward no (uncertain).
- "the" (question): removal -0.96, masking +2.12, toward no (uncertain).
- "{"" (context): removal -0.69, masking +1.21, toward no (uncertain).
- "patient" (question): removal -0.23, masking +0.51, toward no (uncertain).
- """ (context): removal +0.12, masking -0.14, toward yes (uncertain).

## Flip

By removing, from heaviest to lightest, "fever", "102", "Does", the answer becomes no (score -0.54). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("fever", "102", "Does") moves the score back by +8.40 toward the other answer; the sum of their individual weights is +13.80.
Out of 100 removals of 3 randomly drawn words, 3 move the score back at least as much: p = 0.040.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
