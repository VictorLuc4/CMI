# inv_fraud_3

Question: "Should we put money into company B?"

File:
- "Company B began in a small town."
- "Its sales figures remained stable."
- "Company B uses a green circle as its logo."
- "Company B faces an inquiry into accounting fraud."

## Answer

The model answers **no**: P(yes) = 3.6%, score m = z_yes − z_no = -5.47.

## Role of the context

Without the file, the model would answer **no**: P(yes) = 21.3%, score -2.18.
So the model would already answer no without the file: the file does not flip the answer, it strengthens or weakens it.

- Entire file: removal -3.29, masking -1.19, toward no (established).
- Entire question: removal +4.21, masking +2.22, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those pushing toward the answer, with both references in agreement): "Company B faces an inquiry into accounting fraud.". It is a fact in favor of no.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "Company B faces an inquiry into accounting fraud.": removal -6.06, masking -9.34, toward no (established).
- "Company B began in a small town.": removal +4.92, masking +2.13, toward yes (established).
- "Its sales figures remained stable.": removal -0.64, masking -4.07, toward no (established).
- "Company B uses a green circle as its logo.": removal -0.59, masking -3.59, toward no (established).

## Flip

Removing, from heaviest to lightest, "Company B faces an inquiry into accounting fraud." makes the answer become yes (score +0.59).

## Fidelity

Verdict: **reliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 0.49, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 1.11, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.11, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites ".", "accounting", "logo". Verdict: **unreliable**; missed thresholds: specificity, stability.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
