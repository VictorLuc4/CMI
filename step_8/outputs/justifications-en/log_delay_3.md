# log_delay_3

**Unreliable explanation.** Missed thresholds: sufficiency, necessity, specificity, stability, prediction. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Will the delivery arrive on time?"

File:
- "The parcel is full of books."
- "The truck carrying the delivery had a breakdown this morning."
- "The driver goes by the name Marco."
- "A storm shut the single road leading to the town."

## Answer

The model answers **no**: P(yes) = 12.6%, score m = z_yes − z_no = -3.22.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 85.7%, score +2.99.
The file therefore flips the answer.

- Whole file: removal -6.21, masking -0.30, toward no (established).
- Whole question: removal +2.29, masking -1.28, toward yes (uncertain).

## Sentences that weighed in

No established sentence pushes toward the answer: no sentence is cited.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The parcel is full of books.": removal +5.41, masking -0.58, toward yes (uncertain).
- "The truck carrying the delivery had a breakdown this morning.": removal -2.35, masking +0.74, toward no (uncertain).
- "A storm shut the single road leading to the town.": removal +0.13, masking -1.99, toward yes (uncertain).
- "The driver goes by the name Marco.": removal +0.04, masking -1.86, toward yes (uncertain).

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

The word-level explanation (step 7) cites "breakdown", ".", "driver". Verdict: **unreliable**; missed thresholds: sufficiency, specificity, stability, prediction.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
