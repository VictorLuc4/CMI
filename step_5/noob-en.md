# Step 5 — The concepts explained

*English translation of [noob-fr.md](noob-fr.md). The French version is the reference.*

This document is written for an engineer who is new to neural networks and interpretability. It explains, in order, everything needed to understand the code of step 5 and its [README.md](README.md).

It assumes you have read the `noob-en.md` files of steps [0](../step_0/noob-en.md) to [4](../step_4/noob-en.md). Notions that come from them are recalled in a few sentences, with a link to their full explanation.

A glossary is at the end.

---

## 1. What step 5 does, in one sentence

Step 4 measured effects. Step 5 states them in French, one justification per pair of texts, and ties each number to the file it comes from.

---

## 2. What to keep in mind

- **The score** is the weight of the yes answer minus the weight of the no answer. When it is positive, the model leans toward yes ([step 2, section 4](../step_2/noob-en.md#4-the-counterfactual-pair)).
- **A pair** brings together two texts that differ only by a few pieces. We explain the gap between them, not a single text.
- **Necessity** N says what share of the gap disappears when the writes of a set of components are replaced by those of the other text. **Sufficiency** S says what share remains when only those writes are kept ([step 3, section 13](../step_3/noob-en.md#13-sets-necessity-and-sufficiency)).
- **The direct write** freezes the whole computation after a component. The measured effect is then that of this component, not that of everything that follows it ([step 4, section 6](../step_4/noob-en.md#6-what-the-intervention-replaces-and-what-it-freezes)).

The numbers of this step are already written in `step_4/outputs/`. The code does not rerun the model.

---

## 3. Why it is not a model that writes

Two constraints of the project: the analyzed model does not explain its own answer, and no other model writes the explanation in its place.

The text is therefore a **skeleton**. The sentences are in the code. Only the numbers, the words of the two texts, and the component that the computation designates as the strongest change. `claims.py` fixes the phrasings before `explain.py` fills in the pairs.

An example of a skeleton, with the numbers of the `sky` pair, which are not constants of the code (the generated text is in French and is quoted as it is produced; in English: "On the first text, the score is +9.9. On the second, it is +1.0. The gap, first minus second, is +8.9."):

> Sur le premier texte, le score vaut +9,9. Sur le second, il vaut +1,0. L'écart, premier moins second, vaut +8,9.

The same skeleton, on another pair, puts in other numbers. `score_sentence` (`explain.py`, line 136) reads `metric_a`, `metric_b` and `delta` in `verify_report.json`.

---

## 4. The order of the sentences

`justify` (line 296) always stacks the same sentences.

1. **comparaison** (comparison). The two contexts and the two questions, read from `cases.py`. If the context is the same, the sentence talks about two questions. If the question is the same, it talks about two contexts.
2. **principe** (principle). The fixed sentence from `claims.py`: a positive score means that yes wins.
3. **score**. The two scores and the gap.
4. **tokens**. The pieces that differ. The file gives them with a `Ġ` prefix when the piece begins with a space. `visible` (line 50) removes this prefix for the reader. The citation, for its part, keeps the raw piece.
5. **necessite** (necessity). The score obtained by replacing the writes of the 200 components, and the share of the gap that is lost.
6. **part** (share). The share of the model's cells that these 200 components cover, and the sentence saying that this does not make them a small mechanism.
7. **suffisance** (sufficiency). The share of the gap that remains when only these writes are kept, plus the same share for the set of 77 components.
8. **specificite** (specificity). The comparison with randomly drawn groups. It does not exist for the 200: there are not enough left outside them. It exists for the 77. p = (1 + k) / 101, where k is the number of groups at least as strong. If k is 0, the sentence says « aucun » ("none").
9. **ecriture** (write) or **non_mesure** (not measured). If the pair's edge file exists, the H3 component whose direct write toward the decision has the largest N. Otherwise, the sentence says that the path was not measured.
10. **limite** (limit). Nothing explains a text taken alone.

---

## 5. How the strongest is chosen

`direct_ranking` (line 85) reads, for each unit of H3, the edge that goes from this unit to the decision. It sorts by decreasing N, then by D, then by name.

The sentence names the first and the second of this ranking. It does not contain the name `head.0.mlp@marqueurs` (`marqueurs` = markers) hard-coded. On the 11 measured pairs, the ranking gives it every time. On `age`, the second is not the same as on the other ten. The code follows the ranking.

Two names have a paraphrase, in `GLOSS` (`claims.py`). The others stay as technical names. We do not invent a description for a component that the ranking had not designated in advance.

An edge whose receiver is not the decision is not read. A head, whose name contains `.h`, is rejected by `verify.py`.

---

## 6. The phrasing that follows sufficiency

`band_of` (`claims.py`, line 28) looks at the number, then chooses a sentence from `BANDS`.

- Negative: the replacement reverses the direction of the gap.
- Below 0.50 (`HALF`, line 25): less than half.
- Between 0.50 and the `target` threshold read from `circuit.json` (0.80): more than half, below the threshold.
- From the threshold upward: at least the threshold.

If the share exceeds 1, one more sentence says that the replacement amplifies the gap. 0.50 is a choice of words. It is not a success threshold. Step 6 will set the fidelity thresholds.

---

## 7. What the other script checks

`explain.py` could write a wrong number. `verify.py` does not trust it. It rereads `circuit.json`, `verify_report.json` and the edge files, and it redoes the ranking.

For each citation:

- the value written in the justification is the one in the file (`check_source`, line 95);
- the French writing of this number, for example `+61,7 %`, is in the sentence;
- the phrasing of sufficiency is the one that `band_of` gives back from S;
- the component named as the strongest is the first in the redone ranking.

The functions `fr_num`, `fr_pct`, `fr_part` and `fr_p` are copied into `verify.py`. They are not imported from `explain.py`: if one of the two copies changes, the check fails, because the text and the check no longer expect the same writing.

`verify.py` also fails if a mandatory sentence is missing, if the fragment `trunk.10.attn.h` appears, or if `explain.py` loads the model.

---

## 8. The files, and how to read them

| File | Content |
|---|---|
| `outputs/<id>.md` | The justification of one pair, in sentences. |
| `outputs/explanations.md` | The 35, plus the line that says whether the same component is at the top on all measured pairs. |
| `outputs/explanations.json` | The same sentences, with the list of citations. This is the file a machine rereads. |
| `outputs/validation.md` | The result of the check. |

A citation reads as follows. `{"kind": "circuit", "pair": "sky", "field": "S", "value": 0.825, "format": "pct"}` means: the sentence states S of the `sky` pair, the value is the one in `circuit.json`, and the text must contain its writing as a percentage.

---

## 9. The files of the step

| File | What to look at |
|---|---|
| `cases.py` | The two sets. Data. |
| `claims.py` | `DECISION`, `FORBIDDEN_FRAGMENT`, `HALF`, `BANDS`, `GLOSS`, `band_of`. |
| `explain.py` | `justify`, `direct_ranking`, `score_sentence`, `sufficiency_sentence`, `writing_sentence`. |
| `verify.py` | `check_source`, `ranking`, `check_pair`. |

---

## Glossary

- **Citation** — The link between a sentence and the field of the measurement file that carries its number.
- **Direct write** — The effect of a component when the whole computation is frozen after it. Here, the receiver is the decision.
- **Justification** — The sentences produced for a pair. They state the gap between the two texts, the tokens that differ, and the measured shares.
- **Necessity** — Share of the gap lost when the writes of the set are replaced by those of the other text.
- **Paraphrase** — The French phrasing of a technical name. Only two are provided. The other names stay technical.
- **Score** — Weight of yes minus weight of no. Positive: yes wins.
- **Skeleton** — A sentence whose words are fixed and whose numbers are read from the measurements.
- **Sufficiency** — Share of the gap that remains when only the writes of the set are kept.
- **Unmeasured path** — The sentence written when the pair has no edge file. It names no internal component.
