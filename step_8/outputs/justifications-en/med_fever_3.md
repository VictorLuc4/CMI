# med_fever_3

**Unreliable explanation.** Missed thresholds: necessity, stability. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Does the patient have a fever?"

File:
- "The patient came in a blue coat."
- "The patient shivers and sweats."
- "The patient took a taxi to the clinic."
- "The body temperature of the patient reached 40 degrees Celsius."

## Answer

The model answers **yes**: P(yes) = 92.9%, score m = z_yes − z_no = +4.29.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 92.0%, score +4.08.
The model would therefore already answer yes without the file: the file does not flip the answer, it strengthens or weakens it.

- Whole file: removal +0.21, masking +2.80, toward yes (established).
- Whole question: removal +4.12, masking +5.42, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those that push toward the answer, with both references agreeing): "The body temperature of the patient reached 40 degrees Celsius.". It is a fact in favor of yes.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The patient shivers and sweats.": removal -1.89, masking -0.52, toward no (established).
- "The body temperature of the patient reached 40 degrees Celsius.": removal +0.76, masking +1.63, toward yes (established).
- "The patient came in a blue coat.": removal -0.55, masking +1.54, toward no (uncertain).
- "The patient took a taxi to the clinic.": removal -7.1e-03, masking +0.83, toward no (uncertain).

## Flip

Removing the 1 sentences that support the answer ("The body temperature of the patient reached 40 degrees Celsius.") does not change it (final score +3.53).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 1.01, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 0.18, threshold ≥ 0.50: fails.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): -0.01, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of paraphrases): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "fever", "reached", "Does". Verdict: **unreliable**; missed thresholds: sufficiency.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
