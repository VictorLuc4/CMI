# loan_debt_1

**Unreliable explanation.** Missed thresholds: sufficiency, necessity, specificity, stability, prediction. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Should the loan be approved?"

File:
- "The applicant earns a steady salary."
- "The applicant already owes three times their yearly income."
- "The applicant plays the piano."
- "The applicant was born in April."

## Answer

The model answers **no**: P(yes) = 19.7%, score m = z_yes − z_no = -2.35.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 64.0%, score +0.96.
So the file flips the answer.

- Entire file: removal -3.30, masking -1.95, toward no (established).
- Entire question: removal +3.49, masking +1.38, toward yes (established).

## Sentences that weighed in

No established sentence pushes toward the answer: no sentence is cited.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The applicant already owes three times their yearly income.": removal +7.54, masking +1.64, toward yes (established).
- "The applicant was born in April.": removal +7.05, masking +2.05, toward yes (established).
- "The applicant earns a steady salary.": removal +4.57, masking -1.23, toward yes (uncertain).
- "The applicant plays the piano.": removal -1.83, masking +0.28, toward no (uncertain).

## Flip

No established sentence supports the answer: the flip search has nothing to remove.

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): not measurable, threshold > 0.00: fails.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): not measurable, threshold ≥ 0.50: fails.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): not measurable, threshold ≤ 0.50: fails.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): not measurable, threshold ≥ 0.50: fails.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): not measurable, threshold ≥ 0.67: fails.
  Stability not measurable: no cited sentence.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "earns", "plays", "applicant". Verdict: **unreliable**; missed thresholds: necessity, specificity, stability.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
