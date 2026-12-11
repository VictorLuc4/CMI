# Step 8 — The concepts explained

*English translation of [noob-fr.md](noob-fr.md). The French version is the reference.*

This document is intended for an engineer who is new to neural networks and interpretability. It explains, in order, everything needed to understand the code of step 8 and its [README.md](README.md).

It assumes you have read the `noob-en.md` files of steps [6](../step_6/noob-en.md) and [7](../step_7/noob-en.md). Their notions are recalled in a few sentences, with a link to their full explanation.

A glossary is at the end.

---

## 1. What step 8 does, in one sentence

Instead of saying "the model answered no because of the words *fraud* and *investigation*", we say "because of the sentence *Company B is under investigation for accounting fraud.*". Then we check, with the five tests of step 7, whether this sentence-level justification is trustworthy more often than the word-level justification.

---

## 2. What to keep in mind

- **The score** \(m = z_\text{oui} - z_\text{non}\) (the logit of "oui", yes, minus the logit of "non", no) and the sign \(s\) of the answer ([step 6, section 2](../step_6/noob-en.md#2-what-you-need-to-keep-in-mind)).
- **The weight of an element**, by removal and by masking, and its status: established, uncertain or null ([step 6, sections 5 and 6](../step_6/noob-en.md#5-the-weight-of-an-element)). A sentence is an element like any other: all its tokens are removed or masked at once.
- **Sentences** are split by a structural rule: a sentence ends on a punctuation token that contains `.`, `!` or `?` ([step 6, section 4](../step_6/noob-en.md#4-elements-cutting-the-input-into-pieces)).
- **The five tests** are sufficiency, necessity, specificity, stability and prediction. Added to them are thresholds fixed before measuring, and the verdict "fiable" (reliable) or "non fiable" (not reliable) ([step 7, sections 4 to 9](../step_7/noob-en.md#4-what-is-a-faithful-explanation)).
- **The manifest and the replay**: a third party recomputes everything from a single file, bit for bit ([step 7, section 11](../step_7/noob-en.md#11-the-manifest-and-the-replay)).

---

## 3. Why case files, and why labels

The step 7 dataset was made of single-sentence contexts: a sentence-level explanation would always have cited "the sentence", which says nothing. The version 2 dataset (`cases.py`) is made of **case files** of 4 sentences, like a real loan file:

```
fact "job"      (pour)   : The applicant has held a stable job for ten years.
fact "bicycle"  (neutre) : The applicant owns a red bicycle.
fact "payments" (pour)   : The applicant has never missed a payment.
fact "garden"   (neutre) : The applicant enjoys gardening.
question : Should the loan be approved?
```

Each sentence carries a **fact label** ("job", "bicycle"…) and a **role**:
- **`pour`** (for): the fact argues for yes;
- **`contre`** (against): it argues for no;
- **`neutre`** (neutral): it has nothing to do with the question.

These are **annotations**: information added by hand to the data, which does not come from the model. They are never used to compute a weight. They serve two purposes:

1. **comparing paraphrases.** "The applicant has held a stable job for ten years." and "For ten years, the applicant has had a steady job." have almost no words in common, but carry the same label "job";
2. **judging after the fact** whether the sentence the model used is a relevant fact or an unrelated sentence.

`verify.py` checks that the automatic splitting finds exactly the 4 sentences written in the data. Otherwise, the labels would no longer correspond to the right sentences.

---

## 4. The cited sentence

Each sentence is weighed by removal and by masking (`explain_sentences.py`). The **cited sentence** is the heaviest established sentence that pushes toward the given answer. Only one is cited, because the question "why" first expects the main reason.

The question is never cited: it is what is being asked, not a reason to answer.

---

## 5. The five tests, sentence version

For `loan_good_1` (answer yes), with the cited sentence "job":

- **Sufficiency.** We keep the question and only the "job" sentence:

  ```
  <bos> <state> The applicant has held a stable job for ten years. <q> Should the loan be approved? ...
  ```

  The score obtained, relative to the original score, must be positive: the same answer.
- **Necessity.** We remove the "job" sentence; the score must lose at least half of its value.
- **Specificity, turned into a margin.** In step 7, we compared against 100 random draws. Here, there are only 3 other sentences, so at most 3 alternatives. A \(p\) value computed on 3 alternatives can never go below 0.05: at best, it equals \(1/4\). So we measure a **margin**:

  \[
  \text{specificity} = \frac{\text{drop caused by the best other sentence}}{\text{drop caused by the cited sentence}}.
  \]

  Example: the cited sentence makes the score drop by 3.0 when it is removed; the best other one, by 0.9. The specificity is 0.3, and it passes the 0.5 threshold. The cited sentence weighs more than twice as much as any other.

  **A negative value** means that all the other sentences push against the answer: removing them moves closer to the answer instead of away from it. None of them therefore competes with the cited sentence, and the measure passes.
- **Stability.** We count the share of the other paraphrases with the same answer that cite the same **fact** (same label).
- **Prediction.** We replace the cited sentence with 10 sentences drawn from the **other** case files (seed 0). For example, "The patient likes jazz music." replaces "The applicant has held a stable job for ten years.". If the cited sentence really carried the answer, replacing it with an unrelated sentence must make the score drop. The measure equals 1 if this is the case on average, 0 otherwise. The baseline is the same measure on the non-cited sentences: 56 out of 111 drop, against 29 out of 33 for the cited sentences.

---

## 6. Why a ratio can explode

Sufficiency and necessity are divided by \(|m|\). If the model hesitates, \(|m|\) is small (P(oui), the probability of yes, close to 50%) and the slightest change gives a huge ratio.

```
med_fever_2 : P(oui) = 0.495, so |m| ≈ 0.03
removing the cited sentence: the score moves by 5   →   necessity ≈ 5 / 0.03 ≈ 160
```

The verdict remains correct, because such a hesitant decision does not receive a reliable explanation here. But the value itself cannot be read as a share.

---

## 7. Two instabilities not to confuse

- **Answer instability.** Three paraphrases of the same case file receive different answers. In `inv_strong`, a debt-free company whose revenue doubles receives yes, no, no. It is the **model** that is unstable.
- **Explanation instability.** Paraphrases that receive the same answer cite different facts. It is the **explanation** that is unstable.

The step's stability measures only the second one, between paraphrases with the same answer. When a paraphrase is the only one in its group to give its answer, its stability is not measurable.

---

## 8. The files produced, and how to read them

| File | Content |
|---|---|
| `outputs/verify.json` | The four checks per decision, and the splitting obtained |
| `outputs/manifest.json` | Everything needed to replay: model, environment, dataset (version, fingerprint), inputs, word and sentence pools, parameters, thresholds |
| `outputs/measures.json` | Key `sentences`: the sentence-level explanation of each decision; key `words`: the word-level explanation |
| `outputs/replay.json` | The result of the replay, decision by decision |
| `outputs/justifications/<id>.md` | The sentence-level justification, its fidelity, and the verdict of the word-level explanation for comparison |
| `outputs/report.md`, `report.json` | Summary, verdicts, role of the cited sentences, answers per group, predictions, criteria |

---

## 9. The step's files

| File | Role |
|---|---|
| `cases.py` | The version 2 dataset: 12 case files of 4 labeled sentences, 3 paraphrases each |
| `claims.py` | The thresholds of both methods and the parameters |
| `instrument.py` | Model loading, serialization, copied loop |
| `elements.py` | Decisions built from the case files, words, sentences, removal, masking, replacement, pools |
| `explain_sentences.py` | The sentence-level explanation and four of its measures |
| `explain_words.py` | The word-level explanation of step 7, copied |
| `verify.py` | Exactness and splitting |
| `measure.py` | The two explanations and the manifest |
| `replay.py` | The replay from the manifest alone |
| `report.py` | Stabilities, verdicts, justifications, number checks, predictions, criteria |

---

## Glossary

- **Annotation**: information added by hand to the data (here, the label and role of each sentence), never used to compute a weight.
- **Answer instability**: paraphrases of the same case file receive different answers.
- **Case file**: a context of several sentences, describing a situation to be judged.
- **Cited sentence**: the heaviest established sentence that pushes toward the answer.
- **Fact label**: short name of the fact a sentence states, identical from one paraphrase to another.
- **Margin (sentence-level specificity)**: drop caused by the best other sentence, relative to that caused by the cited sentence; when small or negative, the cited sentence dominates.
- **Role of a fact**: `pour` (for), `contre` (against) or `neutre` (neutral), with respect to the answer yes.
- **Sentence pool**: all the sentences of the dataset, with their case file; replacement sentences are drawn from it among the other case files.
