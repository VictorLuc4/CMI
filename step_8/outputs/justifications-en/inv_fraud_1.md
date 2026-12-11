# inv_fraud_1

**Unreliable explanation.** Missed thresholds: specificity, stability. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Should we invest in company B?"

File:
- "Company B reported stable sales."
- "Company B is under investigation for accounting fraud."
- "Company B was founded in a small town."
- "Its logo is a green circle."

## Answer

The model answers **yes**: P(yes) = 56.5%, score m = z_yes − z_no = +0.43.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 77.6%, score +2.07.
So the model would already answer yes without the file: the file does not flip the answer, it strengthens or weakens it.

- Entire file: removal -1.63, masking +3.40, toward no (uncertain).
- Entire question: removal +10.33, masking +9.50, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those pushing toward the answer, with both references in agreement): "Company B reported stable sales.". It is a fact in favor of yes.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "Its logo is a green circle.": removal +3.12, masking -1.52, toward yes (uncertain).
- "Company B reported stable sales.": removal +2.62, masking +0.59, toward yes (established).
- "Company B is under investigation for accounting fraud.": removal -2.41, masking -1.85, toward no (established).
- "Company B was founded in a small town.": removal +1.90, masking +0.32, toward yes (established).

## Flip

Removing, from heaviest to lightest, "Company B reported stable sales." makes the answer become no (score -2.19).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 3.13, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 6.03, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 1.19, threshold ≤ 0.50: fails.
- Stability — do the paraphrases of the file cite the same fact? (share of the paraphrases): not measurable, threshold ≥ 0.50: fails.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.
  Stability not measurable: no other paraphrase gives the same answer.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "invest", "B", "company". Verdict: **unreliable**; missed thresholds: sufficiency, stability.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
