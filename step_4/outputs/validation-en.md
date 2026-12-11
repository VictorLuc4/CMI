# Step 4 — validation

## Predictions

### P1

Among the units of H3, head.0.mlp@marqueurs has the largest direct effect N towards the decision.

Pairs: 11. Verdict: confirmed.

```
{
  "pairs": 11,
  "holds": true,
  "best": "head.0.mlp@marqueurs",
  "id": "P1"
}
```

### P2

On the pairs where the context changes, the edge from attention 8 at the question to attention 10 at the markers has a larger D than the same edge starting from the modified tokens.

Pairs: 9. Verdict: confirmed.

```
{
  "pairs": 9,
  "holds": true,
  "values": {
    "trunk.8.attn@question -> trunk.10.attn@marqueurs": 0.07454615815187722,
    "trunk.8.attn@modifiés -> trunk.10.attn@marqueurs": 0.044709977286367
  },
  "id": "P2"
}
```

### P3

Among the heads of attention 10, head 6 has the largest D on the edge that goes from the head, at the markers, to head.0.mlp@marqueurs.

Pairs: 11. Verdict: refuted.

```
{
  "pairs": 11,
  "holds": false,
  "best": "trunk.10.attn.h11@marqueurs -> head.0.mlp@marqueurs",
  "expected": "trunk.10.attn.h6@marqueurs -> head.0.mlp@marqueurs",
  "id": "P3"
}
```

### P4

The greedy circuit reaches 80% median sufficiency on the selection with strictly fewer units than H3.

Pairs: 16. Verdict: refuted.

```
{
  "pairs": 16,
  "holds": false,
  "units": 200,
  "H3_units": 77,
  "median_S": 0.8102705442084677,
  "id": "P4"
}
```

## Criteria

- [x] exactness (verify.py)
- [x] circuit chosen on the selection and median sufficiency at the threshold, or whole universe
- [x] the recomputed sufficiency equals that of the search
- [x] specificity measured, or undefined because the circuit exceeds half of the units
- [x] D and N finite for each edge of the rule, on each pair
- [x] modified tokens computed, and edge from the modified input to the decision
- [x] JSON graph and human reading written
- [x] predictions P1 to P4 evaluated
