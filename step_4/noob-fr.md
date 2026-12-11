# Étape 4 — Les concepts expliqués

Ce document s'adresse à un ingénieur qui découvre les réseaux de neurones et l'interprétabilité. Il explique, dans l'ordre, tout ce qu'il faut pour comprendre le code de l'étape 4 et son [README.md](README.md).

Il suppose lus les `noob-fr.md` des étapes [0](../step_0/noob-fr.md), [1](../step_1/noob-fr.md), [2](../step_2/noob-fr.md) et [3](../step_3/noob-fr.md). Les notions qui en viennent sont rappelées en quelques phrases, avec un lien vers leur explication complète.

Un glossaire figure à la fin.

---

## 1. Ce que fait l'étape 4, en une phrase

L'étape 3 a mesuré ce que **chaque composant**, pris seul ou en ensemble, fait à la décision. L'étape 4 relie ces composants : elle choisit un **circuit**, puis mesure les **chemins** qui vont de l'un à l'autre, depuis les tokens de l'entrée jusqu'à la décision.

---

## 2. Ce qu'il faut avoir en tête

- **La métrique** $m = z_\text{true} - z_\text{false}$, et $\Delta m = m(a) - m(b)$ pour une paire de deux entrées ([étape 2, section 4](../step_2/noob-fr.md#4-la-paire-contrefactuelle)).
- **Le flux résiduel** est la somme de l'embedding et de tout ce que les composants y écrivent ([étape 1, section 3](../step_1/noob-fr.md#3-le-flux-résiduel--le-tableau-blanc-partagé)).
- **Une unité** est un composant pris aux positions d'un rôle : `trunk.10.attn@marqueurs`. Il y en a 216 ([étape 3, section 6](../step_3/noob-fr.md#6-les-unités--un-composant-à-un-rôle-de-position)).
- **Nécessité et suffisance d'un ensemble.** Neutraliser H, c'est N(H). Ne garder que H, c'est S(H). H2 est nécessaire et ne suffit pas. H3, 77 unités, atteint 80 % de suffisance médiane sur la sélection ([étape 3, section 13](../step_3/noob-fr.md#13-les-ensembles--nécessité-et-suffisance)).
- **La valeur contrefactuelle** est la valeur du même point sur l'autre entrée. On la recolle avec `torch.where`, qui est une sélection exacte ([étape 3, section 8](../step_3/noob-fr.md#8-appliquer-une-intervention--le-masque-et-torchwhere)).
- **La médiane** résume les paires sans se laisser emporter par un petit $\Delta m$ ([étape 3, section 12](../step_3/noob-fr.md#12-normaliser-par-δm-résumer-par-la-médiane)).

---

## 3. Pourquoi un ensemble ne suffit pas à dire le mécanisme

H3 est un sac de 77 unités. On sait que, ensemble, elles portent la différence. On ne sait pas **qui lit qui**.

Trois lectures restent ouvertes à la fin de l'étape 3 :

- les 77 unités sont vraiment toutes nécessaires, parce que le signal est réparti ;
- le préfixe du classement par nécessité en a gardé qui ne servent pas à la suffisance : la nécessité sature dès qu'on touche les dernières écritures aux marqueurs ;
- deux unités du sac peuvent faire le même travail (le cas OU) ou se passer le relais (le cas ET).

L'étape 4 répond par deux objets.

- **Le circuit** est l'ensemble choisi par la suffisance, pas par un préfixe de la nécessité. Il n'est plus court que si la règle en trouve un. Sur cette étape, elle ne l'a pas trouvé : le seuil de 80 % n'est atteint qu'à 200 unités. Le détail est dans le [README](README.md).
- **Le graphe** dit, pour chaque couple d'unités, ce que change la décision quand la seconde ne voit la première que par un chemin isolé.

---

## 4. Un chemin, sur un tout petit calcul

Reprenons un calcul à deux écritures. L'embedding $e$ entre. Le composant A écrit $a$. Le composant B, qui lit $e + a$, écrit $b$. La décision lit $e + a + b$.

```
e ──▶ A écrit a ──▶ B lit e+a et écrit b ──▶ décision lit e+a+b
```

Remplacer toute la sortie de A, comme à l'étape 3, mélange deux choses : ce que B en fait, et ce que la décision lit directement dans $a$, sans passer par B. L'intervention de chemin sépare les deux.

**Le chemin A → B.** On donne à A sa valeur de l'autre entrée. On **fige** tout ce qui est avant B, sauf A. B se recalcule, et tout ce qui suit B aussi. B est le seul à réagir à A. Le changement de la décision est l'effet du chemin A → B.

**Le chemin A → décision.** On donne à A sa valeur de l'autre entrée, et on fige **tout** le monde, y compris B. La décision ne voit que l'écriture brute de A, ajoutée au flux. Si A écrit loin des marqueurs et que personne ne transporte cette écriture, l'effet direct est nul : le scorer ne lit que les marqueurs.

Dans le code, les deux sont le même mécanisme. Le second est le cas où le récepteur est le nœud `décision` (`paths.py`, ligne 181) : tout composant est alors figé.

---

## 5. Les trois sortes de nœuds

`bind` (`paths.py`, ligne 52) construit les nœuds d'une paire. Les noms sont les mêmes pour toutes les paires. Les positions, elles, sont calculées sur la paire.

| Nœud | Ce qu'il désigne |
|---|---|
| `entrée@modifiés` | L'embedding aux positions dont le token diffère entre a et b. |
| `entrée@question`, et les quatre autres rôles | L'embedding à ces positions. Si le texte y est le même dans a et b, les deux embeddings sont identiques au bit près. |
| `trunk.10.attn@marqueurs` | Ce que l'attention 10 écrit aux marqueurs. |
| `trunk.10.attn.h6@marqueurs` | La même chose, pour la seule tête 6. |
| `décision` | La métrique. Ce nœud ne écrit rien. Il est après tout le monde. |

L'ordre des nœuds est celui du calcul (`structure`, ligne 29). Une tête a le **même** ordre que son attention : aucune arête ne relie deux têtes de la même couche, parce qu'elles ne se lisent pas. Une arête à rebours est refusée (ligne 139).

---

## 6. Ce que l'intervention remplace, et ce qu'elle fige

On calcule sur une entrée, appelée la **base**. L'autre entrée fournit la **source**.

Pour l'arête S → R (`path_run`, ligne 132) :

1. S reçoit la source, **à ses positions seulement**. Une tête ne reçoit la source que dans son bloc de colonnes de `z` (ligne 158).
2. Tout composant situé avant R, autre que S, rend sa valeur de base. Il a beau recalculer, on jette ce calcul et on remet la valeur enregistrée (ligne 182). C'est le **figeage** : la modification de S ne peut pas passer par lui pour atteindre R.
3. R se recalcule. On ne garde son nouveau calcul qu'à ses positions ; ailleurs, il reste à la base (ligne 172).
4. Après R, plus rien n'est figé (ligne 184). La suite du modèle réagit à ce que R vient d'écrire, et la métrique bouge.

`paste` (ligne 109) fait la sélection avec `torch.where`. C'est le même outil qu'à l'étape 3 : pas un calcul, une copie case par case.

Les deux directions portent les mêmes noms qu'à l'étape 3 (`path_effect`, ligne 197) :

$$D = \frac{m(\text{base } b,\ \text{source } a) - m(b)}{\Delta m}, \qquad N = \frac{m(a) - m(\text{base } a,\ \text{source } b)}{\Delta m}.$$

D dit quelle part de $\Delta m$ ce chemin suffit à restaurer. N dit quelle part est perdue quand ce chemin reçoit la valeur de b.

**Ces parts ne s'additionnent pas.** Le chemin A → B contient déjà tout ce que la suite du modèle fait de B. Le chemin A → C, si C est après B, contient une partie des mêmes effets. On ne demande pas aux arêtes de sommer à $\Delta m$. La quantité qui se compare au seuil de 80 % reste la suffisance de l'**ensemble**, celle de l'étape 3.

---

## 7. Le raccourci exact

Si la source de S est identique au bit près à sa valeur de base, le premier remplacement ne change rien, donc rien de ce qui suit ne change (`sender_noop`, ligne 114). L'effet vaut 0 et l'on ne refait pas la passe (`path_metric`, ligne 189).

C'est le cas, par exemple, de `entrée@question` sur une paire dont la question est la même des deux côtés : les embeddings de ces positions sont les mêmes nombres. `verify.py` ne s'en sert pas. Il force la passe (`path_run`) pour prouver que le mécanisme lui-même, hooks compris, redonne la métrique quand on remplace une valeur par elle-même.

Un contrôle plus fort : l'arête directe de n'importe quel rôle d'entrée vers la décision, avec la valeur de l'**autre** entrée, redonne aussi la métrique au bit près. Le scorer ne lit que les marqueurs. Partout ailleurs, changer l'embedding sans laisser les composants réagir ne l'atteint pas. Aux marqueurs, le token est le même dans les deux entrées, donc l'embedding aussi.

---

## 8. Pourquoi figer n'est pas la même chose que neutraliser

À l'étape 3, neutraliser une unité, c'est remplacer sa sortie par celle de b et **laisser tout le monde recalculer**. L'effet se propage partout.

Sur un chemin, on empêche cette propagation, sauf à travers R. Un petit schéma :

```
neutraliser A          A reçoit b, B recalcule, C recalcule     l'effet part dans tous les sens
chemin A → C           A reçoit b, B est figé à a, C recalcule   l'effet n'arrive à C que par le flux
chemin A → décision    A reçoit b, B et C sont figés             l'effet est l'écriture brute de A
```

Le figeage remet la valeur **enregistrée** lors d'une passe ordinaire, pas une valeur inventée. `replay` (`verify.py`, ligne 40) vérifie que réinjecter toutes ces valeurs redonne la métrique au bit près : la copie est fidèle.

---

## 9. Le circuit : la règle gloutonne

H3 a été obtenu en prenant le **préfixe** du classement par nécessité : les 77 premières unités, y compris celles qui n'aident pas la suffisance mais qui se trouvent avant la 77e.

La règle de cette étape (`circuit.py`, `greedy`, ligne 72) ne suit pas ce préfixe.

1. On part de l'ensemble vide. Son complément est l'univers entier, donc sa suffisance vaut 0.
2. On essaie chaque unité restante. On garde celle qui donne la plus grande suffisance **médiane** sur les 16 paires de sélection. À suffisance égale, on prend la plus grande nécessité médiane, puis le nom le plus petit, pour que le choix soit le même à chaque exécution.
3. On s'arrête quand la médiane atteint 80 %, le même seuil que H3 (`SUFFICIENCY_TARGET` dans `hypotheses.py`, ligne 142).

La suffisance d'un essai est exactement celle de l'étape 3 (`sufficiency`, ligne 35) : on calcule sur a, et tout ce qui n'est pas dans l'ensemble reçoit la valeur de b.

Deux conséquences, à lire telles quelles.

- Ce n'est pas un plus petit ensemble prouvé. C'est une règle. Un autre ordre d'ajout pourrait faire mieux. Le code ne le cache pas.
- Si aucune unité, ajoutée seule, ne bouge la suffisance, la règle ajoute quand même la moins mauvaise, et continue. Les premiers pas peuvent donc avoir une suffisance nulle. C'est le cas ET : tant qu'il manque un maillon, le chemin ne passe pas.

Le circuit est **figé** avant d'être mesuré sur le test. Les 19 paires de test n'ont pas voté. Sur les 16 paires de sélection, la suffisance médiane reste sous 5 % pendant les 160 premiers ajouts. Elle atteint 81 % à la 200e unité. Ajouter l'unité qui aide le plus, une par une, ne trouve donc pas un petit ensemble.

---

## 10. H3 reste dans la pièce, mais il ne choisit pas

La liste des 77 unités est recopiée dans `hypotheses.py` (ligne 15), avant toute mesure de l'étape. Elle sert à deux choses.

- **Comparer.** Le même code mesure N, S, la reproduction, l'inversion, la spécificité et la part du modèle, pour le circuit et pour H3.
- **Regarder ce qui a été écarté.** Chaque unité de H3 absente du circuit a tout de même ses arêtes vers les unités du circuit situées plus tard, et vers la décision (`planned_edges`, ligne 237). Si ces arêtes sont nulles, l'unité écartée ne portait pas de chemin direct. Si elles ne le sont pas, elle portait un chemin que la suffisance de l'ensemble n'exigeait pas.

La spécificité reprend le tirage de l'étape 3 : 100 ensembles de même taille, hors du circuit, graine 0. Si le circuit dépasse 108 unités, il ne reste pas assez d'unités dehors pour les tirer. La spécificité est alors indéfinie, et on ne retire pas d'unités pour la rendre calculable. C'est le cas du circuit obtenu : 200 unités. H3, à 77, reste assez petit pour que le tirage existe.

---

## 11. Quelles arêtes sont mesurées

Pas les 216 × 216. La liste est une règle, pas un seuil (`planned_edges`) :

1. `entrée@rôle` vers chaque unité du circuit, et vers la décision, pour les six rôles ;
2. chaque unité du circuit vers chaque unité du circuit située plus tard ;
3. chaque unité du circuit vers la décision ;
4. la même chose depuis les unités de H3 laissées dehors ;
5. les arêtes nommées par les prédictions, si la règle ne les a pas déjà ;
6. quand l'émetteur est une attention citée dans `HEAD_COMPONENTS` (ligne 99), une arête par tête à la place du composant entier.

`HEAD_COMPONENTS` ne contient que `trunk.10.attn`. C'est une **donnée**, tirée de l'étape 3 : une tête y porte l'effet, alors qu'aucune tête de l'attention 8 ne dépasse 20 %. Le code qui développe les têtes ne contient pas le numéro 10. Il lit la liste.

Ces arêtes sont mesurées sur les paires de `EDGE_PAIRS` (`hypotheses.py`, ligne 127), pas sur les 35. Le circuit, lui, l'est sur les deux jeux entiers. Quatre paires ne suffisent pas à une médiane : l'arête comparée par P2 change de sens selon la paire, et la tête en tête de P3 aussi. Les 11 paires déjà calculées couvrent le texte, le JSON, un changement de question et des Δm petits. On n'en a retiré aucune. Les autres paires n'ont pas été calculées. La raison chiffrée est dans le README.

Une arête dont l'effet est minuscule **reste dans la table**. Le seuil de 1e-4, mesuré à l'étape 1 sur la métrique, dit seulement qu'on ne l'interprète pas. Il ne sert pas à l'effacer.

---

## 12. Les prédictions

Une prédiction est une phrase chiffrée, écrite dans `hypotheses.py` avant le calcul, que les mesures peuvent réfuter. `report.py` (`evaluate`, ligne 159) les tranche. Une réfutation n'est pas un échec de l'étape. P1, P2 et P3 sont tranchées sur `EDGE_PAIRS`. P4 lit le circuit, donc les 16 paires de sélection.

- **P1.** Parmi les unités de H3, l'effet direct N de `head.0.mlp@marqueurs` vers la décision est le plus grand. « Direct » veut dire : tout le monde est figé après cet émetteur.
- **P2.** Sur les paires où le contexte change, le chemin `trunk.8.attn@question → trunk.10.attn@marqueurs` restaure plus de $\Delta m$ que le même chemin parti des tokens modifiés.
- **P3.** Parmi les têtes de l'attention 10, la tête 6 a le plus grand D sur le chemin qui va de la tête, aux marqueurs, vers `head.0.mlp@marqueurs`.
- **P4.** Le circuit glouton atteint 80 % de suffisance médiane sur la sélection avec strictement moins d'unités que les 77 de H3.

P4 peut échouer sans que l'étape échoue. Cela dirait que la règle gloutonne n'a pas trouvé plus court que le préfixe de l'étape 3.

---

## 13. Ce que veut dire « identique au bit près », encore une fois

`verify.py` refuse toute tolérance. Quatre familles de contrôles passent, ou l'étape s'arrête.

- La boucle recopiée redonne les probabilités de l'API.
- Réinjecter les sorties enregistrées redonne la métrique (`replay`).
- Un chemin dont la source est la valeur courante redonne la métrique, pour un composant, une tête, l'entrée et la décision (`identity_edges`, ligne 60).
- L'entrée, envoyée directement à la décision avec la valeur de l'autre entrée, redonne la métrique.
- Remplacer les 216 unités d'un coup redonne la métrique de l'autre entrée. C'est le contrôle qui justifie la suffisance de l'ensemble : le complément de l'ensemble vide donne bien $m(b)$.

Le détail de chaque échec, valeur obtenue contre valeur attendue, est dans `outputs/verify_report.json`.

---

## 14. Les fichiers, et comment les lire

| Fichier | Contenu |
|---|---|
| `outputs/verify_report.json` | Les contrôles d'exactitude, paire par paire. |
| `outputs/circuit.json` | L'ordre d'ajout des unités, puis N, S, reproduction, inversion, p-valeur et part du modèle, pour le circuit et pour H3, sur chaque paire. Les tokens modifiés y sont écrits. |
| `outputs/edges/<id>.json` | D et N de chaque arête, pour une paire. |
| `outputs/graph.json` | Le graphe de chaque paire : nœuds, arêtes, effets, tokens modifiés. C'est le fichier qu'une machine relit. |
| `outputs/graph.md` | La lecture d'ensemble : le circuit, la comparaison à H3, les médianes des arêtes. |
| `outputs/graphs/<id>.md` | Le graphe d'une paire, en tableau. |
| `outputs/validation.md` | Les prédictions, confirmées ou réfutées, et les critères. |

Dans `graph.md`, une ligne d'arête se lit ainsi. `trunk.8.attn@question -> trunk.10.attn@marqueurs`, avec un D et un N médians sur les paires mesurées, et une colonne « bruit ». La colonne test vaut « — » : aucune arête n'a été mesurée sur le test. « Bruit : oui » veut dire que, sur la sélection mesurée, l'écart de métrique médian reste sous 1e-4 dans les deux directions. La ligne n'est pas retirée pour autant.

Une ligne du circuit, `3. trunk.12.mlp@marqueurs — S …, N …`, se lit ainsi : après l'ajout de cette troisième unité, la suffisance médiane sur la sélection et la nécessité médiane de l'ensemble sont celles indiquées. Ce ne sont pas les effets de l'unité seule.

---

## 15. Les fichiers de l'étape

| Fichier | Ce qu'il faut y regarder |
|---|---|
| `cases.py` | Les deux jeux, recopiés. Des données. |
| `hypotheses.py` | H3, `HEAD_COMPONENTS`, `PREDICTIONS`, `EDGE_PAIRS`, le seuil 0,80, la graine, le seuil de bruit. |
| `instrument.py`, `interventions.py` | La boucle recopiée et les mesures d'ensemble, dupliquées de l'étape 3. |
| `paths.py` | `structure`, `bind`, `path_run` (le `at` qui fige ou laisse passer), `path_effect`, `planned_edges`. |
| `verify.py` | `replay`, `identity_edges`, `check_pair`. |
| `circuit.py` | `sufficiency`, `greedy`, `measure`. |
| `edges.py` | La mesure de chaque arête, une paire après l'autre. |
| `report.py` | `evaluate`, `write_graph`, `criteria_of`. |

---

## Glossaire

- **Arête** — Un couple ordonné (S, R), R plus tard que S dans le calcul, avec un effet D et un effet N mesurés par une intervention de chemin.
- **Base** — L'entrée sur laquelle on calcule pendant l'intervention. L'autre entrée est la source.
- **Bruit** — Un effet dont l'écart de métrique médian ne dépasse pas 1e-4. Il est rapporté, et il n'est pas interprété.
- **Chemin** — Le trajet qui part de l'écriture de S, ne traverse que R parmi les composants qu'on laisse réagir, puis suit le calcul normal jusqu'à la décision.
- **Circuit** — L'ensemble d'unités choisi par la règle gloutonne sur la sélection, puis figé.
- **Effet direct** — L'arête dont le récepteur est la décision : tous les composants sont figés, et seule l'écriture de S atteint les marqueurs.
- **Figement** — Remettre à un composant la sortie qu'il avait sur la base, pour qu'il ne propage pas la modification.
- **Gloutonne (règle)** — Ajouter, à chaque pas, l'unité qui maximise la suffisance médiane, et s'arrêter à 80 %.
- **Graphe** — Les nœuds (entrée, unités, têtes, décision) et les arêtes mesurées, avec leurs effets, exportés pour une paire.
- **H3** — Les 77 unités de l'étape 3. Point de comparaison, pas liste de candidats.
- **Nœud** — `entrée@rôle`, une unité, une tête à un rôle, ou la décision.
- **Prédiction** — Affirmation chiffrée écrite avant les mesures, que le script confirme ou réfute.
- **Source** — La valeur enregistrée sur l'autre entrée, recopiée à la place de celle de la base.
- **Suffisance d'un ensemble** — Part de $\Delta m$ conservée quand tout ce qui est hors de l'ensemble reçoit la valeur de b. Définition de l'étape 3, inchangée.
