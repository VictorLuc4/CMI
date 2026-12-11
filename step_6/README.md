# Step 6 — Explaining a single decision

## Objective

For a yes/no question and its context, with no other text provided, say which elements of the input weighed on the answer, in which direction and by how much. Each weight is a measured intervention. The justification is written by a script, in French, from these measurements ([doc/PLAN.md, step 6](../doc/PLAN.md#étape-6--expliquer-une-décision-seule-fait)).

This step replaces the former sketch "Fidelity and evaluation", which has become step 7. Since step 2, the project had only explained the difference between two almost identical handwritten texts. Yet `GOAL.md` asks for a justification for a given decision.

### Targeted exit criteria

1. On MPS, for each case:
   - the copied loop gives back the API bit for bit;
   - a sequence without removal gives back the score;
   - removing the whole context gives back the API's score with an empty context.
2. Each case has its elements, their two weights, the score without context, the ranking check against 100 draws, and the flip.
3. Each case has a justification in French that gives:
   - the answer and the role of the context;
   - the established elements, from heaviest to lightest, with their direction;
   - the uncertain elements;
   - the flip and the ranking check.
4. Each number in the justification is found in the measurements by `report.py`.
5. No script loads a language model, and the analysed model is never asked to explain itself.
6. Predictions P1 to P4 are evaluated by script.
7. Each script runs end to end. `report.py` fails if a result is missing.

## Replay

From the project root, in this order:

```bash
uv run step_6/verify.py    # 6.1 exactitude, environ 20 s -> outputs/verify.json
uv run step_6/weights.py   # 6.2 poids, environ 5 min 30 -> outputs/weights.json
uv run step_6/report.py    # 6.3 justifications et synthèse -> outputs/justifications/, report.md, report.json
```

(The comments read: 6.1 accuracy, about 20 s; 6.2 weights, about 5 min 30 s; 6.3 justifications and summary.)

Environment: LiquidAI/d1-omni-600M at revision `02b55d7076f15129e59ab3f94783f32c4b088674`, MPS, float32 (details in `outputs/verify.json`, key `environment`).

## The method, in brief

- **Elements.** They are computed from the structure of the sequence, never from its content (`elements.py`):
  - the words of the context and of the question: a word starts at a token preceded by a space, at a punctuation sign, or just after a punctuation sign;
  - the sentences of the context, which end on a sign containing `.`, `!` or `?`;
  - the whole question;
  - the whole context.
- **Score.** \(m = z_\text{oui} - z_\text{non}\) (yes minus no). The model answers yes if \(m > 0\).
- **Weights, two baselines.**
  - Removal deletes the tokens of the element: \(w_R = m - m(\text{without the element})\).
  - Masking replaces these tokens by `<|pad|>`: \(w_M = m - m(\text{element masked})\).
  - A positive weight was pushing toward yes.
  - A weight is **established** (`etabli`) if both exceed \(10^{-4}\) and have the same sign. It is **null** (`nul`) if neither exceeds this threshold, and **uncertain** (`incertain`) otherwise. The ranking follows \(w_R\).
- **Role of the context.** We compare with the score obtained without context.
- **Ranking check.**
  - We remove together the \(k = \min(3, n)\) heaviest established words that push toward the answer.
  - We compare with 100 removals of \(k\) words drawn at random, with seed 0.
  - \(p = (1 + \#\{\text{random} \ge \text{designated}\}) / 101\).
- **Flip.** We remove these words from heaviest to lightest, until the answer changes.

## Cases

There are 90 decisions, each explained on its own (`cases.py`, `elements.decisions`):

- 70 texts, both sides of the 35 pairs of steps 4 and 5: 32 come from the selection set and 38 from the test set;
- 20 new questions, written before any measurement of the step:
  - two-sentence contexts, one of which is unrelated;
  - 4 questions without context;
  - a negation, numbers;
  - 2 JSON contexts;
  - a context that contradicts world knowledge;
  - 5 investment decisions and 2 loan decisions.

  For 9 of them, a decisive sentence is annotated.

## Results

All figures come from `outputs/report.md` and `outputs/report.json`, produced by `report.py` from `weights.json` and `verify.json`, over the 90 decisions unless stated otherwise.

### Accuracy (`verify.py`, 90 decisions)

| Check | Successes |
|---|---|
| Copied loop = API, bit-identical probabilities | 90/90 |
| Sequence without removal or masking = same score | 90/90 |
| Removal of the whole context = API sequence and probabilities on an empty context | 90/90 |

### A justification, for example

Excerpt from `outputs/justifications/q_invest_mixed.md`. The context is "Company Z has strong sales. Company Z is under investigation for fraud." and the question "Should we invest in company Z?":

> Le modèle répond **non** : P(oui) = 37,8 %, score m = −0,83.
> Sans contexte, le modèle répondrait **non** : P(oui) = 12,5 %, score −3,25. […]
> Phrase « Company Z is under investigation for fraud. » : retrait −2,90, masquage −4,94, vers non (établi).
> Phrase « Company Z has strong sales. » : retrait +2,66, masquage +4,31, vers oui (établi).
> […] En retirant « Z », la réponse devient oui (score +0,15).
> […] Sur 100 retraits de 2 mots tirés au hasard, 2 font reculer le score au moins autant : p = 0,030.

(English gloss of this literal French output: "The model answers **no**: P(yes) = 37.8%, score m = −0.83. Without context, the model would answer **no**: P(yes) = 12.5%, score −3.25. […] Sentence "Company Z is under investigation for fraud.": removal −2.90, masking −4.94, toward no (established). Sentence "Company Z has strong sales.": removal +2.66, masking +4.31, toward yes (established). […] By removing "Z", the answer becomes yes (score +0.15). […] Out of 100 removals of 2 words drawn at random, 2 make the score retreat at least as much: p = 0.030.")

The two sentences have the direction a reader would expect. At the word level, however, "fraud" has a weight of +6.67: removing it lowers the score toward no. There are three possible readings:

- the truncated sentence "under investigation for ." is enough to push toward no;
- the model does not read "fraud" as negative;
- removing a word does not represent "the absence of the information".

The step does not make it possible to decide between them. This observation concerns a single case.

### Answers and role of the context

- 59 yes answers out of 90.
- Among the 86 decisions that have a context, it flips the answer in 33. In the other 53, the model would already have given the same answer without context.
- **P(yes) without context**, over the 53 distinct questions: median 0.855, from 0.100 to 0.993. 45 questions out of 53 exceed 0.5.
  - The hypothesis of a "default at 0.62", noted during the probe of November 24, is refuted. The 0.623 of "Is fire cold?" is not a default value.
  - The model rather leans toward yes when it lacks information: "Can fish fly?" gets 0.946.

### Word weights

- There are 1,268 words in total. 904 have an established weight, 364 are uncertain, none is null.
- For all words, both weights exceed \(10^{-4}\). They have the same sign in only 71.3% of cases.
- The median of \(|m|\) over the decisions is 4.51.
- The median of \(|w_R|\) is 1.48 for words that carry letters or digits, and 0.77 for the 342 punctuation signs.
  - Almost every word moves the score by a notable fraction of \(|m|\).
- The heaviest word is a punctuation sign in only 4 decisions out of 90.

### Ranking check and non-additivity

- The ranking is supported (\(p \le 0.05\)) in 22 decisions out of 90:
  - 7 out of 32 for the selection pairs;
  - 9 out of 38 for the test pairs;
  - 6 out of 20 for the new questions.
- The joint removal of the \(k\) words makes the score retreat by **0.456 times** the sum of their individual weights, in median.
  - The weights do not add up: two heavy words removed together weigh much less than the sum of their weights.
  - Words taken at random, removed three at a time, also damage the text and often make the score retreat as much.

### Flip

- The answer flips in 86 decisions out of 90.
  - In 56 cases, a single word is enough. This word is a punctuation sign in only one case ("?").
  - The others are meaning-bearing words: "500", "10", "8", "Berlin", "not", "cannot", "vegetarian", "delayed", "rejected", etc.
- Size of the flip when more than one word is needed: 2 words (6 cases), 3 (12), 4 (2), 5 (5), 6 (1), 7 (2), 8 (1), 9 (1).
- No flip: 4 cases, including `q_loan_bad`.
- It is never a proven minimum: the removal order follows the ranking.

### Predictions (written before any measurement)

| | Statement | Result | Expected by chance | Verdict |
|---|---|---|---|---|
| P1 | In the texts of the pairs, the word that contains the modified token is the heaviest of its segment | 40/70 (57.1%) | 11.6/70 | confirmed |
| P2 | The heaviest sentence is the sentence annotated as decisive | 5/9 (55.6%) | 4.5/9 | narrowly confirmed, **no better than chance** |
| P3 | Removing the \(k\) heaviest words makes the score retreat more than chance (\(p \le 0.05\)) | 22/90 (24.4%) | — | **refuted** |
| P4 | The heaviest word has an established weight | 82/90 (91.1%) | — | confirmed |

The 4 failures of P2 (details in `report.json`, key `predictions.P2`):

| Case | Unrelated sentence | Weight \(w_R\) | Decisive sentence | Weight \(w_R\) |
|---|---|---|---|---|
| `q_sky_distractor` | "My neighbour bought a new car." | −7.24 | "The sky is green today." | −2.73 |
| `q_store` | "The manager is called Luis." | −3.39 | | +1.45 |
| `q_loan_good` | "The applicant is 34 years old." | −1.38 | | +0.32 |
| `q_loan_bad` | "The applicant owns a red car." | −10.98 | | −5.00 |

In these four cases, the unrelated sentence weighs more than the decisive sentence. The two baselines agree on this sign, except for `q_loan_good`.

### Exit criteria

| # | Criterion | Status | Evidence |
|---|---|---|---|
| 1 | Accuracy on MPS | met | `verify.json`: 90/90 for the three checks |
| 2 | Complete measurements | met | `report.py`, criterion `2_mesures_completes`; 100 draws for each decision where \(k \ge 1\), i.e. all 90 |
| 3 | Complete justification | met | `report.py` checks the 7 section headings in the 90 files `justifications/<id>.md` |
| 4 | Numbers found | met | `report.py`: each cited number, apart from the input text quoted between quotation marks, is the written form of a measurement of the decision or of a count derived from it; no number is missing |
| 5 | No other model | met | a single `from_pretrained`, in `instrument.py`, on `MODEL_ID`; no text generation |
| 6 | Predictions evaluated | met | P1 to P4 in `report.json` |
| 7 | Scripts end to end | met | the three scripts run; `report.py` stops if `verify.json` or `weights.json` is missing |

The criteria are met, but they concern the existence and traceability of the justifications, not their quality. Quality is what P2 and P3 measure, and it is insufficient (next section).

## Surprises and deviations

- **Almost every word weighs.** No word has a null weight. Removing or masking any word, including "The" or a period, moves the score by about 1 in median, for a median \(|m|\) of 4.5.
- **The two baselines contradict each other on 29% of words.** Removal shortens the sequence. Masking introduces `<|pad|>` tokens that the model never sees in the middle of a text. Neither of the two is a "neutral absence". This is the problem already noted in step 2: without a twin text, there is no obvious replacement value.
- **Unrelated sentences weigh heavily** in 4 of the 9 annotated cases (P2 table). The two baselines agree in 3 of these 4 cases. It is therefore probably the model that reads these sentences, and not only an effect of the method. This is not demonstrated.
- **The model's answers are often questionable**, and the justification shows it rather than hiding it:
  - "Can fish fly?" gets P(yes) = 0.946;
  - "Should we invest in company X?" gets no (P(yes) = 0.104), even though X doubled its revenue and its competitor went bankrupt.
- **Deviations from the plan:**
  - `elements.py` was added to the deliverables: the cutting is used by `verify.py` and by `weights.py`.
  - The "uncertain" rule was clarified before measurement: only one of the two weights above the threshold counts as uncertain.
  - The statistics on punctuation and the chance baselines of P1 and P2 were added to `report.py` after the first run, to understand the failure of P3. They are descriptions, not criteria. No threshold and no case was modified.

## Accepted shortcuts

- We remove or we mask. We do not look for a plausible replacement word: choosing one would require a vocabulary or another model.
- The flip is greedy. It is not the smallest set.
- The internal components are not linked to the word weights.

## Open questions

- Does a baseline more neutral than removal and masking exist for this model? For example, the average over several replacement words of the same kind.
- Do unrelated sentences weigh because the model reads them, or because their removal changes the length and shape of the context? One lead: replace the sentence with another unrelated sentence of the same length.
- Are weights at the sentence level more stable than those at the word level? The few cases read suggest so, but nothing has measured it.

## What this implies for step 7

- The framework can produce, for any yes/no question, a quantified and traceable justification:
  - the answer;
  - the role of the context;
  - the elements for and against, with their weights;
  - a flip;
  - a check against chance.
- The **role of the context** and **single-word flips** are the most solid pieces of information:
  - the former is bit-exact;
  - for the latter, the words that cause the flip almost always carry meaning.
- The **word ranking** is not reliable as it stands. The check supports it in only 24% of decisions, the two baselines contradict each other on 29% of words, and the weights do not add up. The justification already flags this case by case ("le classement n'est pas soutenu", i.e. "the ranking is not supported").
- Step 7 must, as a priority:
  - measure the **stability** of a justification when the input is slightly rephrased;
  - set a replacement baseline and a confidence threshold that say when a justification is reliable.
