# med_fever_2

**Unreliable explanation.** Missed thresholds: sufficiency, stability. The cited sentence is the one that moved the model's score the most, but it is not established as the cause of its answer.

Question: "Is the patient running a fever?"

File:
- "The patient is sweating and has the chills."
- "A taxi brought the patient here."
- "A thermometer shows 40 degrees Celsius for the patient."
- "The coat of the patient is blue."

## Answer

The model answers **no**: P(yes) = 49.5%, score m = z_yes − z_no = -0.03.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 56.3%, score +0.42.
The file therefore flips the answer.

- Whole file: removal -0.45, masking +0.12, toward no (uncertain).
- Whole question: removal +9.34, masking +0.79, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those that push toward the answer, with both references agreeing): "The patient is sweating and has the chills.". It is a fact in favor of yes.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "The patient is sweating and has the chills.": removal -5.13, masking -4.13, toward no (established).
- "A thermometer shows 40 degrees Celsius for the patient.": removal -2.33, masking -0.84, toward no (established).
- "The coat of the patient is blue.": removal -1.20, masking +0.13, toward no (uncertain).
- "A taxi brought the patient here.": removal -1.01, masking -1.74, toward no (established).

## Flip

By removing, from heaviest to lightest, "The patient is sweating and has the chills.", the answer becomes yes (score +5.10).

## Fidelity

Verdict: **unreliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): -132.64, threshold > 0.00: fails.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 160.87, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.45, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of paraphrases): not measurable, threshold ≥ 0.50: fails.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.
  Stability not measurable: no other paraphrase gives the same answer.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "chills", "a", "has". Verdict: **unreliable**; missed thresholds: sufficiency, specificity, stability.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
