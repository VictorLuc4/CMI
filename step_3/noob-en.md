# Step 3 — The concepts explained

*English translation of [noob-fr.md](noob-fr.md). The French version is the reference.*

This document is intended for an engineer who is new to neural networks and interpretability. It explains, in order, everything you need to know to understand the code of step 3 and its [README.md](README.md).

It assumes you have read the `noob-en.md` files of steps [0](../step_0/noob-en.md), [1](../step_1/noob-en.md) and [2](../step_2/noob-en.md). The notions that come from them are recalled in a few sentences, with a link to their full explanation.

A glossary is provided at the end.

---

## 1. What step 3 does, in one sentence

Step 2 had **observed** where the difference between two decisions passed. Step 3 **modifies** the model's computation to check these observations: we replace what a component writes, we look at whether the decision changes, and we deduce from this what is really a cause.

---

## 2. What to keep in mind from the previous steps

- **The decision metric** $m = z_\text{true} - z_\text{false}$. It is positive when the model answers *yes*, negative when it answers *no*, and it entirely determines the probability ([step 0, section 12](../step_0/noob-en.md#12-from-logits-to-probabilities-the-softmax)).
- **The residual stream.** At each position of the sequence, it is a vector of 1024 numbers that each layer reads and then adds to ([step 1, section 3](../step_1/noob-en.md#3-the-residual-stream-the-shared-whiteboard)). What layer $i$ receives is called `trunk.{i}.resid_pre`.
- **The components** are what write into the stream.
  - **The mixers** move information between positions. The **short convolution** connects a position to its neighbors ([step 1, section 6](../step_1/noob-en.md#6-the-short-convolution-each-position-only-sees-its-neighbors)). **Attention** connects all positions, with 16 **heads** of 64 numbers each ([step 1, section 7](../step_1/noob-en.md#7-attention-each-position-can-read-all-the-others)). The attention layers of the trunk are 2, 5, 8, 10, 12 and 14.
  - **The MLPs** work position by position ([step 1, section 5](../step_1/noob-en.md#5-the-mlp-a-position-by-position-computation)).
- **The decision head** applies two transformer layers, then scores the two `<mask>` positions, the **markers**, one per option ([step 1, section 8](../step_1/noob-en.md#8-the-decision-head)).
- **A hook** is a function that PyTorch calls each time a module is run. It can read a value, or replace it by returning a new one ([step 1, section 9](../step_1/noob-en.md#9-hooks-placing-sensors-without-touching-the-engine)).
- **Bit-identical.** Two computations give exactly the same floating-point numbers. It is the only equality we accept to say that a manipulation changes nothing ([step 1, section 16](../step_1/noob-en.md#16-floating-point-arithmetic-and-determinism)).
- **The numerical noise** on the metric reaches 5.1e-5. We do not interpret any effect smaller than 1e-4 ([step 1, section 18](../step_1/noob-en.md#18-numerical-noise)).
- **Attribution and intervention.** Measuring the flow in the pipes is attribution. Closing a valve is an intervention. Only intervention establishes a cause ([step 2, section 3](../step_2/noob-en.md#3-attribution-is-not-causality)).
- **The counterfactual pair.** Two inputs a (human answer *yes*) and b (*no*), which differ only by one or two tokens. They are **aligned**: same lengths, same markers, same structure position by position. We write $\Delta m = m(a) - m(b)$ ([step 2, section 4](../step_2/noob-en.md#4-the-counterfactual-pair)).
- **The position roles** are deduced from the structure of the sequence: modified tokens, context, question, options, markers, delimiters.
- **Conductance** is the share of Δm that passes through a point of the computation, along a path of embeddings going from b to a ([step 2, section 7](../step_2/noob-en.md#7-conductance)). On a **complete cut**, it sums exactly to Δm: this is **completeness** ([step 2, section 8](../step_2/noob-en.md#8-completeness-and-complete-cuts)).
- **The flow map** says, cut after cut, which role carries the difference, according to conductance ([step 2, section 13](../step_2/noob-en.md#13-the-flow-map)).
- **Spearman's rank correlation** compares two rankings: it equals 1 if they are identical, 0 if they are unrelated ([step 2, section 16](../step_2/noob-en.md#16-comparing-the-first-order-with-conductance)).

---

## 3. Intervening: replacing a value during the computation

An **intervention** (in English, *activation patching*) consists of running the model on an input while replacing, along the way, the value of one point of the computation with another value. Everything that follows in the computation uses the replaced value.

Example with a tiny two-stage network: $u = 2x$, then $m = u + x$.

```
x = 1   →   u = 2   →   m = 3        normal computation
x = 1   →   u = 5   →   m = 6        intervention: u replaced by 5
```

The intervention touches neither the weights nor the input. It changes a single intermediate value and lets the rest of the computation run. If m changes, then u has an effect on m, **by construction**: no correlation or approximation is involved.

---

## 4. What to replace it with: the counterfactual value

We could replace a value with zero. But a zero vector never appears in the normal computation: the model would be in a situation it has never encountered, and the measured effect would mix the role of the component with the model's surprise.

Step 3 therefore uses the **counterfactual value**: the value that the same point takes, at the same positions, when the model computes on **the other input** of the pair. During the computation on b, we replace what attention 10 writes at the markers with what it writes there during the computation on a. These values are realistic, since the model really produces them. They differ only by what distinguishes a from b.

Since the pairs are aligned, position 14 of a and position 14 of b play the same role: we can copy position by position.

The source values are recorded by an ordinary pass on each input (`record`, `interventions.py`, line 83). `prepare` (line 102) performs these two passes for a pair and computes its roles.

---

## 5. Two directions: denoising and noising

Let us call **unit** U what we replace: a component taken at certain positions (section 6 gives the list). The same unit can be tested in two ways.

**Denoising.** We compute on b, and restore U with its value from a. If the decision moves back toward that of a, U **is sufficient** to carry (part of) the difference:

$$D(U) = \frac{m(b \leftarrow a \text{ on } U) - m(b)}{\Delta m}$$

**Noising.** We compute on a, and force U to take its value from b. If the decision moves down toward that of b, U is **necessary**:

$$N(U) = \frac{m(a) - m(a \leftarrow b \text{ on } U)}{\Delta m}$$

Both are **shares of Δm**. They equal 100% if the intervention moves entirely from one decision to the other, 0% if it changes nothing, and they are negative if it pushes in the opposite direction.

Example on the pair `sky` (a single pair), with m(a) = 9.904, m(b) = 1.021 and Δm = 8.883. For the unit "attention 10 at the markers":

- denoising: m(b ← a) = 1.021 + 0.720 × 8.883 = 7.42, so D = 72%;
- noising: m(a ← b) = 9.904 − 0.602 × 8.883 = 4.56, so N = 60%.

The code computes both directions in `effect` (`interventions.py`, line 194).

### Why D and N differ

Two small models with two binary inputs x and y, with a: x = y = 1 and b: x = y = 0.

| Model | m(a) | m(b) | D(x): b with x = 1 | N(x): a with x = 0 |
|---|---|---|---|---|
| **OR**: m = max(x, y) | 1 | 0 | max(1, 0) = 1, so D = 100% | max(0, 1) = 1, so N = 0% |
| **AND**: m = min(x, y) | 1 | 0 | min(1, 0) = 0, so D = 0% | min(0, 1) = 0, so N = 100% |

- In the **OR**, x is sufficient, but it is not necessary, because y does the same thing. This is **redundancy**.
- In the **AND**, x is necessary, but it is not sufficient, because y is also needed. This is a **serial** mechanism.

The model exhibits both situations. On `sky`, restoring the output of MLP 0 at the modified token restores 88% of Δm, but neutralizing it there only loses 1.5%. The embedding of the word "blue" indeed remains in the stream, and the following layers read it again: this is the OR case. The README shows that this is common in the lower layers.

---

## 6. Units: a component at a position role

**The components** (`instrument.components`, line 212) are the 36 things that write into the stream:

- the mixer and the MLP of each of the 16 trunk layers (32);
- the attention and the MLP of each of the 2 head layers (4).

**The roles** (`role`, `interventions.py`, line 64) are the same as in step 2: `modifiés` (modified tokens), `contexte` (context), `question`, `options`, `marqueurs` (markers), `délimiteurs` (delimiters). Each position has exactly one role: the roles form a **partition** of the positions, checked by `verify.py`.

**A unit** is a component taken at the positions of a role, for example `trunk.10.attn@marqueurs`. We also measure each component at all its positions (`@toutes`, "all"). The 36 components × 6 roles give the **216 units** of the **universe** (`universe`, line 216). Together, they cover each component at each position, once.

**The heads.** A trunk attention computes 16 heads, places their outputs end to end in a vector `z` of 16 × 64 numbers, then applies a linear output projection without bias. Head h occupies columns 64h to 64(h + 1) of `z`. Replacing this block is exactly equivalent to replacing what the head writes, since the projection is linear ([step 2, section 11](../step_2/noob-en.md#11-splitting-an-attention-into-heads-exactly)). The list of the 96 heads and their columns is built by `instrument.heads` (line 233). The heads of the decision head are not separated: PyTorch's `MultiheadAttention` does not expose their output.

---

## 7. The entry point: copying the trunk loop

Here, simplified, is the model's trunk loop (`Trunk.forward`, file `encoder.py` of the model):

```python
for layer in self.layers:
    x = layer.operator_norm(h)
    x = layer.self_attn(x, ...)      # or layer.conv(x, ...)
    h = h + x
    h = h + layer.feed_forward(layer.ffn_norm(h))
```

The residual stream is the local variable `h`. A hook attaches to a **module**, not to a variable. It can read `h` when `h` enters `operator_norm`, and replace what enters `operator_norm`. But the addition `h + x` still uses the old `h`, which the hook did not touch. Replacing the stream with a hook therefore only replaces the input of the normalization, not the stream itself.

The solution is to **copy the loop**, identically, into `instrument.trunk` (line 261), with a call `at(name, value)` at each named point:

```python
h = at(f"trunk.{i}.resid_pre", h)                          # line 292
x = at(f"trunk.{i}.mixer_out", x)                          # line 300
h = at(f"trunk.{i}.resid_mid", h + x)                      # line 302
x = at(f"trunk.{i}.mlp_out", layer.feed_forward(...))      # line 304
```

`at` receives the name of the point and its value, and returns the value to use for the rest of the computation:

- the same one, for a simple read (`keep`, line 256, or `record`);
- another one, for an intervention (`run`, `interventions.py`, line 165).

The operations are performed in the same order as in the original: the roundings are therefore the same, and `verify.py` checks that the copy reproduces the API bit for bit.

The points located **inside** a module are still reached by hooks that call the same `at` (`attach`, line 312):

- the input `z` of the output projection of the trunk attentions (the heads);
- the outputs of the attention and of the MLP of the decision head, as well as the stream at the input and output of its layers;
- the states at the markers, input of the scorer.

**The case of `head.{j}.resid_mid`.** In the PyTorch layer of the head, the stream after attention is used twice, `x = x + ff(norm2(x))`, exactly like `h` in the trunk. The pre-hook placed on `norm2` only replaces the input of `norm2`. The check of section 9 revealed it: replacing this point did not give back the metric of the other input. It is therefore declared **read-only** (`read_only_points`, line 190), and `run` refuses to replace it (line 168). Reading it remains exact.

---

## 8. Applying an intervention: the mask and `torch.where`

An intervention is described by a list of triplets (point, positions, columns). `masks_of` (`interventions.py`, line 130) translates it into a **mask**: an array of booleans with the shape of the point, true where we replace.

`torch.where(masque, source, courant)` (mask, source, current) then chooses, cell by cell, the source value if the mask is true, and the current value otherwise (line 176). It is a selection, with no computation at all, and therefore exact.

Example on 4 positions × 3 dimensions, replacing position 1:

```
current (b)        source (a)         mask               result
[1 1 1]            [1 1 1]            [F F F]            [1 1 1]
[2 2 2]            [9 9 9]            [T T T]            [9 9 9]
[3 3 3]            [3 3 3]            [F F F]            [3 3 3]
[4 4 4]            [4 4 4]            [F F F]            [4 4 4]
```

For a head, the mask only covers its block of columns. Several units on the same point add up: their masks are combined.

---

## 9. Proving that an intervention is exact

A wrong intervention would give wrong effects without saying so. `check_pair` (`verify.py`, line 53) therefore performs three checks, bit for bit.

1. **With the current value (identity)**: we replace a point with its own value (line 75). Nothing must change. This proves that the mechanism itself (hooks, `at`, `torch.where`) does not disturb the computation.
2. **On a complete cut**: we replace an entire cut with its value in the other input (line 83). The whole rest of the computation depends only on the cut, so we must obtain exactly the metric of the other input. This proves that the replacement really reaches the rest of the computation. It is this check that revealed the case of `head.{j}.resid_mid` (section 7).
3. **On the entire universe**: we replace the 216 units at the same time (line 91). This is not a cut, since the embedding is not replaced, and yet we must obtain exactly the metric of the other input. Here is why, for a computation on a where everything receives the value from b:

```
                 modified position p                marker position
embedding        e_a(p)  ≠  e_b(p)                  e(<mask>), the same in a and b
+ conv 0         ← value from b                     ← value from b
+ MLP 0          ← value from b                     ← value from b
  ...              ...                                ...
+ MLP head.1     ← value from b                     ← value from b
final state      differs from b                     e(<mask>) + same outputs, in the same order
                                                    = state of b, bit for bit
```

The scorer only reads the markers, so the metric is exactly that of b. This check proves that the 216 units cover everything the decision reads.

---

## 10. The exact shortcut

If the source value is **bit-identical** to the current value, the replacement changes nothing. The first replaced point receives its own value, so everything that follows is unchanged, and so on. The effect is then exactly 0, and we do not redo the pass (`unchanged`, line 155; `patched`, line 182).

"Bit-identical" is stricter than "equal". In floating point, 0.0 and −0.0 are equal for `==`, but their bits differ (`0x00000000` and `0x80000000`). `same_bits` (line 150) therefore compares the **bits**: `view(torch.int32)` reinterprets the 4 bytes of each float32 as an integer, without conversion.

The shortcut was only used for 8% of the interventions. The trunk has no causal mask (each position reads all the others) and its convolution is centered: from attention 2 onward, the difference between a and b reaches all positions, and nothing is identical anymore.

---

## 11. Tracing the residual stream

We can also intervene on the residual stream itself, at the input of each layer. There are 17 **traced cuts** (`traced_cuts`, line 203): the inputs of layers 0 to 15 and the output of the trunk.

- **A cell** is a cut at one position. `effects.py` (`pair_effects`, line 36) measures D and N for each cell, then for each cut at each role.
- **Reading a row.** For the selection, the row of layer 9 reads "modified 8%, question 62%" in D. It reads as follows: at the input of layer 9, restoring the stream of the modified tokens alone now restores only 8% of Δm, whereas restoring that of the question restores 62%. The difference has therefore been moved toward the question by what precedes, that is, layer 8 and its attention.
- **Check.** At cut 0, the stream is the embedding. Restoring the modified tokens there gives back exactly the input a: D = 100% exactly, in all pairs.
- **The D values do not add up.** At the input of layer 8, D equals 77% for the modified tokens and 35% for the question: the sum exceeds 100%. Restoring the modified tokens indeed lets attention 8 read them again and redo the transfer. Conductance, on the other hand, divides Δm among the positions: its shares sum to 100% on a cut (completeness). The two therefore do not measure the same thing.

---

## 12. Normalizing by Δm, summarizing with the median

Dividing by Δm makes the pairs comparable: 50% means "half of the difference", whatever its size. But when Δm is small, a small variation of the metric becomes a large share.

For `age`, Δm = −0.069. A variation of 0.56 in the metric, in the direction of Δm, already equals 816% of Δm. The plan keeps these pairs in the sets. The summaries therefore use the **median** (the middle value of the sorted list), which an extreme value does not move:

```
values    : 72%, 75%, 80%, 84%, 816%
mean      : 225%       median : 80%
```

---

## 13. Sets: necessity and sufficiency

We then test **sets** of units H, taken from the universe of 216 (`set_measures`, `interventions.py`, line 235). Everything is computed on a.

- **Necessity** $N(H)$: all units of H receive their value from b. This is the noising of the set.
- **Sufficiency** $S(H) = \frac{m(a \leftarrow b \text{ on the complement of } H) - m(b)}{\Delta m}$: it is all the units **outside** H, the **complement**, that receive their value from b. Only H and the input embedding still see the difference. If H carries the whole mechanism, the decision of a is preserved and S equals 100%.

Two limiting cases, verified by the universe check of section 9:

- H empty: the complement is the entire universe, the metric is m(b) and S = 0;
- H = the entire universe: nothing is replaced and S = 100%.

**Reproduction and inversion rates.** On the pairs whose decision flips, we count:

- the share where H alone preserves the decision of a (the sign of the metric of the "complement replaced" computation);
- the share where neutralizing H gives the decision of b.

**Why a set can be necessary without being sufficient.** The difference follows a chain:

```
modified tokens ──(layers 0 to 7)──▶ question ──(attention 8)──▶ … ──(attention 10)──▶ markers ──▶ decision
└──────────── outside H2: receives b for S(H2) ─────────────┘    └──────────── H2 ────────────┘
```

H2 contains the end of the chain. Neutralizing it cuts everything: N ≈ 100%. But to measure S(H2), the beginning of the chain receives its value from b: when H2 reads the stream again, the difference is carried there only by the raw embedding of the modified tokens. S ≈ 0. This is the AND case of section 5, at the scale of a set.

**Necessity saturates.** The decision is read at the markers. Any set that contains the last writes at the markers is therefore "necessary": `head.0.mlp@marqueurs` alone already has a median necessity of 89%. This is why sufficiency is the measure that discriminates between sets.

---

## 14. Specificity: comparing to chance

A set of 8 units that has N = 100%: is that remarkable? It depends on what 8 units taken at random give.

`random_sets` (`interventions.py`, line 265) draws 100 sets of the same size, among the units **outside** H. The draw uses a pseudo-random generator initialized with a **seed** (0): the same sets come out at each run, and they are the same for all pairs. We measure the necessity of each one, then the **empirical p-value** (`circuits.py`, line 68):

$$p = \frac{1 + \#\{R : N(R) \geq N(H)\}}{101}$$

- If 2 random sets out of 100 do at least as well as H, p = 3/101 ≈ 0.030.
- If none does as well, p = 1/101 ≈ 0.0099, the smallest possible value. The "+ 1" counts H among the sets: with 100 draws, we cannot claim better than 1 in 101.

Conventional reading: p ≤ 0.05 means that H does better than 95% of the random sets.

**Be careful about what is being compared.** The random sets are drawn outside H. For H3, made of the 77 most necessary units, they are therefore drawn among the 139 weakest: its specificity is partly built in.

---

## 15. The share of the model

`coverage` (line 230) counts the cells (component, position) covered by H, relative to all cells, that is, 36 × L.

For a sequence of 40 positions, there are 1,440 cells. The unit `trunk.8.attn@question` covers 5 of them if the question has 5 tokens. H2 covers about 2.5% of the model, and H3 about 31%.

It is a measure of size: an explanation that covers the whole model explains nothing.

---

## 16. Writing the hypotheses before the results

If we choose a hypothesis **after** seeing the results, and then evaluate it on those same results, it will always look good. Example: among 216 units, the one with the best effect on 16 pairs was favored partly by the chance of these 16 pairs. On new pairs, it will on average do worse. This is **selection bias**, or **overfitting**.

The step protects itself against it in three ways.

- **Pre-registration.** H2, the predictions P1 to P4 and the rule that will choose H3 were written in the plan and in `hypotheses.py` before the first intervention result. The code that evaluates them contains none of their values.
- **Two sets of pairs** (`cases.py`). The **selection** set takes the 16 pairs of step 2, which were used to formulate the hypotheses and on which H3 is chosen. The **test** set has 19 new pairs, in other domains, written before any result. They were used for nothing other than evaluation.
- **We keep everything.** All the aligned pairs that were written are kept, including those that "work badly" (`fridge`, which goes in the wrong direction).

The README measures this bias on H3: its median sufficiency is 80% on the selection set, where it was chosen, and 72% on the test set.

---

## 17. H3: a set chosen by a rule

H3 is built from the measured effects, but by a rule fixed in advance (`circuits.py`):

1. We rank the 216 units by decreasing median N on the selection set, ties being broken by median D (`ranking`, line 44).
2. For each k, we take the first k units and measure N(k) and S(k) on each pair (`curves`, line 52).
3. H3 is the shortest prefix of the ranking whose median sufficiency on the selection set reaches 80% (line 100). It always exists, since S(216) = 100%.

The **S(k) curve** tells the story of the mechanism. S stays almost zero up to 32 units, then rises sharply between 40 and 77. As long as a link of the chain is missing, the difference does not pass: this is again the AND case.

---

## 18. The predictions and their verdict

A **prediction** is a quantified claim, written before the result, that the measurements can **refute**. For example, P2: "at the input of layer 11, restoring the markers restores at least 50% of Δm".

`hypotheses.PREDICTIONS` describes them as data: the type of test, the cuts, the roles and the threshold. `evaluate` (`report.py`, line 154) evaluates them on each set, as a median over the relevant pairs.

A prediction confirmed on both sets, and in particular on the test set, is an established fact for these pairs. A refuted prediction would also have been a result: it would have said that the attribution had been wrong.

---

## 19. Attribution versus intervention

The step recomputes the conductance of step 2 with the duplicated code (`attribution.py`), on the same objects as the interventions (`by_units`, `conductance.py`, line 65).

The only difference from step 2 is the way the interpolated embedding is imposed. It goes through `at` at the point `trunk.0.resid_pre` (`attribution.py`, line 42), which is the embedding. The rest is identical: path, trapezoidal rule, adaptive number of steps ([step 2, section 9](../step_2/noob-en.md#9-the-trapezoidal-rule-and-the-number-of-steps)).

`report.py` then compares, pair by pair, the conductance C and the effect (N or D) of the same objects:

- **sign agreement** (`compare`, line 205): the share of elements where C and the effect have the same sign. It only covers elements whose two values both exceed 1e-4 in metric units, because below that the sign is just noise;
- **Spearman's correlation** between C and the effect;
- **top-10 recall** (`top_recall`, line 219): among the 10 elements with the largest |effect|, how many are also among the 10 with the largest |conductance|. This is the practical question: if we only intervened on the top 10 according to attribution, what share of the true strong effects would we find?

A component that has a conductance but no intervention effect is an **attribution artifact**. The README identifies four of them, in the lower layers.

---

## 20. Counterfactual localization

For each pair, `localization` (`report.py`, line 186) identifies two cuts:

- **"leaves"** (« quitte »): the first cut where restoring the modified tokens alone restores less than 50% of Δm. Before it, the rest of the computation still reads the modified tokens. After it, the difference is elsewhere;
- **"reaches"** (« atteint »): the first cut where restoring the markers alone restores at least 50%.

We compute the same landmarks with conductance (shares of Δm instead of D), then measure the gap in number of cuts. The mixers that precede these cuts are those where the divergence leaves the modified tokens (in median, attention 8) and those where it reaches the markers (in median, attention 10).

---

## 21. The output files and how to read them

| File | Content |
|---|---|
| `outputs/verify_report.json` | For each pair: metrics, Δm, inversion, role sizes, and the result of each exactness check. The criteria. |
| `outputs/effects/<id>.json` | For one pair: D and N of each unit (`units`, for example `"trunk.10.attn@marqueurs"`), of each cell (`cells[coupe]["D"][position]`) and of each cut × role (`cut_roles`), with the tokens and the roles of the positions. |
| `outputs/conductance/<id>.json` | The same objects in conductance, as a share of Δm, with the number of steps and the completeness of each cut. |
| `outputs/circuits.json` | The ranking of the 216 units, the N(k) and S(k) curves of each pair and their medians, the size of H3, and for H2 and H3 the measurements of each pair (including the 100 random N values). |
| `outputs/validation.md` | The readable summary: sets, predictions, tracing, localization, rankings, comparisons, sets of units, criteria. |
| `outputs/validation.json` | The same results, for step 4. |

To read `validation.md`:

- **a tracing row**, for example `trunk.11 (entrée) | -2 % | -1 % | +13 % | +31 % | +65 % | +8 %` ("entrée" = input) in D on the selection set, reads as follows: at the input of layer 11, restoring the markers alone restores 65% of Δm, and restoring the option texts alone restores 31%;
- **a set row**, for example `H2 | 8 | test | +100 % | +0 % | 0% | 100% | 0.010 | 18/19 | +10 % | 2.5% |`, reads as follows:
  - on the test set, neutralizing the 8 units of H2 removes the whole difference (median N 100%), but H2 alone preserves none of it (median S 0%);
  - H2 alone reproduces none of the inversions, and neutralizing it cancels all of them;
  - its necessity exceeds that of the random sets in 18 pairs out of 19 (p ≤ 0.05), and a random set of 8 units only loses 10% of Δm in median;
  - H2 covers 2.5% of the model's cells.

---

## 22. The files of the step

| File | What to look at |
|---|---|
| `cases.py` | The two sets, `SELECTION` and `TEST`, plain data. |
| `hypotheses.py` | H2, `PREDICTIONS`, `SUFFICIENCY_TARGET`, `RANDOM_SETS`, `SEED`: everything that was fixed in advance. |
| `instrument.py` | `trunk` (line 261, the copied loop with `at`), `attach` (line 312, the hooks), `forward` (line 355), `cut_points`, `read_only_points`, `traced_cuts`, `components`, `heads`. |
| `interventions.py` | `record` and `prepare` (source values), `masks_of` and `run` (the intervention), `same_bits` and `unchanged` (exact shortcut), `effect` (D and N), `universe`, `set_measures`, `random_sets`. |
| `attribution.py` | `path_pass` (line 30, the embedding interpolated through `at`), `integrate` (line 92, the trapezoids). |
| `verify.py` | `check_pair` (line 53): the six checks, then the criteria in `main`. |
| `effects.py` | `pair_effects` (line 36): all the individual interventions of a pair. |
| `conductance.py` | `attribute` (line 42, adaptive N), `by_units` (line 65). |
| `circuits.py` | `ranking`, `curves`, `measure_set`, then the choice of H3 and the measurements in `main`. |
| `report.py` | `evaluate`, `localization`, `compare`, `top_recall`, `set_summary`, then the summary and the criteria in `main`. |

---

## Glossary

- **AND (serial mechanism)** — Situation where several elements are all necessary and none is sufficient alone.
- **Attribution artifact** — Component that has a notable conductance but no effect when we intervene on it.
- **Bit-identical** — Same bits in each floating-point number; stricter than the `==` equality (0.0 and −0.0).
- **Cell of the residual stream** — The residual stream at one cut and one position.
- **Complement** — All the units of the universe that are not in H.
- **Component** — What writes into the residual stream: mixer or MLP of a trunk layer, attention or MLP of a head layer (36 in total).
- **Counterfactual localization** — Cuts where the difference leaves the modified tokens and reaches the markers, identified by intervention.
- **Counterfactual value** — Value of the same point, at the same positions, during the computation on the other input of the pair.
- **Denoising (D)** — Computation on b where a unit receives its value from a: share of Δm restored. Measures the sufficiency of a unit.
- **Empirical p-value** — $(1 + \#\{N(R) \geq N(H)\}) / 101$: share of the sets (random ones and H) that do at least as well as H.
- **Exact shortcut** — Zero effect, without redoing the pass, when the source value is bit-identical to the current value.
- **H2** — The hypothesis of step 2: 8 units, fixed before any result.
- **H3** — The set chosen by the rule: the shortest prefix of the causal ranking whose median sufficiency on the selection set reaches 80%.
- **Intervention** — Replacement of an intermediate value during the computation, to observe its effect.
- **Inversion rate** — Share of the pairs with inversion where neutralizing H gives the decision of b.
- **Mask** — Array of booleans, with the shape of a point, true where we replace.
- **Median** — Middle value of a sorted list; not very sensitive to extreme values.
- **Named point** — Place in the computation where `at(name, value)` is called, by the copied loop or by a hook.
- **Necessity N(H)** — Share of Δm lost when all the units of H receive their value from b.
- **Noising (N)** — Computation on a where a unit receives its value from b: share of Δm lost. Measures necessity.
- **OR (redundancy)** — Situation where several elements do the same thing: each one is sufficient, none is necessary.
- **Prediction** — Quantified claim, written in advance, that the measurements can refute.
- **Pre-registration** — Writing down the hypotheses, predictions and rules before any result.
- **Random set** — Set of units drawn at random, of the same size as H and outside H, to judge specificity.
- **Read-only (point)** — Point that can be read exactly but not replaced by a hook (`head.{j}.resid_mid`).
- **Reproduction rate** — Share of the pairs with inversion where H alone preserves the decision of a.
- **Seed** — Number that initializes a pseudo-random generator: same seed, same draws.
- **Selection bias** — Optimism of a measurement made on the data that were used to choose what is measured.
- **Selection set, test set** — Pairs that are used to formulate and choose the hypotheses, and new pairs that are used only to evaluate them.
- **Share of the model** — Cells (component, position) covered by a set, out of 36 × L.
- **Source value** — Value recorded during an ordinary pass, copied in during an intervention.
- **Specificity** — Comparison of the necessity of H with that of random sets of the same size.
- **Sufficiency S(H)** — Share of Δm preserved when all the units outside H receive their value from b.
- **Top-10 recall** — Share of the 10 largest intervention effects that are also among the 10 largest conductances.
- **Traced cut** — One of the 17 cuts of the residual stream where we intervene position by position: input of layers 0 to 15 and output of the trunk.
- **Unit** — A component (or a head) taken at the positions of a role, for example `trunk.10.attn@marqueurs`.
- **Universe** — The 216 "component × role" units, which cover each component at each position once.
