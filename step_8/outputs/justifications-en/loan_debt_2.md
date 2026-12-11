# loan_debt_2

**Unreliable explanation.** Missed thresholds: sufficiency, stability, prediction. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Should we approve the loan?"

File:
- "The existing debts of the applicant are triple their annual income."
- "The birthday of the applicant is in April."
- "The applicant receives a regular salary."
- "The applicant is a piano player."

## Answer

The model answers **no**: P(yes) = 26.0%, score m = z_yes − z_no = -1.74.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 76.6%, score +1.97.
So the file flips the answer.

- Entire file: removal -3.71, masking -1.47, toward no (established).
- Entire question: removal -1.48, masking -1.35, toward no (established).

## Sentences that weighed in

Cited sentence (the heaviest among those pushing toward the answer, with both references in agreement): "The birthday of the applicant is in April.". It is a fact unrelated to the question.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The existing debts of the applicant are triple their annual income.": removal +3.97, masking +2.81, toward yes (established).
- "The birthday of the applicant is in April.": removal -2.81, masking -2.56, toward no (established).
- "The applicant receives a regular salary.": removal +2.64, masking +6.24, toward yes (established).
- "The applicant is a piano player.": removal -1.32, masking +1.06, toward no (uncertain).

## Flip

Removing, from heaviest to lightest, "The birthday of the applicant is in April." makes the answer become yes (score +1.07).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): -0.19, threshold > 0.00: fails.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 1.62, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.47, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): 0.00, threshold ≥ 0.50: fails.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 0.00, threshold ≥ 0.67: fails.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "April", "The", "birthday". Verdict: **unreliable**; missed thresholds: sufficiency, specificity, stability.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
