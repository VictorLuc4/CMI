# loan_debt_3

**Unreliable explanation.** Missed thresholds: sufficiency, specificity, stability. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Should the bank grant the loan?"

File:
- "The applicant knows how to play the piano."
- "The applicant was born in the month of April."
- "The applicant owes three years of income to other lenders."
- "The applicant is paid a stable wage."

## Answer

The model answers **yes**: P(yes) = 61.6%, score m = z_yes − z_no = +0.79.

## Role of the context

Without the file, the model would answer **no**: P(yes) = 35.1%, score -1.02.
So the file flips the answer.

- Entire file: removal +1.81, masking -0.11, toward yes (uncertain).
- Entire question: removal +1.57, masking +1.60, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those pushing toward the answer, with both references in agreement): "The applicant owes three years of income to other lenders.". It is a fact in favor of no.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The applicant owes three years of income to other lenders.": removal +6.73, masking +6.32, toward yes (established).
- "The applicant is paid a stable wage.": removal +6.68, masking +3.57, toward yes (established).
- "The applicant was born in the month of April.": removal +2.89, masking +5.87, toward yes (established).
- "The applicant knows how to play the piano.": removal +1.58, masking +2.42, toward yes (established).

## Flip

Removing, from heaviest to lightest, "The applicant owes three years of income to other lenders." makes the answer become no (score -5.94).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): -8.39, threshold > 0.00: fails.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 8.52, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.99, threshold ≤ 0.50: fails.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): not measurable, threshold ≥ 0.50: fails.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.
  Stability not measurable: no other paraphrase gives the same answer.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "wage", "knows", "piano". Verdict: **unreliable**; missed thresholds: sufficiency, specificity, stability.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
