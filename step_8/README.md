# Step 8 — Sentence-level explanation on case files

## Objective

The step explains a decision by the **sentences** of its context rather than by its words, on case files of 4 sentences. It measures the fidelity of this explanation with the five tests of step 7, then compares it, on the same case files, with the word-level explanation of step 7 ([doc/PLAN.md, step 8](../doc/PLAN.md#étape-8--explication-par-phrase-sur-des-dossiers-fait)).

### Targeted exit criteria

1. On MPS, for the 36 decisions, the three exactness checks pass bit for bit, and the splitting finds the 4 sentences of the data.
2. Each decision has its two explanations, each with its five measures and a verdict.
3. The thresholds are those of the plan, read from `claims.py` and copied into the results.
4. Each unreliable justification begins with the warning and the list of missed thresholds.
5. The version 2 dataset has 4 domains of 3 groups of 3 paraphrases of 4 labeled sentences. Its version and fingerprint are recorded.
6. `replay.py` recovers all the measures bit for bit, from the manifest alone.
7. Each number in a justification is found in the measures of its decision.
8. Predictions P1 to P4 are evaluated by script. The scripts run end to end, and `report.py` fails if a result is missing.

## Replay

From the root, in this order:

```bash
uv run step_8/verify.py    # 8.1 exactitude et découpage, environ 15 s  -> outputs/verify.json
uv run step_8/measure.py   # 8.2 deux explications, environ 12 min       -> outputs/manifest.json, measures.json
uv run step_8/replay.py    # 8.3 rejeu, environ 12 min                   -> outputs/replay.json
uv run step_8/report.py    # 8.4 verdicts et justifications              -> outputs/justifications/, report.md, report.json
```

Environment: LiquidAI/d1-omni-600M at revision `02b55d7076f15129e59ab3f94783f32c4b088674`, MPS, float32 (details in `outputs/manifest.json`).

## The method, in brief

- **Reference dataset version 2** (`cases.py`), with fingerprint `5d995e873179453f…`, written before any measurement. It has 12 case files × 3 paraphrases = 36 decisions, in 4 domains:
  - investment: strong growth, fraud, losses;
  - loan: good file, missed payments, over-indebtedness;
  - medical: fever, allergy, fitness for a marathon;
  - logistics: order shipped, delivery delayed, out of stock.

  Each case file has 2 useful facts and 2 unrelated facts. Each sentence carries the label of its fact and the role of that fact: for yes, against yes, or neutral. The paraphrases reword each fact and change the order of the sentences.
- **Sentence-level explanation** (`explain_sentences.py`).
  - Each sentence has a weight by removal and by masking, with the same rules as in step 6.
  - The **cited sentence** is the heaviest established sentence that pushes toward the answer.
- **Measures and thresholds of the sentence-level explanation**:

  | Measure | Definition | Threshold |
  |---|---|---|
  | Sufficiency | \(s \cdot m(\text{case file reduced to the cited sentence}) / \lvert m \rvert\), question kept | \(> 0\) |
  | Necessity | \(s \cdot (m - m(\text{without the cited sentence})) / \lvert m \rvert\) | \(\ge 0.5\) |
  | Specificity (margin) | drop caused by the best other sentence / drop caused by the cited sentence | \(\le 0.5\) |
  | Stability | share of paraphrases with the same answer that cite the same fact | \(\ge 0.5\) |
  | Prediction | replacing the cited sentence with 10 sentences from other case files makes the score drop on average | 1 (correct) |

- **Word-level explanation**: the one from step 7, copied without change (`explain_words.py`), with its thresholds.

## Results

All figures come from `outputs/report.md` and `outputs/report.json`, produced by `report.py`, on the 36 decisions.

### Exactness and replay

| Check | Result | Script |
|---|---|---|
| Copied loop = API, bit for bit | 36/36 | `verify.py` |
| Unmodified sequence = same score | 36/36 | `verify.py` |
| Removal of the case file = API without context | 36/36 | `verify.py` |
| Splitting = the 4 sentences of the data | 36/36 | `verify.py` |
| Replay of the sentence-level explanation, bit for bit | 36/36 | `replay.py` |
| Replay of the word-level explanation, bit for bit | 36/36 | `replay.py` |
| Recomputed pools = manifest pools | yes | `replay.py` |

### Verdicts: sentence versus word

| | Sentence-level explanation | Word-level explanation |
|---|---|---|
| **Reliable** | **11/36** | 5/36 |
| Sufficiency failures | 11 (of which 3 not measurable) | 16 |
| Necessity failures | 12 (of which 3 not measurable) | 2 |
| Specificity failures | 15 (of which 3 not measurable) | 17 |
| Stability failures | 20 (of which 10 not measurable) | 21 (of which 8 not measurable) |
| Prediction failures | 7 (of which 3 not measurable) | 2 |
| Median sufficiency | 0.793 | 0.113 |
| Median necessity | 0.907 | 1.572 |

Reliable per domain, sentence then word:

| Domain | By sentence | By word |
|---|---|---|
| investment | 3 | 0 |
| loan | 0 | 1 |
| medical | 3 | 2 |
| logistics | 5 | 2 |

The 11 reliable sentence-level explanations are: `inv_strong_2`, `inv_fraud_2`, `inv_fraud_3`, `med_fit_1` to `_3`, `log_shipped_1`, `log_shipped_3`, `log_delay_1`, `log_stock_1` and `log_stock_3`.

- **Three decisions have no cited sentence** (`loan_debt_1`, `med_fever_1`, `log_delay_3`). No sentence is established in the direction of the answer. Their five measures are therefore not measurable, which explains the 3 not measurable shared by four rows of the table.
- **Stability is often not measurable** (10 cases). These are mostly the isolated paraphrases of a split group: no other paraphrase gives the same answer.

### What the model uses in a case file

- The cited sentence was found in 33 decisions. It is a **for** fact in 10 cases, an **against** fact in 14 and a **neutral** one in 9.
- When it is not neutral, its role goes in the direction of the model's answer in **21 cases out of 24**. An against fact then pushes toward no, and a for fact toward yes. The 3 exceptions:
  - `loan_debt_3`: the debt pushes toward yes;
  - `med_fever_2`: the chills push toward no;
  - `log_stock_2`: the restock in three weeks pushes toward yes.
- **Unrelated sentences carry weight.** 45 neutral sentences out of 72 have an established weight. The median of \(|w_R|\) is 1.63 for neutral sentences, against 2.31 for for facts and 2.42 for against facts. A neutral sentence is the cited sentence in 9 decisions, mostly in investment and loan:
  - "The boss of company A is a keen sailor.";
  - "The applicant has two cats.";
  - "The applicant rides a red bicycle.".
- **Prediction by replacement.** Replacing the cited sentence with sentences from other case files makes the score drop in 29 cases out of 33, against 56 out of 111 for the other sentences.

### The model's answers

- The model gives the expected answer in 27 decisions out of 36:

  | Domain | Expected answers |
  |---|---|
  | investment | 5/9 |
  | loan | 6/9 |
  | medical | 8/9 |
  | logistics | 8/9 |

- The case file flips the answer relative to the question asked without context in 19 decisions.
- **Only 5 case files out of 12 receive the same answer in their three paraphrases.** Rewording the case file often changes the decision:
  - `inv_strong`, a debt-free company whose revenue doubles, receives yes, no, no;
  - `loan_good`, a stable job and no missed payments, receives yes, no, no.

  This is an instability of the **model**, before being an instability of the explanation.

### A case read in detail

`inv_strong_3` (`outputs/justifications/inv_strong_3.md`): the model answers no, with P(oui) (the probability of yes) = 23.8%.

- Three sentences, taken one by one, push toward yes: the doubled sales (+3.34, uncertain), the blue offices (+2.90) and the absence of debt (+2.19). The whole case file, however, pushes toward no (−6.81 by removal).
- The cited sentence is "The boss of company A is a keen sailor." (−0.41), and removing it does not change the answer.

The decision therefore does not decompose sentence by sentence. The explanation fails necessity and is flagged as unreliable. This finding comes from a single case read; it agrees with the non-additivity measured in steps 6 and 7.

### Predictions (written before any measurement)

| | Statement | Result | Verdict |
|---|---|---|---|
| P1 | The sentence-level explanation is reliable more often than the word-level explanation | 11 against 5 out of 36 | confirmed |
| P2 | The cited sentence is not neutral in more than half of the decisions | 24/36 | confirmed |
| P3 | Mean stability of the sentence-level explanation > 0.5 | 0.538 (26 explanations) | confirmed, narrowly |
| P4 | Non-neutral cited sentence: its role goes in the direction of the answer | 21/24 | confirmed |

### Exit criteria

| # | Criterion | Status | Evidence |
|---|---|---|---|
| 1 | Exactness and splitting | met | `verify.json`: 36/36 for the four checks |
| 2 | Two explanations, five measures, verdict | met | `report.json`, keys `sentence_verdict` and `word_verdict`; each non-measurable measure carries its reason |
| 3 | Thresholds of the plan | met | `claims.THRESHOLDS` and `claims.SENTENCE_THRESHOLDS`, identical to the manifest |
| 4 | Unreliable ones flagged | met | the 25 unreliable justifications begin with the warning |
| 5 | Versioned dataset | met | 4 domains × 3 groups × 3 paraphrases × 4 sentences, version "2" and fingerprint checked |
| 6 | Bit-for-bit replay | met | `replay.json`: 36/36 for each method; no replay module imports `cases.py` |
| 7 | Numbers found | met | no number not found |
| 8 | Predictions and scripts | met | P1 to P4 in `report.json`; a single `from_pretrained`, no generation |

## Surprises and deviations

- **The specificity margin can be negative.** When all the other sentences push against the answer, the best alternative has a negative drop: the margin goes below zero and the threshold is passed. This is consistent with the definition, since no other sentence does better than the cited sentence, but a negative value is hard to read. It is explained in `noob-en.md`.
- **Very large ratios when \(|m|\) is small.** For example, `med_fever_2`, with P(oui) = 0.495, has a sufficiency of −132.6 and a necessity of 160.9. These measures divide by \(|m|\): when the model hesitates, they explode. The verdict remains correct (unreliable), but the value has no intuitive meaning.
- **A French grammar mistake corrected after the first run.** "Retirer les 1 phrases" ("Remove the 1 sentences") became "Retirer la seule phrase" ("Remove the only sentence"). No number and no verdict changed.
- **The version 2 dataset was written in one go.** The roles "pour" (for), "contre" (against) and "neutre" (neutral) are my judgment. Another annotator might judge, for example, that a "regular salary" is neutral when facing a tripled debt.

## Accepted shortcuts

- **A single cited sentence.** When two facts support the answer, removing one is not always enough, and necessity fails (12 cases). This is honest: the justification "because of this sentence" would be incomplete. Citing the smallest set of sentences that flips the answer would be another method, to be fixed before measuring it.
- **Stability by fact label.** It relies on the annotation of the data. It is therefore only valid on an annotated dataset, not on an arbitrary case file.
- **The replay is only guaranteed on MPS.**

## Open questions

- Why do unrelated facts carry so much weight, especially in investment and loan? One lead: the length and form of the case file matter to the model as much as its content. Nothing has tested this.
- Would an explanation by "smallest set of sentences that flips the answer" be reliable more often?
- Can the instability of the answers to paraphrases (7 split case files out of 12) be measured without annotation, as a confidence signal to display with the decision?

## What this implies for what follows

- **For a case file of several sentences, the sentence-level explanation is the better of the two**: reliable in 11 cases out of 36, against 5 for the word-level explanation. When it cites a useful fact, it is almost always in the right direction (21 cases out of 24). It can serve as the default justification, with its reliability verdict.
- **The framework now knows how to say when not to believe an explanation**: 25 justifications out of 36 are flagged as unreliable, with the reason. The cases where the model relies on an unrelated sentence are among them.
- **The model is the first limiting factor.** Rewording a case file changes its answer in 7 groups out of 12, and it is wrong on 4 investment decisions out of 9. A faithful justification of an unstable decision remains a justification of an unstable decision.
- **For tier 2**, multiple-choice questions and grades, the method to transpose is the sentence-level explanation, with its five measures and its thresholds. Linking to internal components (DoD §2) remains open for tier 1.
