# Step 4 — The concepts explained

*English translation of [noob-fr.md](noob-fr.md). The French version is the reference.*

This document is for an engineer who is new to neural networks and interpretability. It explains, in order, everything needed to understand the code of step 4 and its [README.md](README.md).

It assumes you have read the `noob-en.md` files of steps [0](../step_0/noob-en.md), [1](../step_1/noob-en.md), [2](../step_2/noob-en.md) and [3](../step_3/noob-en.md). The notions that come from them are recalled in a few sentences, with a link to their full explanation.

A glossary is at the end.

---

## 1. What step 4 does, in one sentence

Step 3 measured what **each component**, alone or in a set, does to the decision. Step 4 connects these components: it chooses a **circuit**, then measures the **paths** that go from one to another, from the input tokens to the decision.

---

## 2. What to keep in mind

- **The metric** $m = z_\text{true} - z_\text{false}$, and $\Delta m = m(a) - m(b)$ for a pair of two inputs ([step 2, section 4](../step_2/noob-en.md#4-the-counterfactual-pair)).
- **The residual stream** is the sum of the embedding and of everything the components write into it ([step 1, section 3](../step_1/noob-en.md#3-the-residual-stream-the-shared-whiteboard)).
- **A unit** is a component taken at the positions of a role: `trunk.10.attn@marqueurs` (`marqueurs` = markers). There are 216 of them ([step 3, section 6](../step_3/noob-en.md#6-units-a-component-at-a-position-role)).
- **Necessity and sufficiency of a set.** Neutralizing H is N(H). Keeping only H is S(H). H2 is necessary and is not sufficient. H3, 77 units, reaches 80% median sufficiency on the selection set ([step 3, section 13](../step_3/noob-en.md#13-sets-necessity-and-sufficiency)).
- **The counterfactual value** is the value of the same point on the other input. It is pasted back with `torch.where`, which is an exact selection ([step 3, section 8](../step_3/noob-en.md#8-applying-an-intervention-the-mask-and-torchwhere)).
- **The median** summarizes the pairs without being carried away by a small $\Delta m$ ([step 3, section 12](../step_3/noob-en.md#12-normalizing-by-δm-summarizing-with-the-median)).

---

## 3. Why a set is not enough to state the mechanism

H3 is a bag of 77 units. We know that, together, they carry the difference. We do not know **who reads whom**.

Three readings remain open at the end of step 3:

- the 77 units really are all necessary, because the signal is spread out;
- the prefix of the ranking by necessity kept some that do not serve sufficiency: necessity saturates as soon as the last writes at the markers are touched;
- two units of the bag may do the same job (the OR case) or pass the baton to each other (the AND case).

Step 4 answers with two objects.

- **The circuit** is the set chosen by sufficiency, not by a prefix of necessity. It is only shorter if the rule finds one. In this step, it did not: the 80% threshold is reached only at 200 units. The details are in the [README](README.md).
- **The graph** states, for each pair of units, what changes in the decision when the second one sees the first only through an isolated path.

---

## 4. A path, on a tiny computation

Take a computation with two writes. The embedding $e$ comes in. Component A writes $a$. Component B, which reads $e + a$, writes $b$. The decision reads $e + a + b$.

```
e ──▶ A writes a ──▶ B reads e+a and writes b ──▶ decision reads e+a+b
```

Replacing the whole output of A, as in step 3, mixes two things: what B does with it, and what the decision reads directly in $a$, without going through B. The path intervention separates the two.

**The path A → B.** A is given its value from the other input. Everything before B is **frozen**, except A. B is recomputed, and everything after B is too. B is the only one that reacts to A. The change in the decision is the effect of the path A → B.

**The path A → decision.** A is given its value from the other input, and **everyone** is frozen, including B. The decision sees only A's raw write, added to the stream. If A writes far from the markers and nobody carries that write, the direct effect is zero: the scorer reads only the markers.

In the code, both are the same mechanism. The second is the case where the receiver is the `décision` (decision) node (`paths.py`, line 181): every component is then frozen.

---

## 5. The three kinds of nodes

`bind` (`paths.py`, line 52) builds the nodes of a pair. The names are the same for all pairs. The positions, on the other hand, are computed on the pair.

| Node | What it designates |
|---|---|
| `entrée@modifiés` | The embedding at the positions whose token differs between a and b (`entrée` = input, `modifiés` = modified). |
| `entrée@question`, and the four other roles | The embedding at these positions. If the text there is the same in a and b, the two embeddings are bit-for-bit identical. |
| `trunk.10.attn@marqueurs` | What attention 10 writes at the markers. |
| `trunk.10.attn.h6@marqueurs` | The same thing, for head 6 alone. |
| `décision` | The metric. This node writes nothing. It comes after everyone. |

The order of the nodes is the order of the computation (`structure`, line 29). A head has the **same** order as its attention: no edge connects two heads of the same layer, because they do not read each other. A backward edge is rejected (line 139).

---

## 6. What the intervention replaces, and what it freezes

The computation runs on one input, called the **base**. The other input provides the **source**.

For the edge S → R (`path_run`, line 132):

1. S receives the source, **at its positions only**. A head receives the source only in its block of columns of `z` (line 158).
2. Every component located before R, other than S, returns its base value. Even though it recomputes, that computation is thrown away and the recorded value is put back (line 182). This is **freezing**: the modification of S cannot go through it to reach R.
3. R is recomputed. Its new computation is kept only at its positions; elsewhere, it stays at the base (line 172).
4. After R, nothing is frozen anymore (line 184). The rest of the model reacts to what R has just written, and the metric moves.

`paste` (line 109) does the selection with `torch.where`. It is the same tool as in step 3: not a computation, a cell-by-cell copy.

The two directions have the same names as in step 3 (`path_effect`, line 197):

$$D = \frac{m(\text{base } b,\ \text{source } a) - m(b)}{\Delta m}, \qquad N = \frac{m(a) - m(\text{base } a,\ \text{source } b)}{\Delta m}.$$

D says what share of $\Delta m$ this path is enough to restore. N says what share is lost when this path receives the value of b.

**These shares do not add up.** The path A → B already contains everything the rest of the model does with B. The path A → C, if C is after B, contains part of the same effects. The edges are not required to sum to $\Delta m$. The quantity compared with the 80% threshold remains the sufficiency of the **set**, the one from step 3.

---

## 7. The exact shortcut

If the source of S is bit-for-bit identical to its base value, the first replacement changes nothing, so nothing that follows changes (`sender_noop`, line 114). The effect is 0 and the pass is not rerun (`path_metric`, line 189).

This is the case, for example, of `entrée@question` on a pair whose question is the same on both sides: the embeddings at these positions are the same numbers. `verify.py` does not use this shortcut. It forces the pass (`path_run`) to prove that the mechanism itself, hooks included, gives back the metric when a value is replaced by itself.

A stronger check: the direct edge from any input role to the decision, with the value of the **other** input, also gives back the metric bit for bit. The scorer reads only the markers. Everywhere else, changing the embedding without letting the components react does not reach it. At the markers, the token is the same in both inputs, so the embedding is too.

---

## 8. Why freezing is not the same thing as neutralizing

In step 3, neutralizing a unit means replacing its output with that of b and **letting everyone recompute**. The effect spreads everywhere.

On a path, this spreading is prevented, except through R. A small diagram:

```
neutralize A           A receives b, B recomputes, C recomputes   the effect goes in every direction
path A → C             A receives b, B is frozen at a, C recomputes   the effect reaches C only through the stream
path A → decision      A receives b, B and C are frozen           the effect is A's raw write
```

Freezing puts back the value **recorded** during an ordinary pass, not an invented value. `replay` (`verify.py`, line 40) checks that reinjecting all these values gives back the metric bit for bit: the copy is faithful.

---

## 9. The circuit: the greedy rule

H3 was obtained by taking the **prefix** of the ranking by necessity: the first 77 units, including those that do not help sufficiency but happen to be before the 77th.

The rule of this step (`circuit.py`, `greedy`, line 72) does not follow this prefix.

1. Start from the empty set. Its complement is the whole universe, so its sufficiency is 0.
2. Try each remaining unit. Keep the one that gives the largest **median** sufficiency over the 16 selection pairs. For equal sufficiency, take the largest median necessity, then the smallest name, so that the choice is the same on every run.
3. Stop when the median reaches 80%, the same threshold as H3 (`SUFFICIENCY_TARGET` in `hypotheses.py`, line 142).

The sufficiency of a trial is exactly the one from step 3 (`sufficiency`, line 35): the computation runs on a, and everything not in the set receives the value of b.

Two consequences, to be read as they are.

- This is not a proven smallest set. It is a rule. Another order of addition could do better. The code does not hide it.
- If no unit, added alone, moves the sufficiency, the rule still adds the least bad one, and continues. The first steps can therefore have zero sufficiency. This is the AND case: as long as a link is missing, the path does not get through.

The circuit is **frozen** before being measured on the test set. The 19 test pairs did not vote. On the 16 selection pairs, the median sufficiency stays below 5% during the first 160 additions. It reaches 81% at the 200th unit. Adding the unit that helps most, one at a time, therefore does not find a small set.

---

## 10. H3 stays in the room, but it does not choose

The list of the 77 units is copied into `hypotheses.py` (line 15), before any measurement of the step. It serves two purposes.

- **Comparing.** The same code measures N, S, reproduction, inversion, specificity and the share of the model, for the circuit and for H3.
- **Looking at what was left out.** Each unit of H3 absent from the circuit still gets its edges towards the circuit units located later, and towards the decision (`planned_edges`, line 237). If these edges are zero, the left-out unit did not carry a direct path. If they are not, it carried a path that the sufficiency of the set did not require.

Specificity reuses the sampling from step 3: 100 sets of the same size, outside the circuit, seed 0. If the circuit exceeds 108 units, there are not enough units left outside to sample them. Specificity is then undefined, and units are not removed to make it computable. This is the case of the circuit obtained: 200 units. H3, at 77, remains small enough for the sampling to exist.

---

## 11. Which edges are measured

Not the 216 × 216. The list is a rule, not a threshold (`planned_edges`):

1. `entrée@rôle` (input at a role) towards each circuit unit, and towards the decision, for the six roles;
2. each circuit unit towards each circuit unit located later;
3. each circuit unit towards the decision;
4. the same thing from the H3 units left outside;
5. the edges named by the predictions, if the rule does not already have them;
6. when the sender is an attention listed in `HEAD_COMPONENTS` (line 99), one edge per head instead of the whole component.

`HEAD_COMPONENTS` contains only `trunk.10.attn`. It is **data**, taken from step 3: one head there carries the effect, whereas no head of attention 8 exceeds 20%. The code that expands the heads does not contain the number 10. It reads the list.

These edges are measured on the pairs of `EDGE_PAIRS` (`hypotheses.py`, line 127), not on the 35. The circuit, for its part, is measured on both full sets. Four pairs are not enough for a median: the edge compared by P2 changes direction depending on the pair, and so does the top head of P3. The 11 pairs already computed cover text, JSON, a change of question and small Δm. None was removed. The other pairs were not computed. The quantified reason is in the README.

An edge whose effect is tiny **stays in the table**. The 1e-4 threshold, measured in step 1 on the metric, only says that it is not interpreted. It is not used to erase it.

---

## 12. The predictions

A prediction is a quantified sentence, written in `hypotheses.py` before the computation, that the measurements can refute. `report.py` (`evaluate`, line 159) settles them. A refutation is not a failure of the step. P1, P2 and P3 are settled on `EDGE_PAIRS`. P4 reads the circuit, hence the 16 selection pairs.

- **P1.** Among the H3 units, the direct effect N of `head.0.mlp@marqueurs` towards the decision is the largest. "Direct" means: everyone is frozen after this sender.
- **P2.** On the pairs where the context changes, the path `trunk.8.attn@question → trunk.10.attn@marqueurs` restores more of $\Delta m$ than the same path starting from the modified tokens.
- **P3.** Among the heads of attention 10, head 6 has the largest D on the path that goes from the head, at the markers, to `head.0.mlp@marqueurs`.
- **P4.** The greedy circuit reaches 80% median sufficiency on the selection set with strictly fewer units than the 77 of H3.

P4 can fail without the step failing. It would mean that the greedy rule did not find anything shorter than the prefix from step 3.

---

## 13. What "bit-for-bit identical" means, once again

`verify.py` refuses any tolerance. Four families of checks pass, or the step stops.

- The copied loop gives back the probabilities of the API.
- Reinjecting the recorded outputs gives back the metric (`replay`).
- A path whose source is the current value gives back the metric, for a component, a head, the input and the decision (`identity_edges`, line 60).
- The input, sent directly to the decision with the value of the other input, gives back the metric.
- Replacing the 216 units at once gives back the metric of the other input. This is the check that justifies the sufficiency of the set: the complement of the empty set does give $m(b)$.

The details of each failure, value obtained versus value expected, are in `outputs/verify_report.json`.

---

## 14. The files, and how to read them

| File | Content |
|---|---|
| `outputs/verify_report.json` | The exactness checks, pair by pair. |
| `outputs/circuit.json` | The order of addition of the units, then N, S, reproduction, inversion, p-value and share of the model, for the circuit and for H3, on each pair. The modified tokens are written there. |
| `outputs/edges/<id>.json` | D and N of each edge, for one pair. |
| `outputs/graph.json` | The graph of each pair: nodes, edges, effects, modified tokens. This is the file a machine reads back. |
| `outputs/graph.md` | The overall reading: the circuit, the comparison with H3, the medians of the edges. |
| `outputs/graphs/<id>.md` | The graph of one pair, as a table. |
| `outputs/validation.md` | The predictions, confirmed or refuted, and the criteria. |

In `graph.md`, an edge line reads as follows. `trunk.8.attn@question -> trunk.10.attn@marqueurs`, with a median D and N over the measured pairs, and a « `bruit` » (noise) column. The test column is « — »: no edge was measured on the test set. « `bruit`: `oui` » (noise: yes) means that, on the measured selection, the median metric difference stays below 1e-4 in both directions. The line is not removed for all that.

A circuit line, `3. trunk.12.mlp@marqueurs — S …, N …`, reads as follows: after adding this third unit, the median sufficiency on the selection set and the median necessity of the set are the ones shown. They are not the effects of the unit alone.

---

## 15. The files of the step

| File | What to look at |
|---|---|
| `cases.py` | The two sets, copied. Data. |
| `hypotheses.py` | H3, `HEAD_COMPONENTS`, `PREDICTIONS`, `EDGE_PAIRS`, the 0.80 threshold, the seed, the noise threshold. |
| `instrument.py`, `interventions.py` | The copied loop and the set measurements, duplicated from step 3. |
| `paths.py` | `structure`, `bind`, `path_run` (the `at` that freezes or lets through), `path_effect`, `planned_edges`. |
| `verify.py` | `replay`, `identity_edges`, `check_pair`. |
| `circuit.py` | `sufficiency`, `greedy`, `measure`. |
| `edges.py` | The measurement of each edge, one pair after another. |
| `report.py` | `evaluate`, `write_graph`, `criteria_of`. |

---

## Glossary

- **Base** — The input on which the computation runs during the intervention. The other input is the source.
- **Circuit** — The set of units chosen by the greedy rule on the selection set, then frozen.
- **Direct effect** — The edge whose receiver is the decision: all components are frozen, and only S's write reaches the markers.
- **Edge** — An ordered pair (S, R), R later than S in the computation, with a D effect and an N effect measured by a path intervention.
- **Freezing** — Giving a component back the output it had on the base, so that it does not propagate the modification.
- **Graph** — The nodes (input, units, heads, decision) and the measured edges, with their effects, exported for one pair.
- **Greedy (rule)** — Adding, at each step, the unit that maximizes the median sufficiency, and stopping at 80%.
- **H3** — The 77 units of step 3. A point of comparison, not a list of candidates.
- **Node** — `entrée@rôle`, a unit, a head at a role, or the decision.
- **Noise** — An effect whose median metric difference does not exceed 1e-4. It is reported, and it is not interpreted.
- **Path** — The route that starts from S's write, goes through only R among the components allowed to react, then follows the normal computation up to the decision.
- **Prediction** — A quantified statement written before the measurements, which the script confirms or refutes.
- **Source** — The value recorded on the other input, copied in place of the base's value.
- **Sufficiency of a set** — Share of $\Delta m$ preserved when everything outside the set receives the value of b. Definition from step 3, unchanged.
