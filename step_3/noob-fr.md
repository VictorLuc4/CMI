# Étape 3 — Les concepts expliqués

Ce document s'adresse à un ingénieur qui découvre les réseaux de neurones et l'interprétabilité. Il explique, dans l'ordre, tout ce qu'il faut savoir pour comprendre le code de l'étape 3 et son [README.md](README.md).

Il suppose lus les `noob-fr.md` des étapes [0](../step_0/noob-fr.md), [1](../step_1/noob-fr.md) et [2](../step_2/noob-fr.md). Les notions qui en viennent sont rappelées en quelques phrases, avec un lien vers leur explication complète.

Un glossaire figure à la fin.

---

## 1. Ce que fait l'étape 3, en une phrase

L'étape 2 avait **observé** par où passait la différence entre deux décisions. L'étape 3 **modifie** le calcul du modèle pour vérifier ces observations : on remplace ce qu'un composant écrit, on regarde si la décision change, et on en déduit ce qui est réellement une cause.

---

## 2. Ce qu'il faut avoir en tête des étapes précédentes

- **La métrique de décision** $m = z_\text{true} - z_\text{false}$. Elle est positive quand le modèle répond *yes*, négative quand il répond *no*, et elle détermine entièrement la probabilité ([étape 0, section 12](../step_0/noob-fr.md#12-des-logits-aux-probabilités--le-softmax)).
- **Le flux résiduel.** À chaque position de la séquence, c'est un vecteur de 1024 nombres que chaque couche lit puis complète par addition ([étape 1, section 3](../step_1/noob-fr.md#3-le-flux-résiduel--le-tableau-blanc-partagé)). Ce que la couche $i$ reçoit s'appelle `trunk.{i}.resid_pre`.
- **Les composants** sont ce qui écrit dans le flux.
  - **Les mixers** déplacent l'information entre positions. La **convolution courte** relie une position à ses voisines ([étape 1, section 6](../step_1/noob-fr.md#6-la-convolution-courte--chaque-position-ne-voit-que-ses-voisines)). L'**attention** relie toutes les positions, avec 16 **têtes** de 64 nombres chacune ([étape 1, section 7](../step_1/noob-fr.md#7-lattention--chaque-position-peut-lire-toutes-les-autres)). Les couches d'attention du tronc sont 2, 5, 8, 10, 12 et 14.
  - **Les MLP** travaillent position par position ([étape 1, section 5](../step_1/noob-fr.md#5-le-mlp--un-calcul-position-par-position)).
- **La tête de décision** applique deux couches transformer, puis note les deux positions `<mask>`, les **marqueurs**, une par option ([étape 1, section 8](../step_1/noob-fr.md#8-la-tête-de-décision)).
- **Un hook** est une fonction que PyTorch appelle à chaque passage dans un module. Il peut lire une valeur, ou la remplacer en la renvoyant ([étape 1, section 9](../step_1/noob-fr.md#9-les-hooks--poser-des-capteurs-sans-toucher-au-moteur)).
- **Identique au bit près.** Deux calculs donnent exactement les mêmes nombres flottants. C'est la seule égalité qu'on accepte pour dire qu'une manipulation ne change rien ([étape 1, section 16](../step_1/noob-fr.md#16-larithmétique-flottante-et-le-déterminisme)).
- **Le bruit numérique** sur la métrique atteint 5,1e-5. On n'interprète aucun effet plus petit que 1e-4 ([étape 1, section 18](../step_1/noob-fr.md#18-le-bruit-numérique)).
- **Attribution et intervention.** Mesurer le débit dans les tuyaux, c'est de l'attribution. Fermer une vanne, c'est une intervention. Seule l'intervention établit une cause ([étape 2, section 3](../step_2/noob-fr.md#3-attribution-nest-pas-causalité)).
- **La paire contrefactuelle.** Deux entrées a (réponse humaine *yes*) et b (*no*), qui ne diffèrent que par un ou deux tokens. Elles sont **alignées** : mêmes longueurs, mêmes marqueurs, même structure position par position. On note $\Delta m = m(a) - m(b)$ ([étape 2, section 4](../step_2/noob-fr.md#4-la-paire-contrefactuelle)).
- **Les rôles de position** sont déduits de la structure de la séquence : tokens modifiés, contexte, question, options, marqueurs, délimiteurs.
- **La conductance** est la part de Δm qui passe par un point du calcul, le long d'un chemin d'embeddings allant de b à a ([étape 2, section 7](../step_2/noob-fr.md#7-la-conductance)). Sur une **coupe complète**, elle somme exactement à Δm : c'est la **complétude** ([étape 2, section 8](../step_2/noob-fr.md#8-la-complétude-et-les-coupes-complètes)).
- **La carte de flux** dit, coupe après coupe, quel rôle porte la différence, d'après la conductance ([étape 2, section 13](../step_2/noob-fr.md#13-la-carte-de-flux)).
- **La corrélation de rang de Spearman** compare deux classements : elle vaut 1 s'ils sont identiques, 0 s'ils n'ont aucun rapport ([étape 2, section 16](../step_2/noob-fr.md#16-comparer-le-premier-ordre-à-la-conductance)).

---

## 3. Intervenir : remplacer une valeur pendant le calcul

Une **intervention** (en anglais *activation patching*) consiste à faire tourner le modèle sur une entrée, en remplaçant au passage la valeur d'un point du calcul par une autre. Tout ce qui suit dans le calcul utilise la valeur remplacée.

Exemple avec un mini-réseau à deux étages : $u = 2x$, puis $m = u + x$.

```
x = 1   →   u = 2   →   m = 3        calcul normal
x = 1   →   u = 5   →   m = 6        intervention : u remplacé par 5
```

L'intervention ne touche ni les poids ni l'entrée. Elle change une seule valeur intermédiaire et laisse le reste du calcul se dérouler. Si m change, c'est que u a un effet sur m, **par construction** : aucune corrélation ni approximation n'intervient.

---

## 4. Par quoi remplacer : la valeur contrefactuelle

On pourrait remplacer une valeur par zéro. Mais un vecteur nul n'apparaît jamais dans le calcul normal : le modèle se trouverait dans une situation qu'il n'a jamais rencontrée, et l'effet mesuré mélangerait le rôle du composant et la surprise du modèle.

L'étape 3 utilise donc la **valeur contrefactuelle** : celle que le même point prend, aux mêmes positions, quand le modèle calcule sur **l'autre entrée** de la paire. Pendant le calcul sur b, on remplace ce qu'écrit l'attention 10 aux marqueurs par ce qu'elle y écrit pendant le calcul sur a. Ces valeurs sont réalistes, puisque le modèle les produit vraiment. Elles ne diffèrent que par ce qui distingue a de b.

Les paires étant alignées, la position 14 de a et la position 14 de b jouent le même rôle : on peut recopier position par position.

Les valeurs sources sont enregistrées par une passe ordinaire sur chaque entrée (`record`, `interventions.py`, ligne 83). `prepare` (ligne 102) fait ces deux passes pour une paire et calcule ses rôles.

---

## 5. Deux directions : débruitage et bruitage

Appelons **unité** U ce que l'on remplace : un composant pris à certaines positions (la section 6 en donne la liste). Une même unité peut être testée de deux façons.

**Le débruitage.** On calcule sur b, et on restaure U avec sa valeur de a. Si la décision remonte vers celle de a, U **suffit** à porter (une partie de) la différence :

$$D(U) = \frac{m(b \leftarrow a \text{ sur } U) - m(b)}{\Delta m}$$

**Le bruitage.** On calcule sur a, et on impose à U sa valeur de b. Si la décision descend vers celle de b, U est **nécessaire** :

$$N(U) = \frac{m(a) - m(a \leftarrow b \text{ sur } U)}{\Delta m}$$

Les deux sont des **parts de Δm**. Elles valent 100 % si l'intervention fait passer entièrement d'une décision à l'autre, 0 % si elle ne change rien, et sont négatives si elle pousse dans le sens contraire.

Exemple sur la paire `sky` (une seule paire), avec m(a) = 9,904, m(b) = 1,021 et Δm = 8,883. Pour l'unité « attention 10 aux marqueurs » :

- débruitage : m(b ← a) = 1,021 + 0,720 × 8,883 = 7,42, donc D = 72 % ;
- bruitage : m(a ← b) = 9,904 − 0,602 × 8,883 = 4,56, donc N = 60 %.

Le code calcule les deux directions dans `effect` (`interventions.py`, ligne 194).

### Pourquoi D et N diffèrent

Deux petits modèles à deux entrées binaires x et y, avec a : x = y = 1 et b : x = y = 0.

| Modèle | m(a) | m(b) | D(x) : b avec x = 1 | N(x) : a avec x = 0 |
|---|---|---|---|---|
| **OU** : m = max(x, y) | 1 | 0 | max(1, 0) = 1, donc D = 100 % | max(0, 1) = 1, donc N = 0 % |
| **ET** : m = min(x, y) | 1 | 0 | min(1, 0) = 0, donc D = 0 % | min(0, 1) = 0, donc N = 100 % |

- Dans le **OU**, x suffit, mais il n'est pas nécessaire, car y fait la même chose. C'est la **redondance**.
- Dans le **ET**, x est nécessaire, mais il ne suffit pas, car il faut aussi y. C'est un mécanisme **en série**.

Le modèle présente les deux situations. Sur `sky`, restaurer la sortie du MLP 0 au token modifié restaure 88 % de Δm, mais l'y neutraliser n'en fait perdre que 1,5 %. L'embedding du mot « blue » reste en effet dans le flux, et les couches suivantes le relisent : c'est le cas OU. Le README montre que c'est fréquent dans les couches basses.

---

## 6. Les unités : un composant à un rôle de position

**Les composants** (`instrument.components`, ligne 212) sont les 36 choses qui écrivent dans le flux :

- le mixer et le MLP de chacune des 16 couches du tronc (32) ;
- l'attention et le MLP de chacune des 2 couches de la tête (4).

**Les rôles** (`role`, `interventions.py`, ligne 64) sont les mêmes qu'à l'étape 2 : modifiés, contexte, question, options, marqueurs, délimiteurs. Chaque position a exactement un rôle : les rôles forment une **partition** des positions, contrôlée par `verify.py`.

**Une unité** est un composant pris aux positions d'un rôle, par exemple `trunk.10.attn@marqueurs`. On mesure aussi chaque composant à toutes ses positions (`@toutes`). Les 36 composants × 6 rôles donnent les **216 unités** de l'**univers** (`universe`, ligne 216). Ensemble, elles couvrent chaque composant à chaque position, une fois.

**Les têtes.** Une attention du tronc calcule 16 têtes, met leurs sorties bout à bout dans un vecteur `z` de 16 × 64 nombres, puis applique une projection de sortie linéaire sans biais. La tête h occupe les colonnes 64h à 64(h + 1) de `z`. Remplacer ce bloc revient exactement à remplacer ce que la tête écrit, puisque la projection est linéaire ([étape 2, section 11](../step_2/noob-fr.md#11-découper-une-attention-en-têtes-exactement)). La liste des 96 têtes et de leurs colonnes est faite par `instrument.heads` (ligne 233). Les têtes de la tête de décision ne sont pas séparées : `MultiheadAttention` de PyTorch n'expose pas leur sortie.

---

## 7. Le point d'entrée : recopier la boucle du tronc

Voici, simplifiée, la boucle du tronc du modèle (`Trunk.forward`, fichier `encoder.py` du modèle) :

```python
for layer in self.layers:
    x = layer.operator_norm(h)
    x = layer.self_attn(x, ...)      # ou layer.conv(x, ...)
    h = h + x
    h = h + layer.feed_forward(layer.ffn_norm(h))
```

Le flux résiduel est la variable locale `h`. Un hook s'attache à un **module**, pas à une variable. Il peut lire `h` quand `h` entre dans `operator_norm`, et remplacer ce qui entre dans `operator_norm`. Mais l'addition `h + x` utilise toujours l'ancien `h`, que le hook n'a pas touché. Remplacer le flux par hook ne remplace donc que l'entrée de la normalisation, pas le flux lui-même.

La solution est de **recopier la boucle**, à l'identique, dans `instrument.trunk` (ligne 261), avec un appel `at(nom, valeur)` à chaque point nommé :

```python
h = at(f"trunk.{i}.resid_pre", h)                          # ligne 292
x = at(f"trunk.{i}.mixer_out", x)                          # ligne 300
h = at(f"trunk.{i}.resid_mid", h + x)                      # ligne 302
x = at(f"trunk.{i}.mlp_out", layer.feed_forward(...))      # ligne 304
```

`at` reçoit le nom du point et sa valeur, et renvoie la valeur à utiliser pour la suite :

- la même, pour une simple lecture (`keep`, ligne 256, ou `record`) ;
- une autre, pour une intervention (`run`, `interventions.py`, ligne 165).

Les opérations sont faites dans le même ordre que l'original : les arrondis sont donc les mêmes, et `verify.py` vérifie que la copie redonne l'API au bit près.

Les points situés **à l'intérieur** d'un module restent atteints par des hooks qui appellent le même `at` (`attach`, ligne 312) :

- l'entrée `z` de la projection de sortie des attentions du tronc (les têtes) ;
- les sorties de l'attention et du MLP de la tête de décision, ainsi que le flux à l'entrée et à la sortie de ses couches ;
- les états aux marqueurs, entrée du scorer.

**Le cas de `head.{j}.resid_mid`.** Dans la couche PyTorch de la tête, le flux après l'attention sert deux fois, `x = x + ff(norm2(x))`, exactement comme `h` dans le tronc. Le pre-hook placé sur `norm2` ne remplace que l'entrée de `norm2`. Le contrôle de la section 9 l'a révélé : remplacer ce point ne redonnait pas la métrique de l'autre entrée. Il est donc déclaré **en lecture seule** (`read_only_points`, ligne 190), et `run` refuse de le remplacer (ligne 168). Le lire reste exact.

---

## 8. Appliquer une intervention : le masque et `torch.where`

Une intervention est décrite par une liste de triplets (point, positions, colonnes). `masks_of` (`interventions.py`, ligne 130) la traduit en un **masque** : un tableau de booléens de la forme du point, vrai là où l'on remplace.

`torch.where(masque, source, courant)` choisit ensuite, case par case, la valeur source si le masque est vrai, et la valeur courante sinon (ligne 176). C'est une sélection, sans aucun calcul, donc exacte.

Exemple sur 4 positions × 3 dimensions, en remplaçant la position 1 :

```
courant (b)        source (a)         masque             résultat
[1 1 1]            [1 1 1]            [F F F]            [1 1 1]
[2 2 2]            [9 9 9]            [T T T]            [9 9 9]
[3 3 3]            [3 3 3]            [F F F]            [3 3 3]
[4 4 4]            [4 4 4]            [F F F]            [4 4 4]
```

Pour une tête, le masque ne couvre que son bloc de colonnes. Plusieurs unités sur un même point s'additionnent : leurs masques se réunissent.

---

## 9. Prouver qu'une intervention est exacte

Une intervention fausse donnerait des effets faux sans le dire. `check_pair` (`verify.py`, ligne 53) fait donc trois contrôles, au bit près.

1. **Par la valeur courante (identité)** : on remplace un point par sa propre valeur (ligne 75). Rien ne doit changer. Cela prouve que le mécanisme lui-même (hooks, `at`, `torch.where`) ne perturbe pas le calcul.
2. **Sur une coupe complète** : on remplace toute une coupe par sa valeur dans l'autre entrée (ligne 83). Tout le reste du calcul ne dépend que de la coupe, donc on doit obtenir exactement la métrique de l'autre entrée. Cela prouve que le remplacement atteint bien la suite du calcul. C'est ce contrôle qui a révélé le cas de `head.{j}.resid_mid` (section 7).
3. **Sur l'univers entier** : on remplace les 216 unités en même temps (ligne 91). Ce n'est pas une coupe, puisque l'embedding n'est pas remplacé, et pourtant on doit obtenir exactement la métrique de l'autre entrée. Voici pourquoi, pour un calcul sur a où tout reçoit la valeur de b :

```
                 position modifiée p                position d'un marqueur
embedding        e_a(p)  ≠  e_b(p)                  e(<mask>), le même dans a et b
+ conv 0         ← valeur de b                      ← valeur de b
+ MLP 0          ← valeur de b                      ← valeur de b
  ...              ...                                ...
+ MLP head.1     ← valeur de b                      ← valeur de b
état final       diffère de b                       e(<mask>) + mêmes sorties, dans le même ordre
                                                    = état de b, au bit près
```

Le scorer ne lit que les marqueurs, donc la métrique est exactement celle de b. Ce contrôle prouve que les 216 unités couvrent tout ce que la décision lit.

---

## 10. Le raccourci exact

Si la valeur source est **identique au bit près** à la valeur courante, le remplacement ne change rien. Le premier point remplacé reçoit sa propre valeur, donc tout ce qui suit est inchangé, et ainsi de suite. L'effet vaut alors exactement 0, et l'on ne refait pas la passe (`unchanged`, ligne 155 ; `patched`, ligne 182).

« Au bit près » est plus strict que « égal ». En flottant, 0,0 et −0,0 sont égaux pour `==`, mais leurs bits diffèrent (`0x00000000` et `0x80000000`). `same_bits` (ligne 150) compare donc les **bits** : `view(torch.int32)` relit les 4 octets de chaque float32 comme un entier, sans conversion.

Le raccourci n'a servi que pour 8 % des interventions. Le tronc n'a pas de masque causal (chaque position lit toutes les autres) et sa convolution est centrée : dès l'attention 2, la différence entre a et b atteint toutes les positions, et plus rien n'est identique.

---

## 11. Le traçage du flux résiduel

On peut aussi intervenir sur le flux résiduel lui-même, à l'entrée de chaque couche. Il y a 17 **coupes tracées** (`traced_cuts`, ligne 203) : les entrées des couches 0 à 15 et la sortie du tronc.

- **Une case** est une coupe à une position. `effects.py` (`pair_effects`, ligne 36) mesure D et N pour chaque case, puis pour chaque coupe à chaque rôle.
- **Lecture d'une ligne.** Pour la sélection, la ligne de la couche 9 vaut « modifiés 8 %, question 62 % » en D. Elle se lit ainsi : à l'entrée de la couche 9, restaurer le flux des seuls tokens modifiés ne restaure plus que 8 % de Δm, alors que restaurer celui de la question en restaure 62 %. La différence a donc été déplacée vers la question par ce qui précède, c'est-à-dire la couche 8 et son attention.
- **Vérification.** À la coupe 0, le flux est l'embedding. Restaurer les tokens modifiés y redonne exactement l'entrée a : D = 100 % exactement, dans toutes les paires.
- **Les D ne s'additionnent pas.** À l'entrée de la couche 8, D vaut 77 % pour les modifiés et 35 % pour la question : la somme dépasse 100 %. Restaurer les tokens modifiés laisse en effet l'attention 8 les relire et refaire le transfert. La conductance, elle, partage Δm entre les positions : ses parts somment à 100 % sur une coupe (complétude). Les deux ne mesurent donc pas la même chose.

---

## 12. Normaliser par Δm, résumer par la médiane

Diviser par Δm rend les paires comparables : 50 % veut dire « la moitié de la différence », quelle que soit sa taille. Mais quand Δm est petit, une petite variation de la métrique devient une grande part.

Pour `age`, Δm = −0,069. Une variation de 0,56 de la métrique, dans le sens de Δm, vaut déjà 816 % de Δm. Le plan garde ces paires dans les jeux. Les synthèses utilisent donc la **médiane** (la valeur du milieu de la liste triée), qu'une valeur extrême ne déplace pas :

```
valeurs   : 72 %, 75 %, 80 %, 84 %, 816 %
moyenne   : 225 %      médiane : 80 %
```

---

## 13. Les ensembles : nécessité et suffisance

On teste ensuite des **ensembles** d'unités H, pris dans l'univers des 216 (`set_measures`, `interventions.py`, ligne 235). Tout se calcule sur a.

- **Nécessité** $N(H)$ : toutes les unités de H reçoivent leur valeur de b. C'est le bruitage de l'ensemble.
- **Suffisance** $S(H) = \frac{m(a \leftarrow b \text{ sur le complément de } H) - m(b)}{\Delta m}$ : ce sont toutes les unités **hors** de H, le **complément**, qui reçoivent leur valeur de b. Seuls H et l'embedding d'entrée voient encore la différence. Si H porte tout le mécanisme, la décision de a est conservée et S vaut 100 %.

Deux cas limites, vérifiés par l'univers de la section 9 :

- H vide : le complément est l'univers entier, la métrique est m(b) et S = 0 ;
- H = l'univers entier : rien n'est remplacé et S = 100 %.

**Taux de reproduction et d'inversion.** Sur les paires dont la décision s'inverse, on compte :

- la part où H seul conserve la décision de a (le signe de la métrique du calcul « complément remplacé ») ;
- la part où neutraliser H donne la décision de b.

**Pourquoi un ensemble peut être nécessaire sans être suffisant.** La différence suit une chaîne :

```
tokens modifiés ──(couches 0 à 7)──▶ question ──(attention 8)──▶ … ──(attention 10)──▶ marqueurs ──▶ décision
└──────────── hors de H2 : reçoit b pour S(H2) ─────────────┘    └──────────── H2 ────────────┘
```

H2 contient la fin de la chaîne. La neutraliser coupe tout : N ≈ 100 %. Mais pour mesurer S(H2), le début de la chaîne reçoit sa valeur de b : quand H2 relit le flux, la différence n'y est plus portée que par l'embedding brut des tokens modifiés. S ≈ 0. C'est le cas ET de la section 5, à l'échelle d'un ensemble.

**La nécessité sature.** La décision est lue aux marqueurs. Tout ensemble qui contient les dernières écritures aux marqueurs est donc « nécessaire » : `head.0.mlp@marqueurs` seul a déjà une nécessité médiane de 89 %. C'est pourquoi la suffisance est la mesure qui départage les ensembles.

---

## 14. La spécificité : comparer au hasard

Un ensemble de 8 unités qui a N = 100 %, est-ce remarquable ? Cela dépend de ce que donnent 8 unités prises au hasard.

`random_sets` (`interventions.py`, ligne 265) tire 100 ensembles de même taille, parmi les unités **hors** de H. Le tirage utilise un générateur pseudo-aléatoire initialisé par une **graine** (0) : les mêmes ensembles sortent à chaque exécution, et ce sont les mêmes pour toutes les paires. On mesure la nécessité de chacun, puis la **p-valeur empirique** (`circuits.py`, ligne 68) :

$$p = \frac{1 + \#\{R : N(R) \geq N(H)\}}{101}$$

- Si 2 ensembles aléatoires sur 100 font au moins aussi bien que H, p = 3/101 ≈ 0,030.
- Si aucun ne fait aussi bien, p = 1/101 ≈ 0,0099, la plus petite valeur possible. Le « + 1 » compte H parmi les ensembles : avec 100 tirages, on ne peut pas affirmer mieux que 1 sur 101.

Lecture conventionnelle : p ≤ 0,05 signifie que H fait mieux que 95 % des ensembles aléatoires.

**Attention à ce que l'on compare.** Les ensembles aléatoires sont tirés hors de H. Pour H3, formé des 77 unités les plus nécessaires, ils sont donc tirés parmi les 139 plus faibles : sa spécificité est en partie construite.

---

## 15. La part du modèle

`coverage` (ligne 230) compte les cases (composant, position) couvertes par H, rapportées à toutes les cases, soit 36 × L.

Pour une séquence de 40 positions, il y a 1 440 cases. L'unité `trunk.8.attn@question` en couvre 5 si la question a 5 tokens. H2 couvre environ 2,5 % du modèle, et H3 environ 31 %.

C'est une mesure de taille : une explication qui couvre tout le modèle n'explique rien.

---

## 16. Écrire les hypothèses avant les résultats

Si l'on choisit une hypothèse **après** avoir vu les résultats, puis qu'on l'évalue sur ces mêmes résultats, elle paraîtra toujours bonne. Exemple : parmi 216 unités, celle qui a le meilleur effet sur 16 paires a été favorisée en partie par le hasard de ces 16 paires. Sur des paires nouvelles, elle fera en moyenne moins bien. C'est le **biais de sélection**, ou **surapprentissage**.

L'étape s'en protège de trois façons.

- **Le pré-enregistrement.** H2, les prédictions P1 à P4 et la règle qui choisira H3 ont été écrits dans le plan et dans `hypotheses.py` avant le premier résultat d'intervention. Le code qui les évalue ne contient aucune de leurs valeurs.
- **Deux jeux de paires** (`cases.py`). La **sélection** reprend les 16 paires de l'étape 2, qui ont servi à formuler les hypothèses et sur lesquelles H3 est choisi. Le **test** compte 19 paires nouvelles, dans d'autres domaines, écrites avant tout résultat. Elles n'ont servi à rien d'autre qu'à évaluer.
- **On garde tout.** Toutes les paires alignées écrites sont gardées, y compris celles qui « marchent mal » (`fridge`, qui va dans le mauvais sens).

Le README mesure ce biais sur H3 : sa suffisance médiane vaut 80 % sur la sélection, où il a été choisi, et 72 % sur le test.

---

## 17. H3 : un ensemble choisi par une règle

H3 est construit à partir des effets mesurés, mais par une règle fixée d'avance (`circuits.py`) :

1. On classe les 216 unités par N médian décroissant sur la sélection, les ex aequo étant départagés par D médian (`ranking`, ligne 44).
2. Pour chaque k, on prend les k premières unités et on mesure N(k) et S(k) sur chaque paire (`curves`, ligne 52).
3. H3 est le plus court début du classement dont la suffisance médiane sur la sélection atteint 80 % (ligne 100). Il existe toujours, puisque S(216) = 100 %.

La **courbe S(k)** raconte le mécanisme. S reste presque nulle jusqu'à 32 unités, puis monte d'un coup entre 40 et 77. Tant qu'un maillon de la chaîne manque, la différence ne passe pas : c'est encore le cas ET.

---

## 18. Les prédictions et leur verdict

Une **prédiction** est une affirmation chiffrée, écrite avant le résultat, que les mesures peuvent **réfuter**. Par exemple, P2 : « à l'entrée de la couche 11, restaurer les marqueurs restaure au moins 50 % de Δm ».

`hypotheses.PREDICTIONS` les décrit comme des données : le type de test, les coupes, les rôles et le seuil. `evaluate` (`report.py`, ligne 154) les évalue sur chaque jeu, en médiane sur les paires concernées.

Une prédiction confirmée sur les deux jeux, et en particulier sur le jeu de test, est un fait établi pour ces paires. Une prédiction réfutée aurait été un résultat aussi : elle aurait dit que l'attribution s'était trompée.

---

## 19. Attribution contre intervention

L'étape recalcule la conductance de l'étape 2 avec le code dupliqué (`attribution.py`), sur les mêmes objets que les interventions (`by_units`, `conductance.py`, ligne 65).

La seule différence avec l'étape 2 est la façon d'imposer l'embedding interpolé. Il passe par `at` au point `trunk.0.resid_pre` (`attribution.py`, ligne 42), qui est l'embedding. Le reste est identique : chemin, règle des trapèzes, nombre de pas adaptatif ([étape 2, section 9](../step_2/noob-fr.md#9-la-règle-des-trapèzes-et-le-nombre-de-pas)).

`report.py` compare ensuite, paire par paire, la conductance C et l'effet (N ou D) des mêmes objets :

- **l'accord des signes** (`compare`, ligne 205) : la part des éléments où C et l'effet ont le même signe. Il ne porte que sur les éléments dont les deux valeurs dépassent 1e-4 en unités de métrique, car en dessous le signe n'est que du bruit ;
- **la corrélation de Spearman** entre C et l'effet ;
- **le rappel des 10 premiers** (`top_recall`, ligne 219) : parmi les 10 éléments de plus grand |effet|, combien sont aussi parmi les 10 de plus grande |conductance|. C'est la question pratique : si l'on n'intervenait que sur les 10 premiers selon l'attribution, quelle part des vrais effets forts trouverait-on ?

Un composant qui a une conductance mais aucun effet d'intervention est un **artefact de l'attribution**. Le README en relève quatre, dans les couches basses.

---

## 20. La localisation contrefactuelle

Pour chaque paire, `localization` (`report.py`, ligne 186) repère deux coupes :

- **« quitte »** : la première coupe où restaurer les seuls tokens modifiés restaure moins de 50 % de Δm. Avant elle, la suite du calcul relit encore les tokens modifiés. Après elle, la différence est ailleurs ;
- **« atteint »** : la première coupe où restaurer les seuls marqueurs en restaure au moins 50 %.

On calcule les mêmes repères avec la conductance (parts de Δm au lieu de D), puis on mesure l'écart en nombre de coupes. Les mixers qui précèdent ces coupes sont ceux où la divergence quitte les tokens modifiés (en médiane, l'attention 8) et ceux où elle atteint les marqueurs (en médiane, l'attention 10).

---

## 21. Les fichiers produits et comment les lire

| Fichier | Contenu |
|---|---|
| `outputs/verify_report.json` | Pour chaque paire : métriques, Δm, inversion, tailles des rôles, et résultat de chaque contrôle d'exactitude. Les critères. |
| `outputs/effects/<id>.json` | Pour une paire : D et N de chaque unité (`units`, par exemple `"trunk.10.attn@marqueurs"`), de chaque case (`cells[coupe]["D"][position]`) et de chaque coupe × rôle (`cut_roles`), avec les tokens et les rôles des positions. |
| `outputs/conductance/<id>.json` | Les mêmes objets en conductance, en part de Δm, avec le nombre de pas et la complétude de chaque coupe. |
| `outputs/circuits.json` | Le classement des 216 unités, les courbes N(k) et S(k) de chaque paire et leurs médianes, la taille de H3, et pour H2 et H3 les mesures de chaque paire (dont les 100 N aléatoires). |
| `outputs/validation.md` | La synthèse lisible : jeux, prédictions, traçage, localisation, classements, comparaisons, ensembles, critères. |
| `outputs/validation.json` | Les mêmes résultats, pour l'étape 4. |

Pour lire `validation.md` :

- **une ligne du traçage**, par exemple `trunk.11 (entrée) | -2 % | -1 % | +13 % | +31 % | +65 % | +8 %` en D sur la sélection, se lit ainsi : à l'entrée de la couche 11, restaurer les seuls marqueurs restaure 65 % de Δm, et restaurer les seuls textes des options en restaure 31 % ;
- **une ligne d'ensemble**, par exemple `H2 | 8 | test | +100 % | +0 % | 0% | 100% | 0.010 | 18/19 | +10 % | 2.5% |`, se lit ainsi :
  - sur le jeu de test, neutraliser les 8 unités de H2 supprime toute la différence (N médian 100 %), mais H2 seul n'en conserve rien (S médian 0 %) ;
  - H2 seul ne reproduit aucune des inversions, et le neutraliser les annule toutes ;
  - sa nécessité dépasse celle des ensembles aléatoires dans 18 paires sur 19 (p ≤ 0,05), et un ensemble aléatoire de 8 unités ne fait perdre que 10 % de Δm en médiane ;
  - H2 couvre 2,5 % des cases du modèle.

---

## 22. Les fichiers de l'étape

| Fichier | Ce qu'il faut y regarder |
|---|---|
| `cases.py` | Les deux jeux, `SELECTION` et `TEST`, de simples données. |
| `hypotheses.py` | H2, `PREDICTIONS`, `SUFFICIENCY_TARGET`, `RANDOM_SETS`, `SEED` : tout ce qui a été fixé d'avance. |
| `instrument.py` | `trunk` (ligne 261, la boucle recopiée avec `at`), `attach` (ligne 312, les hooks), `forward` (ligne 355), `cut_points`, `read_only_points`, `traced_cuts`, `components`, `heads`. |
| `interventions.py` | `record` et `prepare` (valeurs sources), `masks_of` et `run` (l'intervention), `same_bits` et `unchanged` (raccourci exact), `effect` (D et N), `universe`, `set_measures`, `random_sets`. |
| `attribution.py` | `path_pass` (ligne 30, l'embedding interpolé par `at`), `integrate` (ligne 92, les trapèzes). |
| `verify.py` | `check_pair` (ligne 53) : les six contrôles, puis les critères dans `main`. |
| `effects.py` | `pair_effects` (ligne 36) : toutes les interventions individuelles d'une paire. |
| `conductance.py` | `attribute` (ligne 42, N adaptatif), `by_units` (ligne 65). |
| `circuits.py` | `ranking`, `curves`, `measure_set`, puis le choix de H3 et les mesures dans `main`. |
| `report.py` | `evaluate`, `localization`, `compare`, `top_recall`, `set_summary`, puis la synthèse et les critères dans `main`. |

---

## Glossaire

- **Artefact de l'attribution** — Composant qui a une conductance notable mais aucun effet quand on intervient sur lui.
- **Biais de sélection** — Optimisme d'une mesure faite sur les données qui ont servi à choisir ce qu'on mesure.
- **Bruitage (N)** — Calcul sur a où une unité reçoit sa valeur de b : part de Δm perdue. Mesure la nécessité.
- **Case du flux résiduel** — Le flux résiduel à une coupe et une position.
- **Complément** — Toutes les unités de l'univers qui ne sont pas dans H.
- **Composant** — Ce qui écrit dans le flux résiduel : mixer ou MLP d'une couche du tronc, attention ou MLP d'une couche de la tête (36 au total).
- **Coupe tracée** — L'une des 17 coupes du flux résiduel où l'on intervient position par position : entrée des couches 0 à 15 et sortie du tronc.
- **Débruitage (D)** — Calcul sur b où une unité reçoit sa valeur de a : part de Δm restaurée. Mesure la suffisance d'une unité.
- **Ensemble aléatoire** — Ensemble d'unités tiré au hasard, de même taille que H et hors de H, pour juger la spécificité.
- **ET (mécanisme en série)** — Situation où plusieurs éléments sont tous nécessaires et aucun ne suffit seul.
- **Graine** — Nombre qui initialise un générateur pseudo-aléatoire : même graine, mêmes tirages.
- **H2** — L'hypothèse de l'étape 2 : 8 unités, fixées avant tout résultat.
- **H3** — L'ensemble choisi par la règle : le plus court début du classement causal dont la suffisance médiane sur la sélection atteint 80 %.
- **Identique au bit près** — Mêmes bits dans chaque nombre flottant ; plus strict que l'égalité `==` (0,0 et −0,0).
- **Intervention** — Remplacement d'une valeur intermédiaire pendant le calcul, pour en observer l'effet.
- **Jeu de sélection, jeu de test** — Paires qui servent à formuler et choisir les hypothèses, et paires nouvelles qui ne servent qu'à les évaluer.
- **Lecture seule (point en)** — Point que l'on peut lire exactement mais pas remplacer par un hook (`head.{j}.resid_mid`).
- **Localisation contrefactuelle** — Coupes où la différence quitte les tokens modifiés et atteint les marqueurs, repérées par intervention.
- **Masque** — Tableau de booléens, de la forme d'un point, vrai là où l'on remplace.
- **Médiane** — Valeur du milieu d'une liste triée ; peu sensible aux valeurs extrêmes.
- **Nécessité N(H)** — Part de Δm perdue quand toutes les unités de H reçoivent leur valeur de b.
- **OU (redondance)** — Situation où plusieurs éléments font la même chose : chacun suffit, aucun n'est nécessaire.
- **p-valeur empirique** — $(1 + \#\{N(R) \geq N(H)\}) / 101$ : part des ensembles (aléatoires et H) qui font au moins aussi bien que H.
- **Part du modèle** — Cases (composant, position) couvertes par un ensemble, sur 36 × L.
- **Point nommé** — Endroit du calcul où `at(nom, valeur)` est appelé, par la boucle recopiée ou par un hook.
- **Pré-enregistrement** — Écriture des hypothèses, prédictions et règles avant tout résultat.
- **Prédiction** — Affirmation chiffrée, écrite d'avance, que les mesures peuvent réfuter.
- **Raccourci exact** — Effet nul, sans refaire la passe, quand la valeur source est identique au bit près à la valeur courante.
- **Rappel des 10 premiers** — Part des 10 plus grands effets d'intervention qui sont aussi parmi les 10 plus grandes conductances.
- **Taux d'inversion** — Part des paires à inversion où neutraliser H donne la décision de b.
- **Taux de reproduction** — Part des paires à inversion où H seul conserve la décision de a.
- **Spécificité** — Comparaison de la nécessité de H à celle d'ensembles aléatoires de même taille.
- **Suffisance S(H)** — Part de Δm conservée quand toutes les unités hors de H reçoivent leur valeur de b.
- **Unité** — Un composant (ou une tête) pris aux positions d'un rôle, par exemple `trunk.10.attn@marqueurs`.
- **Univers** — Les 216 unités « composant × rôle », qui couvrent chaque composant à chaque position une fois.
- **Valeur contrefactuelle** — Valeur du même point, aux mêmes positions, pendant le calcul sur l'autre entrée de la paire.
- **Valeur source** — Valeur enregistrée lors d'une passe ordinaire, recopiée lors d'une intervention.
