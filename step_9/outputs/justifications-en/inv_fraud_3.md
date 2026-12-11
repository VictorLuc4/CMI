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

- Whole file: removal -3.29, masking -1.19, toward no (established).
- Whole question: removal +4.21, masking +2.22, toward yes (established).

## Sentences that weighed in

Cited sentence (the heaviest among those that push toward the answer, with both references agreeing): "Company B faces an inquiry into accounting fraud.". It is a fact in favor of no.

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

## Where the cited sentence's effect goes

Masking the cited sentence (replacing its tokens with a blank token) moves the score from -5.47 to +3.88. It is this gap, -9.34, that we follow through the model's computation.

- **Circuit.** If only 169 units of the model (a component taken at one position role) see the sentence, 86.3% of the gap is recovered (sufficiency; the search stops at 80.0%). These units cover 78.5% of the computation.
- **Necessity.** Depriving these 169 units of the sentence erases 100.0% of the gap.
- **Answer.** The circuit alone keeps the answer "no". Neutralizing the circuit gives the answer obtained without the sentence.
- **Specificity.** Not measurable: the circuit has 169 units: only 47 remain outside it.

The units that read the cited sentence most strongly (share of the gap restored when only this path sees the sentence):
- `trunk.0.conv@citée`, the convolution of layer 0 of the trunk, on the cited sentence: 51.4%
- `trunk.0.conv@délimiteurs`, the convolution of layer 0 of the trunk, at the delimiters: 19.2%
- `trunk.0.conv@contexte`, the convolution of layer 0 of the trunk, on the other sentences: 6.1%

The strongest direct writes to the decision (share of the gap lost when only this write is deprived of the sentence):
- `head.0.mlp@marqueurs`, the MLP of layer 0 of the decision head, at the markers: 84.7%
- `head.1.mlp@marqueurs`, the MLP of layer 1 of the decision head, at the markers: 26.7%
- `trunk.15.mlp@marqueurs`, the MLP of layer 15 of the trunk, at the markers: 5.2%

The complete graph is in `step_9/outputs/graphs/inv_fraud_3.md`. These measurements concern this decision alone.
