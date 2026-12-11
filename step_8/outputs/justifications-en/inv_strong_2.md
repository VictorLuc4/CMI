# inv_strong_2

Question: "Is company A a good investment?"

File:
- "The headquarters of company A are blue."
- "This year, the revenue of company A grew twofold."
- "Its chief executive enjoys sailing on weekends."
- "Company A owes nothing to any lender."

## Answer

The model answers **no**: P(yes) = 40.8%, score m = z_yes − z_no = -0.62.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 81.8%, score +2.50.
So the file flips the answer.

- Entire file: removal -3.12, masking +0.96, toward no (uncertain).
- Entire question: removal +6.23, masking +6.26, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those pushing toward the answer, with both references in agreement): "Its chief executive enjoys sailing on weekends.". It is a fact unrelated to the question.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "This year, the revenue of company A grew twofold.": removal +2.77, masking +0.82, toward yes (established).
- "Its chief executive enjoys sailing on weekends.": removal -1.66, masking -1.27, toward no (established).
- "The headquarters of company A are blue.": removal -0.31, masking -0.94, toward no (established).
- "Company A owes nothing to any lender.": removal +0.05, masking -0.36, toward yes (uncertain).

## Flip

Removing, from heaviest to lightest, "Its chief executive enjoys sailing on weekends." makes the answer become yes (score +1.04).

## Fidelity

Verdict: **reliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 5.70, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 2.67, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.19, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "weekends", ".", ".". Verdict: **unreliable**; missed thresholds: sufficiency, specificity.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
