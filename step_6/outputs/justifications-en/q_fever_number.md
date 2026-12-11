# q_fever_number

Context: "The patient's temperature is 40 degrees Celsius. The patient is 50 years old."
Question: "Does the patient have a fever?"

## Answer

The model answers **yes**: P(yes) = 91.4%, score m = z_yes − z_no = +3.94.

## Role of the context

Without context, the model would answer **yes**: P(yes) = 92.0%, score +4.08.
The model would therefore already answer yes without the context: the context does not flip the answer, it strengthens or weakens it.

- Whole context: removal -0.14, masking +2.37, toward no (uncertain).
- Whole question: removal +6.09, masking +5.34, toward yes (established).
- Sentence "The patient's temperature is 40 degrees Celsius.": removal +7.45, masking +4.40, toward yes (established).
- Sentence "The patient is 50 years old.": removal -0.17, masking -0.55, toward no (established).

## Elements that weighed in

Words for which the two references give the same direction, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.

For the answer yes:
- "fever" (question): removal +8.72, masking +8.16, toward yes (established).
- "is" (context): removal +1.94, masking +1.65, toward yes (established).
- "patient's" (context): removal +1.28, masking +0.93, toward yes (established).
- "is" (context): removal +1.11, masking +0.07, toward yes (established).
- "old" (context): removal +0.84, masking +0.28, toward yes (established).
- "patient" (question): removal +0.82, masking +0.50, toward yes (established).
- "have" (question): removal +0.79, masking +0.72, toward yes (established).
- "Does" (question): removal +0.61, masking +0.81, toward yes (established).
- "the" (question): removal +0.49, masking +1.20, toward yes (established).

Against the answer yes:
- "a" (question): removal -2.40, masking -0.30, toward no (established).
- "50" (context): removal -1.69, masking -2.82, toward no (established).
- "40" (context): removal -1.25, masking -2.37, toward no (established).
- "The" (context): removal -0.07, masking -0.07, toward no (established).

## Uncertain elements

The two references disagree on these words; no direction is assigned to them.
- "." (context): removal +1.29, masking -0.02, toward yes (uncertain).
- "?" (question): removal -1.03, masking +2.10, toward no (uncertain).
- "degrees" (context): removal +0.77, masking -3.06, toward yes (uncertain).
- "years" (context): removal +0.50, masking -1.43, toward yes (uncertain).
- "Celsius" (context): removal +0.48, masking -0.29, toward yes (uncertain).
- "." (context): removal +0.32, masking -0.07, toward yes (uncertain).
- "temperature" (context): removal +0.19, masking -2.72, toward yes (uncertain).
- "The" (context): removal +0.10, masking -0.20, toward yes (uncertain).
- "patient" (context): removal +0.03, masking -0.71, toward yes (uncertain).

## Flip

By removing, from heaviest to lightest, "fever", the answer becomes no (score -4.78). This is not necessarily the smallest set of words that flips the answer.

## Ranking check

Removing the 3 heaviest words together ("fever", "is", "patient's") moves the score back by +8.48 toward the other answer; the sum of their individual weights is +11.93.
Out of 100 removals of 3 randomly drawn words, 3 move the score back at least as much: p = 0.040.
The ranking is supported: the designated words weigh more than arbitrary words.

## Limitation

These weights describe the model's computation on this input: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
