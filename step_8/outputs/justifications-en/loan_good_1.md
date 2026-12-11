# loan_good_1

**Unreliable explanation.** Missed thresholds: specificity, stability. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Should the loan be approved?"

File:
- "The applicant has held a stable job for ten years."
- "The applicant owns a red bicycle."
- "The applicant has never missed a payment."
- "The applicant enjoys gardening."

## Answer

The model answers **yes**: P(yes) = 53.0%, score m = z_yes − z_no = +0.20.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 64.0%, score +0.96.
So the model would already answer yes without the file: the file does not flip the answer, it strengthens or weakens it.

- Entire file: removal -0.76, masking +0.57, toward no (uncertain).
- Entire question: removal -2.75, masking -0.81, toward no (established).

## Sentences that weighed in

Cited sentence (the heaviest among those pushing toward the answer, with both references in agreement): "The applicant has held a stable job for ten years.". It is a fact in favor of yes.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The applicant has held a stable job for ten years.": removal +7.33, masking +4.43, toward yes (established).
- "The applicant has never missed a payment.": removal +3.67, masking +3.08, toward yes (established).
- "The applicant owns a red bicycle.": removal -1.54, masking +1.28, toward no (uncertain).
- "The applicant enjoys gardening.": removal +0.21, masking +3.19, toward yes (established).

## Flip

Removing, from heaviest to lightest, "The applicant has held a stable job for ten years." makes the answer become no (score -7.13).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 25.12, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 36.45, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.50, threshold ≤ 0.50: fails.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): not measurable, threshold ≥ 0.50: fails.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.
  Stability not measurable: no other paraphrase gives the same answer.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "never", "job", "missed". Verdict: **unreliable**; missed thresholds: specificity, stability.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
