# med_fever_1

**Unreliable explanation.** Missed thresholds: sufficiency, necessity, specificity, stability, prediction. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Does the patient have a fever?"

File:
- "The patient arrived by taxi."
- "The temperature of the patient is 40 degrees Celsius."
- "The patient is wearing a blue coat."
- "The patient is shivering and sweating."

## Answer

The model answers **yes**: P(yes) = 71.0%, score m = z_yes − z_no = +1.49.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 92.0%, score +4.08.
The model would therefore already answer yes without the file: the file does not flip the answer, it strengthens or weakens it.

- Whole file: removal -2.59, masking +0.13, toward no (uncertain).
- Whole question: removal +3.33, masking +2.11, toward yes (established).

## Sentences that weighed in

No established sentence pushes toward the answer: no sentence is cited.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The temperature of the patient is 40 degrees Celsius.": removal -4.04, masking -4.19, toward no (established).
- "The patient is wearing a blue coat.": removal -2.62, masking -1.75, toward no (established).
- "The patient arrived by taxi.": removal +1.61, masking -0.48, toward yes (uncertain).
- "The patient is shivering and sweating.": removal -0.49, masking +0.07, toward no (uncertain).

## Flip

No established sentence supports the answer: the flip search has nothing to remove.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): not measurable, threshold > 0.00: fails.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): not measurable, threshold ≥ 0.50: fails.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): not measurable, threshold ≤ 0.50: fails.
- Stability — do the paraphrases of the file cite the same fact? (share of paraphrases): not measurable, threshold ≥ 0.50: fails.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): not measurable, threshold ≥ 0.67: fails.
  Stability not measurable: no cited sentence.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "fever", "Does", "The". Verdict: **unreliable**; missed thresholds: sufficiency.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
