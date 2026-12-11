# Étape 4 — validation

## Prédictions

### P1

Parmi les unités de H3, head.0.mlp@marqueurs a le plus grand effet direct N vers la décision.

Paires : 11. Verdict : confirmée.

```
{
  "pairs": 11,
  "holds": true,
  "best": "head.0.mlp@marqueurs",
  "id": "P1"
}
```

### P2

Sur les paires où le contexte change, l'arête de l'attention 8 à la question vers l'attention 10 aux marqueurs a un plus grand D que la même arête partie des tokens modifiés.

Paires : 9. Verdict : confirmée.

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

Parmi les têtes de l'attention 10, la tête 6 a le plus grand D sur l'arête qui va de la tête, aux marqueurs, vers head.0.mlp@marqueurs.

Paires : 11. Verdict : réfutée.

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

Le circuit glouton atteint 80 % de suffisance médiane sur la sélection avec strictement moins d'unités que H3.

Paires : 16. Verdict : réfutée.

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

## Critères

- [x] exactitude (verify.py)
- [x] circuit choisi sur la sélection et suffisance médiane au seuil, ou univers entier
- [x] la suffisance recomputée égale celle de la recherche
- [x] spécificité mesurée, ou indéfinie parce que le circuit dépasse la moitié des unités
- [x] D et N finis pour chaque arête de la règle, sur chaque paire
- [x] tokens modifiés calculés, et arête de l'entrée modifiée vers la décision
- [x] graphe JSON et lecture humaine écrits
- [x] prédictions P1 à P4 évaluées
