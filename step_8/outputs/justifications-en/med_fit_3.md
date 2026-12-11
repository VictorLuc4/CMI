# med_fit_3

Question: "Is the patient fit to run a marathon?"

File:
- "The patient has a sibling who lives in Spain."
- "The patient starts each day with tea."
- "The heart of the patient tested completely normal."
- "For five years, the patient has trained for marathons."

## Answer

The model answers **yes**: P(yes) = 93.5%, score m = z_yes − z_no = +4.44.

## Role of the context

Without the file, the model would answer **yes**: P(yes) = 92.9%, score +4.29.
The model would therefore already answer yes without the file: the file does not flip the answer, it strengthens or weakens it.

- Whole file: removal +0.14, masking +5.78, toward yes (established).
- Whole question: removal +6.61, masking +8.58, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those that push toward the answer, with both references agreeing): "For five years, the patient has trained for marathons.". It is a fact in favor of yes.

All sentences, from heaviest to lightest (weight by removal). A positive weight pushed toward yes, a negative weight toward no.
- "For five years, the patient has trained for marathons.": removal +7.42, masking +9.63, toward yes (established).
- "The patient has a sibling who lives in Spain.": removal -2.46, masking +1.01, toward no (uncertain).
- "The patient starts each day with tea.": removal +1.09, masking +1.38, toward yes (established).
- "The heart of the patient tested completely normal.": removal -0.33, masking +0.20, toward no (uncertain).

## Flip

By removing, from heaviest to lightest, "For five years, the patient has trained for marathons.", the answer becomes no (score -2.98).

## Fidelity

Verdict: **reliable** (an explanation is reliable if it passes all five thresholds).

- Sufficiency — does the file reduced to the cited sentence give back the same answer? (share of the score recovered): 1.65, threshold > 0.00: passes.
- Necessity — does removing the cited sentence erase the score? (share of the score erased): 1.67, threshold ≥ 0.50: passes.
- Specificity — does the best other sentence weigh much less? (its drop relative to that of the cited sentence): 0.15, threshold ≤ 0.50: passes.
- Stability — do the paraphrases of the file cite the same fact? (share of paraphrases): 1.00, threshold ≥ 0.50: passes.
- Prediction — does replacing the cited sentence with an unrelated sentence move away from the answer? (1 yes, 0 no): 1.00, threshold ≥ 0.67: passes.

## Comparison with the word-level explanation

The word-level explanation (step 7) cites "fit", "marathons", "?". Verdict: **unreliable**; missed thresholds: sufficiency.

## Limitation

These weights describe the model's computation on this file: what moved its score. They do not say whether the answer is correct, nor whether the reasoning would be valid for a human.
