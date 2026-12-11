# Étape 2 — Les concepts expliqués

Ce document s'adresse à un ingénieur qui découvre les réseaux de neurones et l'interprétabilité. Il explique, dans l'ordre, tout ce qu'il faut savoir pour comprendre le code de l'étape 2 et son [README.md](README.md).

Il suppose lus le [noob-fr.md de l'étape 0](../step_0/noob-fr.md) et le [noob-fr.md de l'étape 1](../step_1/noob-fr.md). Les notions qui en viennent sont rappelées en quelques phrases, avec un lien vers leur explication complète.

Un glossaire figure à la fin.

---

## 1. Ce que fait l'étape 2, en une phrase

On prend deux entrées presque identiques, l'une à laquelle on répondrait *yes* et l'autre *no*, et on mesure **par où passe, à l'intérieur du modèle, la différence entre les deux décisions** : quelles couches, quelles têtes d'attention, quelles positions de la séquence.

On ne prouve encore rien : on désigne des **suspects**. L'étape 3 les testera en intervenant sur le modèle.

---

## 2. Ce qu'il faut avoir en tête des étapes précédentes

- **La métrique de décision** $m = z_\text{true} - z_\text{false}$. C'est la différence entre les deux logits que le modèle produit pour une question oui/non. Elle est positive quand le modèle répond *yes*, négative quand il répond *no*, et elle détermine entièrement la probabilité ([étape 0, section 12](../step_0/noob-fr.md#12-des-logits-aux-probabilités--le-softmax)).
- **Le flux résiduel.** À chaque position de la séquence, un vecteur de 1024 nombres que chaque couche lit puis complète par addition ([étape 1, section 3](../step_1/noob-fr.md#3-le-flux-résiduel--le-tableau-blanc-partagé)). Ce que la couche $i$ reçoit s'appelle `trunk.{i}.resid_pre` ; ce qu'elle a après son mixer, `trunk.{i}.resid_mid`.
- **Les mixers** déplacent l'information entre positions. Le reste du calcul se fait position par position.
  - **La convolution courte** ne relie une position qu'à ses deux voisines ([étape 1, section 6](../step_1/noob-fr.md#6-la-convolution-courte--chaque-position-ne-voit-que-ses-voisines)).
  - **L'attention** relie toutes les positions entre elles, avec 16 **têtes** qui travaillent en parallèle sur 64 nombres chacune ([étape 1, section 7](../step_1/noob-fr.md#7-lattention--chaque-position-peut-lire-toutes-les-autres)). Les couches d'attention du tronc sont 2, 5, 8, 10, 12 et 14.
- **Le MLP et les normalisations** travaillent position par position : ils ne mélangent jamais deux positions ([étape 1, section 5](../step_1/noob-fr.md#5-le-mlp--un-calcul-position-par-position)).
- **La tête de décision** ajoute un vecteur de type de question, applique deux couches transformer, extrait les deux positions `<mask>` (les **marqueurs**, une par option), puis les note ([étape 1, section 8](../step_1/noob-fr.md#8-la-tête-de-décision)).
- **Un hook** est une fonction que PyTorch appelle à chaque passage dans un module. Il peut lire une valeur, ou la remplacer en la renvoyant ([étape 1, section 9](../step_1/noob-fr.md#9-les-hooks--poser-des-capteurs-sans-toucher-au-moteur)).
- **Le gradient** dit de combien la métrique réagirait à un tout petit changement d'une grandeur interne. C'est une information **locale**, valable près du point où on l'a calculée ([étape 1, section 12](../step_1/noob-fr.md#12-le-gradient--la-sensibilité-de-la-décision)). **L'autograd** de PyTorch le calcule par la règle de dérivation en chaîne ([étape 1, section 13](../step_1/noob-fr.md#13-autograd--comment-pytorch-calcule-les-gradients)).
- **Le bruit numérique** sur la métrique atteint 5,1e-5. Aucun effet plus petit que 1e-4 n'est donc interprété ([étape 1, section 18](../step_1/noob-fr.md#18-le-bruit-numérique)).
- **La non-intrusion.** Lire le modèle ne doit pas changer ce qu'il calcule. On compare deux passes :
  - (a), l'API publique seule ;
  - (c), notre point d'entrée sans gradient, avec ou sans hooks de lecture.

  Elles doivent donner des probabilités identiques au bit près, c'est-à-dire exactement les mêmes nombres flottants ([étape 1, section 16](../step_1/noob-fr.md#16-larithmétique-flottante-et-le-déterminisme)). L'étape 2 duplique l'instrumentation, donc elle refait ce contrôle sur ses propres cas (`side_checks`, `verify.py`, ligne 90).
- **Le changement de chemin en mode gradient.** Sur MPS, activer le gradient fait passer l'attention par un autre calcul, qui diffère de quelques 1e-5 ([étape 1, section 17](../step_1/noob-fr.md#17-quand-pytorch-change-de-chemin-de-calcul-sans-prévenir)).

---

## 3. Attribution n'est pas causalité

Il y a deux façons de savoir par où passe l'eau dans un réseau de canalisations :

- **mesurer le débit** dans chaque tuyau pendant que l'eau coule ;
- **fermer une vanne** et regarder ce qui cesse de couler.

La première est une **attribution** : on répartit l'effet observé entre les composants, sans rien modifier. La seconde est une **intervention** : on modifie le système et on observe la conséquence.

L'étape 2 ne fait que de l'attribution. Une attribution peut se tromper sur le rôle d'un composant, par exemple si deux chemins se compensent. Seule une intervention (étape 3) permet de dire « ce composant est **nécessaire** à la décision ». C'est pourquoi le README parle de **candidats** et d'**hypothèses**, jamais de causes.

---

## 4. La paire contrefactuelle

Un **contrefactuel** est une version d'une entrée où l'on a changé un seul détail : « et si le ciel avait été vert ? ». Une **paire contrefactuelle** réunit l'entrée et son contrefactuel. Dans `cases.py`, chaque paire a deux côtés :

- **a**, la variante à laquelle un humain répondrait *yes* ;
- **b**, celle à laquelle il répondrait *no*.

Par exemple, pour la paire `sky` :

```
a : contexte "The sky is blue."    question "Is the sky blue?"    m(a) = +9,904
b : contexte "The sky is green."   question "Is the sky blue?"    m(b) = +1,021
```

On note $\Delta m = m(a) - m(b)$, ici $+8{,}883$. C'est **la grandeur qu'on cherche à expliquer** : pourquoi la métrique est-elle plus haute de 8,883 pour « blue » que pour « green » ?

Une paire n'est analysée que si $|\Delta m| \geq 0{,}01$ (`MIN_ABS_DELTA`, `verify.py`, ligne 49). En effet, la complétude sera contrôlée à 1 % de |Δm| (section 8). Pour |Δm| = 0,01, 1 % vaut 1e-4, juste au-dessus du bruit. En dessous, le contrôle porterait sur du bruit.

**L'inversion.** Si $m(a)$ et $m(b)$ sont de signes opposés, la décision du modèle s'inverse entre les deux entrées. Ici, les deux sont positifs : le modèle répond *yes* dans les deux cas, simplement avec moins d'assurance pour « green ». La paire `sky` n'inverse donc pas la décision. Le code le calcule à partir des métriques (`verify.py`, dans `main`), sans rien supposer à l'avance.

Une inversion peut aussi aller « dans le mauvais sens ». Pour la paire `weight` (« The box weighs 30 kg. », « Does the box weigh more than 10 kg? »), le modèle répond *no* à a et *yes* à b. Il se trompe sur les deux.

**L'alignement.** Pour comparer a et b position par position, il faut que la position 5 de a et la position 5 de b jouent le même rôle. La fonction `alignment` (`verify.py`, ligne 69) vérifie donc :

- que les deux séquences ont **la même longueur** et **les mêmes positions de marqueurs** ;
- qu'à chaque position, le **segment** (contexte, question, option) est le même ;
- que les tokens qui diffèrent ne sont **jamais des tokens spéciaux** (délimiteurs, marqueurs).

Les **positions modifiées** sont calculées en comparant les tokens, jamais écrites à la main. Pour `sky`, c'est la seule position 5 (`Ġgreen` → `Ġblue`). Le `Ġ` est la façon dont le tokenizer note un espace avant le mot ([étape 0, section 7](../step_0/noob-fr.md#7-la-tokenisation--du-texte-aux-nombres)).

---

## 5. Pourquoi le gradient seul ne suffit pas

Une première idée serait de mesurer, pour chaque composant X, « gradient × changement » :

$$\text{premier ordre}(X) = g(a) \cdot \big(X(a) - X(b)\big)$$

où $g(a) = \partial m / \partial X$ est le gradient calculé en a. C'est l'**approximation au premier ordre**, ou approximation linéaire : on fait comme si la métrique variait en ligne droite entre b et a.

Le problème : le gradient est **local**. Prenons une fonction d'une variable, $f(x) = x^3$, entre $b : x = 0$ et $a : x = 1$.

- La vraie différence vaut $f(1) - f(0) = 1$.
- Le gradient en a vaut $f'(1) = 3$. Le premier ordre prédit donc $3 \times (1 - 0) = 3$ : il surestime d'un facteur 3.
- Le gradient en b vaut $f'(0) = 0$. Depuis b, le premier ordre prédirait 0.

Aucun des deux ne retrouve la différence réelle, parce que la pente change en chemin. Dans le modèle, c'est pire : il y a des milliers de dimensions, des saturations et des ReLU. Le README mesure que le premier ordre, sommé sur l'embedding, prédit entre −173 % et +54 % de la vraie différence, selon la paire.

La solution consiste à **suivre la pente tout le long du chemin** entre b et a, au lieu de la prendre en un seul point.

---

## 6. Le chemin entre les deux entrées

### On ne peut pas interpoler des mots

Les tokens sont des nombres entiers : il n'existe pas de token « à moitié green, à moitié blue ». En revanche, chaque token est d'abord transformé en un **vecteur d'embedding** de 1024 nombres ([étape 0, section 8](../step_0/noob-fr.md#8-lembedding--des-ids-aux-vecteurs)). Ces vecteurs, eux, peuvent être mélangés.

### L'interpolation

On note $e_a$ et $e_b$ les embeddings des deux séquences, de forme `(L, 1024)`. Pour un nombre $\alpha$ entre 0 et 1, on fabrique

$$e(\alpha) = (1 - \alpha)\, e_b + \alpha\, e_a.$$

Exemple avec des vecteurs de 2 nombres : $e_b = [1, 0]$ et $e_a = [0, 2]$.

| α | e(α) |
|---|---|
| 0 | [1, 0] = e_b |
| 0,25 | [0,75 ; 0,5] |
| 0,5 | [0,5 ; 1] |
| 1 | [0, 2] = e_a |

Aux positions qui ne diffèrent pas entre a et b, on a $e_a = e_b$, donc $e(\alpha) = e_b$ pour tout α : **seules les positions modifiées bougent** le long du chemin.

Aux extrémités, la formule redonne **exactement** les vraies entrées : pour α = 0, $(1 - 0) \cdot e_b + 0 \cdot e_a$ vaut $e_b$ au bit près, car multiplier par 0 donne exactement 0 en flottant. C'est le critère 3 : la métrique du chemin à α = 0 (resp. 1) doit être identique au bit près à celle d'une passe ordinaire sur b (resp. a).

### Comment on l'impose au modèle

On ne modifie pas le code du modèle. On attache un **hook de sortie** à la table d'embedding, qui renvoie $e(\alpha)$ à la place de ce qu'elle a calculé (`attribution.py`, lignes 91 à 95) :

```python
def interpolate(module, args, output):
    return ((1 - alpha) * e_b + alpha * e_a).requires_grad_(True)
handle = model.encoder.embed_tokens.register_forward_hook(interpolate)
```

Deux détails :

- **`requires_grad_(True)`.** $e(\alpha)$ est fabriqué à partir de constantes. Sans cette marque, l'autograd ne saurait pas qu'il faut suivre les dérivées à partir de lui. La marque en fait une **feuille** du graphe de calcul : un point de départ à partir duquel on peut dériver.
- **L'ordre des hooks.** Ce hook est attaché **avant** les hooks de lecture. PyTorch appelle les hooks dans l'ordre où ils ont été attachés et passe la sortie remplacée aux suivants. Le point de lecture `embed` voit donc bien $e(\alpha)$.

C'est la **seule** modification du calcul de toute l'étape. Elle fait partie de la définition de la méthode, et on n'en tire aucune conclusion causale.

---

## 7. La conductance

### L'idée

Le long du chemin, quand α avance d'un petit pas $d\alpha$ :

- chaque point interne X du calcul change d'un petit $dX$ ;
- la métrique réagit à ce changement d'environ $\frac{\partial m}{\partial X} \cdot dX$ (gradient × changement, valable pour un **petit** changement).

En additionnant ces petites réactions sur tout le chemin, on obtient la part de $\Delta m$ qui « passe » par le changement de X. C'est la **conductance** de X :

$$C_X = \int_0^1 \frac{\partial m}{\partial X} \cdot \frac{dX}{d\alpha}\, d\alpha.$$

Le point « · » est un produit scalaire : on multiplie coordonnée par coordonnée et on additionne. Ce n'est rien d'autre que le premier ordre de la section 5, mais appliqué à une infinité de tout petits pas, là où il est exact.

Retour à $f(x) = x^3$ entre 0 et 1 : $C = \int_0^1 3x^2\, dx = 1$. On retrouve exactement la vraie différence.

### Un exemple à deux variables

Une métrique dépend de deux grandeurs internes $h_1$ et $h_2$ : $m = h_1^2 + 3 h_2$. Le long du chemin, $h_1 = x$ et $h_2 = 2x$, pour $x$ allant de 0 (b) à 1 (a).

- La vraie différence vaut $\Delta m = (1 + 6) - 0 = 7$.
- La conductance de $h_1$ vaut $\int_0^1 2h_1\, dh_1 = 1$.
- Celle de $h_2$ vaut $\int_0^1 3\, dh_2 = 3 \times 2 = 6$.
- La somme vaut $1 + 6 = 7 = \Delta m$.

Le premier ordre, calculé en a, donnerait $2 \times 1 = 2$ pour $h_1$, puisque la pente de $h_1^2$ en 1 vaut 2. Il donnerait $3 \times 2 = 6$ pour $h_2$, et serait exact pour $h_2$ parce que $m$ est linéaire en $h_2$. Au total, 8 au lieu de 7 : le premier ordre se trompe là où la fonction est courbée.

---

## 8. La complétude et les coupes complètes

### La propriété

Dans l'exemple ci-dessus, la somme des conductances redonne exactement Δm. Ce n'est pas un hasard.

Une **coupe complète** est un ensemble de grandeurs par lequel **passe tout le calcul** qui mène à la décision : la suite du calcul ne dépend que de lui. Le flux résiduel à l'entrée d'une couche en est une, car la couche suivante ne reçoit rien d'autre.

Pour une coupe complète X, la règle de dérivation en chaîne donne, à chaque instant du chemin :

$$\frac{dm}{d\alpha} = \sum_p \frac{\partial m}{\partial X_p} \cdot \frac{dX_p}{d\alpha},$$

où $p$ parcourt les positions. En intégrant de 0 à 1, à gauche on obtient $m(a) - m(b)$, et à droite la somme des conductances :

$$\sum_p C_X(p) = \Delta m.$$

C'est la **complétude**. Elle est exacte en théorie. En pratique, l'intégrale est approchée (section 9), et **l'écart mesuré à cette égalité est l'erreur d'intégration**. C'est le contrôle de fiabilité de toute l'étape (critère 4).

**Quel Δm ?** Les passes du chemin se font avec le gradient actif, donc par le calcul de l'attention propre à ce mode (section 2). Leur Δm s'écarte de celui des passes de référence sans gradient d'au plus 7,5e-5, sous le seuil de 1e-4. La complétude est contrôlée par rapport au Δm **du chemin** : c'est lui que l'intégrale doit retrouver exactement.

### Quelles coupes ?

Dans `instrument.py`, `observation_points` (ligne 246) marque chaque point par `cut=True` s'il s'agit d'une coupe complète. Il y en a 44 :

- l'embedding ;
- l'entrée et le milieu de chaque couche du tronc ;
- la sortie du tronc, avant et après la normalisation finale ;
- l'entrée, le milieu et la sortie de chaque couche de la tête ;
- les marqueurs, la couche cachée du scorer et les logits.

La sortie d'un mixer (`mixer_out`), elle, **n'est pas** une coupe : la connexion résiduelle la contourne ($h + \text{mixer}(h)$), donc une partie du calcul ne passe pas par elle.

---

## 9. La règle des trapèzes et le nombre de pas

### Approcher une intégrale

On ne sait pas calculer l'intégrale exactement : on ne connaît le gradient qu'aux points où l'on a fait une passe. On découpe donc le chemin en N pas réguliers, $\alpha_k = k / N$, et on approche l'aire sous la courbe par des **trapèzes**.

Exemple : $\int_0^1 3x^2\, dx = 1$.

- **N = 2** : les points sont 0 ; 0,5 ; 1, et les valeurs 0 ; 0,75 ; 3. L'aire des deux trapèzes vaut $0{,}5 \times (0 + 0{,}75)/2 + 0{,}5 \times (0{,}75 + 3)/2 = 1{,}125$. L'erreur vaut 0,125.
- **N = 4** : les valeurs sont 0 ; 0,1875 ; 0,75 ; 1,6875 ; 3, et l'aire vaut 1,03125. L'erreur vaut 0,03125.

Doubler N a divisé l'erreur par 4. C'est la règle pour une courbe **lisse**.

### Dans le code

À chaque pas $k$, la passe du chemin (`path_pass`, `attribution.py`, ligne 76) donne, pour chaque point X, sa valeur $X_k$ et le gradient $g_k$. La contribution du segment entre deux pas est (ligne 175) :

$$\tfrac{1}{2}(g_{k-1} + g_k) \cdot (X_k - X_{k-1}).$$

C'est un trapèze : la moyenne des pentes aux deux bouts, multipliée par le changement de X sur le segment. La fonction `integrate` (ligne 156) fait $N + 1$ passes et additionne les $N$ segments.

### N adaptatif

On ne connaît pas à l'avance le N nécessaire. `attribute` (`verify.py`, ligne 113) commence donc à N = 128, mesure la complétude sur les 44 coupes, et double N tant que l'écart dépasse 1 % de |Δm|, jusqu'à 2048 au plus.

La tolérance de 1 % a été fixée **avant** tout résultat. Si elle n'était pas tenue à N = 2048, le critère échouerait, et on le dirait. Élargir la tolérance pour faire passer le contrôle serait un court-circuit.

En pratique, 13 paires sur 16 ont suffi de N = 128. `basket` a demandé N = 1024.

### Quand la courbe a des angles

Pour `basket` et `payment`, doubler N ne divise l'erreur que par 1,4 à 2,1, au lieu de 4. Une explication possible, non vérifiée, tient aux **ReLU** de la tête de décision, la fonction $\max(0, u)$, qui a un angle en 0 ([étape 1, section 5](../step_1/noob-fr.md#5-le-mlp--un-calcul-position-par-position)). Quand un neurone ReLU bascule de « éteint » à « allumé » le long du chemin, le gradient saute brusquement. Pour une courbe qui saute, la règle des trapèzes ne gagne qu'un facteur 2 quand N double.

---

## 10. Ranger la conductance : par position, par tête

### Par position

Un point comme `trunk.5.mlp_out` a la forme `(1, L, 1024)` : une dimension de lot de taille 1, L positions, 1024 nombres par position. Le produit « gradient × changement » a la même forme. La conductance est la somme de tous ces produits. On peut donc la **regrouper** : en sommant seulement sur les 1024 nombres de chaque position, on obtient une conductance par position, de forme `(L,)`. La somme de ces L nombres redonne la conductance totale.

C'est ce que fait `per_index` (`attribution.py`, ligne 57). L'**axe de rangement** d'un point est déclaré dans `observation_points` :

- `position` : une ligne par position ;
- `marker` : une ligne par marqueur, pour les points de la fin de la tête ;
- `none` : aucun axe, pour l'embedding du type de question.

### Par tête

La sortie des 16 têtes d'une attention, `attn.z`, a la forme `(1, L, 16 × 64)` : 16 blocs de 64 nombres mis bout à bout, un par tête. En sommant sur chaque bloc, on obtient une conductance par position et par tête, de forme `(L, 16)`. C'est `per_head`, ligne 71.

### Accumuler sans perdre de précision

Chaque pas est calculé en float32 sur le processeur graphique (MPS). Les contributions, réduites par position, sont ensuite rapatriées sur le CPU en **un seul transfert** (`to_cpu`, ligne 136) et additionnées en **float64**, la double précision ([étape 1, section 16](../step_1/noob-fr.md#16-larithmétique-flottante-et-le-déterminisme)). L'erreur d'arrondi de la somme, sur jusqu'à 1024 pas, reste ainsi négligeable devant l'erreur d'intégration que l'on mesure.

---

## 11. Découper une attention en têtes, exactement

### Pourquoi c'est possible

Après les 16 têtes, une **projection de sortie** $W_O$ (une matrice) transforme $z$ en ce que la couche écrit dans le flux :

$$\text{out} = z\, W_O^\top.$$

Dans le tronc, cette projection n'a **pas de biais** : c'est une application **linéaire**, sans constante ajoutée. On peut donc écrire la sortie comme une somme de contributions, une par tête :

$$\text{out} = \sum_h z_h\, W_{O,h}^\top.$$

Par la règle de dérivation en chaîne, le gradient par rapport à $z$ vaut $g_z = g_\text{out}\, W_O$. On en déduit que **la somme des conductances des têtes égale la conductance de la sortie de la couche**.

### Exemple

On prend 2 têtes de dimension 1 et une sortie de dimension 1, avec $W_O = [2, -1]$, donc $\text{out} = 2 z_0 - z_1$.

- Gradient de la métrique par rapport à la sortie : $g_\text{out} = 3$. Donc $g_z = 3 \times [2, -1] = [6, -3]$.
- Changement le long d'un pas : $dz = [0{,}1 ;\ 0{,}2]$.
- Conductance de la tête 0 : $6 \times 0{,}1 = 0{,}6$. Celle de la tête 1 : $-3 \times 0{,}2 = -0{,}6$. Leur somme vaut 0.
- Conductance de la sortie : $3 \times (2 \times 0{,}1 - 0{,}2) = 0$. C'est la même chose.

Ici, les deux têtes se compensent exactement : chacune a un rôle, mais la couche, vue en bloc, n'en a aucun. C'est une raison de regarder les têtes une par une.

### Dans la tête de décision

La tête utilise `MultiheadAttention`, qui a un biais $b_O$ et n'expose pas $z$.

- **Le biais** est une constante : il ne change pas le long du chemin, donc il ne contribue à aucune conductance. L'égalité reste vraie.
- **$z$ est recalculé** à chaque pas à partir de l'entrée de l'attention (`head_attention_z`, `instrument.py`, ligne 412), comme à l'étape 1 ([section 10](../step_1/noob-fr.md#10-les-noyaux-fusionnés-et-les-grandeurs-recalculées)). Son gradient s'obtient par $g_z = g_\text{out}\, W_O$ (`attribution.py`, ligne 115).

Le contrôle (critère 5, `head_sums`, `verify.py`, ligne 135) compare la somme des 16 têtes à la conductance de la couche. Le pire écart vaut 3,7e-5 × |Δm|, pour une tolérance de 1e-3.

---

## 12. Composants : ce que mesure leur conductance

Un **composant** est ici quelque chose qui **écrit** dans le flux résiduel :

- la sortie d'un mixer : `trunk.{i}.attn` ou `trunk.{i}.conv`, lue au point `mixer_out` ;
- la sortie d'un MLP : `trunk.{i}.mlp`, au point `mlp_out` ;
- une tête d'attention : `trunk.{i}.attn.h{k}` ;
- l'attention, le MLP et les têtes des 2 couches de la tête de décision : `head.{j}.…`.

Il y en a 164 : 36 couches et 128 têtes. Leur liste est déduite des clés présentes dans les résultats (`components`, `localize.py`, ligne 82).

### Les parts ne s'additionnent pas d'une couche à l'autre

La conductance d'un composant compte **tous** les chemins qui partent de ce qu'il écrit, y compris ceux qui traversent les couches suivantes. Deux composants en série voient donc passer la même différence.

Exemple à deux couches :

```
h0 = x                      (entrée, de 0 à 1)
c1 = h0          ; h1 = h0 + c1 = 2x      (le composant 1 recopie son entrée)
c2 = 3 · h1      ; h2 = h1 + c2 = 8x      (le composant 2 triple la sienne)
m  = h2                     donc Δm = 8
```

- $C(c_2) = \int 1 \cdot dc_2 = 6$, soit 75 % de Δm.
- $C(c_1) = \int \frac{\partial m}{\partial c_1} \cdot dc_1 = \int 4\, dx = 4$, soit 50 %, car $m = 4 h_1$ et $h_1$ contient $c_1$.

La somme vaut 125 %. Le chemin $x \to c_1 \to c_2 \to m$ (qui vaut 3) est compté **dans les deux** composants. Une part de 96 % pour l'attention 10 et de 88 % pour le MLP de la tête ne se contredisent donc pas : la même différence traverse les deux.

C'est pour cela que la complétude ne se contrôle que sur des **coupes complètes**, et jamais sur une liste de composants.

---

## 13. La carte de flux

### Le principe

À chaque coupe complète, la conductance par position dit **où se trouve** la différence à ce stade du calcul. La somme sur les positions vaut toujours Δm (complétude). Seule la répartition entre positions change d'une coupe à l'autre.

Pour lire cette répartition, chaque position reçoit un **rôle**, déduit de la structure de la séquence (`role`, `localize.py`, ligne 47) :

- tokens modifiés ;
- reste du contexte ;
- question ;
- texte des options ;
- marqueurs ;
- délimiteurs.

La **carte de flux** donne, coupe après coupe, la part de Δm portée par chaque rôle.

### Ce qui la conserve, ce qui la déplace

Une opération **position par position**, comme un MLP ou une normalisation, ne mélange pas les positions. Ce qui entre à la position $p$ ressort à la position $p$. La conductance de chaque position est donc la même avant et après, exactement en théorie.

En voici la raison. Si $y_p = f(x_p)$, alors seul $y_p$ dépend de $x_p$. Le gradient en $x_p$ vaut donc la pente de $f$ appliquée au gradient en $y_p$. Le produit gradient × changement est ainsi le même des deux côtés.

Seuls les **mixers** déplacent la différence :

- une **convolution** d'une position vers ses voisines immédiates ;
- une **attention** de n'importe quelle position vers n'importe quelle autre.

Exemple à trois positions, où une attention recopie la position 1 vers la position 3 :

| Coupe | position 1 | position 2 | position 3 |
|---|---|---|---|
| avant l'attention | 100 % | 0 % | 0 % |
| après l'attention | 40 % | 0 % | 60 % |
| après le MLP qui suit | 40 % | 0 % | 60 % (conservé) |

`conservation` (`verify.py`, ligne 149) mesure cet écart entre coupes séparées seulement par des opérations position par position. Il vaut au plus 5,2e-3 × |Δm|, du même ordre que l'erreur d'intégration, dont il est une autre mesure.

### La position dominante

Un rôle regroupe plusieurs positions. Pour savoir laquelle porte l'essentiel, `analyse` (`localize.py`, ligne 157) retient à chaque coupe la **position dominante**, celle de plus grande |conductance|. C'est elle qui révèle, dans le README, que l'attention 8 écrit la différence sur le mot de la question qui correspond au fait modifié, par exemple `coffee` dans « Did Anna order coffee? ».

### Comment lire la carte médiane du README

Chaque case est la **médiane** sur les 16 paires de la part portée par un rôle à une coupe. La médiane est la valeur du milieu une fois les nombres triés. Elle résiste aux valeurs extrêmes : pour [1, 2, 3, 100], la moyenne vaut 26,5 et la médiane 2,5. Les paires à petit |Δm| produisent justement des parts extrêmes, jusqu'à 1964 %.

Une ligne en gras suit une couche d'attention. On y voit la différence quitter les tokens modifiés, passer à la question, puis aux marqueurs.

---

## 14. Lire la métrique à travers les couches

### Le principe

La tête de décision attend la sortie du tronc, après sa normalisation finale (`embedding_norm`). On peut lui donner à la place **l'état du flux résiduel d'une couche intermédiaire**, normalisé de la même façon, et regarder la décision qu'elle en tire. On obtient la décision que prendrait le modèle si le tronc s'arrêtait là.

C'est `metric_lens` (`attribution.py`, ligne 220). Elle applique les propres modules du modèle (`embedding_norm`, puis `decide`, `instrument.py`, ligne 196) à des états déjà lus pendant une passe normale. Le calcul du modèle n'est pas modifié.

À la sortie du tronc, c'est exactement le calcul du modèle : la lecture doit redonner la métrique de référence au bit près (critère 6).

### Ce qu'elle dit, et ce qu'elle ne dit pas

La tête n'a été entraînée que sur des sorties de tronc complètes. Aux couches intermédiaires, elle lit des états qu'elle n'a jamais vus. Une lecture faible ne veut donc pas dire que l'information est absente : elle peut être présente sous une forme que la tête ne sait pas encore lire.

C'est ce qu'observe le README. Après l'attention 10, les marqueurs portent déjà de 28 % à 77 % de Δm selon la carte de flux. Pourtant, la tête n'en lit que 0 % à 20 %. La différence est arrivée, mais elle n'est pas encore « mise en forme ».

---

## 15. Candidats, composants stables

### La règle, fixée à l'avance

Un composant est **candidat** pour une paire si sa conductance atteint 10 % de |Δm| en valeur absolue (`CANDIDATE_SHARE`, `localize.py`, ligne 32). La règle a été écrite dans le plan avant tout résultat. On ne l'ajuste pas après coup pour obtenir une liste plus courte : ce serait choisir la conclusion avant de la mesurer.

### Pourquoi elle sélectionne mal

D'après la section 12, une même différence traverse beaucoup de composants en série, et chacun a alors une conductance élevée. La règle retient ainsi de 24 à 36 couches sur 36. C'est un **résultat** de l'étape, consigné dans le README, pas un bug à corriger.

### Les composants stables

Pour y voir clair malgré tout, la synthèse (`synthesis`, `localize.py`) rapporte pour chaque composant :

- dans combien de paires il est candidat ;
- sa part **médiane** ;
- s'il garde **le même signe** dans toutes les paires, c'est-à-dire s'il pousse toujours dans le sens de Δm, ou toujours contre.

Un composant candidat partout et de même signe partout est un bon suspect pour l'étape 3. L'attention 10 en est l'exemple : elle porte au moins 86 % de Δm dans les 16 paires.

---

## 16. Comparer le premier ordre à la conductance

Le premier ordre (section 5) ne coûte qu'une passe, alors que la conductance en coûte N + 1. S'il donnait les mêmes candidats, il suffirait. `first_order_check` (`localize.py`, ligne 130) le mesure de trois façons, et `integrate` le calcule à la ligne 183 d'`attribution.py`.

**L'accord des signes.** C'est la part des composants où premier ordre et conductance ont le même signe. Elle n'est comptée que là où la conductance dépasse 1e-4, le seuil de signification. En dessous, le signe n'est que du bruit.

**La corrélation de rang de Spearman.** On remplace chaque valeur par son **rang** (0 pour la plus petite, 1 pour la suivante, etc.), puis on mesure si les deux classements montent ensemble. Elle vaut 1 si les classements sont identiques, 0 s'ils n'ont aucun rapport, et −1 s'ils sont inversés.

Exemple sur 4 composants :

| | c₁ | c₂ | c₃ | c₄ |
|---|---|---|---|---|
| Conductance | 5 | 1 | 3 | 2 |
| Rang | 3 | 0 | 2 | 1 |
| Premier ordre | 0,9 | 0,2 | 0,1 | 0,4 |
| Rang | 3 | 1 | 0 | 2 |

Les rangs concordent en partie (c₁ est premier des deux côtés), et la corrélation vaut 0,4. Les fonctions `ranks` et `spearman` (lignes 107 et 122) le calculent. Les ex aequo reçoivent leur rang moyen.

**Le rappel des candidats, et sa référence.** S'il y a K candidats, on prend les K composants de plus grand |premier ordre| et on compte combien sont des candidats.

Ce nombre ne veut rien dire seul. Si 28 composants sur 36 sont candidats, un tirage **au hasard** de 28 composants en contient déjà 28 / 36 ≈ 78 % en moyenne. Le README rapporte donc les deux.

Au niveau des couches, le premier ordre ne fait pas mieux que le hasard. Au niveau des têtes, il fait mieux, sans être fiable.

**La somme sur une coupe.** Sommé sur une coupe complète, le premier ordre donne l'approximation linéaire de Δm faite à partir de cet état. Elle vaudrait 100 % si le modèle était linéaire en aval de la coupe. Elle s'en approche aux marqueurs, près de la sortie, et s'en éloigne beaucoup à l'embedding, où tout le modèle est linéarisé.

---

## 17. Les fichiers produits et comment les lire

| Fichier | Contenu |
|---|---|
| `outputs/attributions/<id>.json` | Tout ce qui concerne une paire : alignement, annotations des positions, métriques, lecture de la métrique, historique des N, contrôles, conductance et premier ordre de chaque point, par position (et par tête). |
| `outputs/verify_report.json` | Le même contenu sans les tableaux par position, et les critères. |
| `outputs/localization.md` | La synthèse entre paires, puis une section par paire : carte de flux, position dominante, lecture de la métrique, classements, candidats, premier ordre. |
| `outputs/hypotheses.json` | Pour chaque paire, les candidats avec leur part et le rôle où ils écrivent, les repères de la carte de flux, les positions dominantes, et la synthèse. C'est l'entrée de l'étape 3. |

Pour lire une section de paire dans `localization.md` :

- **une ligne de la carte de flux**, par exemple `trunk.11.resid_pre | -2 % | -1 % | +4 % | +30 % | +53 % | +16 %` pour `sky`, se lit ainsi : à l'entrée de la couche 11, 53 % de la différence est portée par les marqueurs, 30 % par le texte des options et 16 % par les délimiteurs ;
- **une ligne de classement**, par exemple `trunk.10.attn | +97 % | +23 % | marqueurs | +54 %`, se lit ainsi : l'attention 10 porte 97 % de Δm en conductance, contre 23 % au premier ordre, et elle écrit surtout aux marqueurs, qui reçoivent d'elle 54 % de Δm.

---

## 18. Les fichiers de l'étape

| Fichier | Ce qu'il faut y regarder |
|---|---|
| `cases.py` | Les 16 paires, de simples données. |
| `instrument.py` | `encode` et `annotate` (sérialisation, rôles), `forward` et `decide` (point d'entrée différentiable, ligne 172 et ligne 196), `observation_points` (ligne 246, avec `axis`, `cut`, `batch`), `head_attention_z` (ligne 412). |
| `attribution.py` | `path_pass` (ligne 76, le hook d'interpolation), `integrate` (ligne 156, les trapèzes), `per_index` et `per_head` (rangement), `metric_lens` (ligne 220). |
| `verify.py` | Les tolérances en tête de fichier (lignes 44 à 61), `alignment`, `side_checks`, `attribute` (N adaptatif), `head_sums`, `conservation`, puis les critères dans `main`. |
| `localize.py` | `role`, `components`, `analyse` (carte de flux, positions dominantes, candidats, premier ordre), `synthesis`. |

---

## Glossaire

- **Alignement** — Propriété d'une paire dont les deux entrées ont même longueur, mêmes marqueurs et même structure, et ne diffèrent que par des tokens ordinaires.
- **Approximation au premier ordre** — $g(a) \cdot (X(a) - X(b))$ : on fait comme si la métrique variait en ligne droite entre b et a.
- **Attribution** — Répartition d'un effet observé entre les composants, sans rien modifier. S'oppose à l'intervention.
- **Axe de rangement** — Dimension selon laquelle on regroupe la conductance d'un point : positions, marqueurs, ou aucune.
- **Candidat** — Composant dont la conductance atteint 10 % de |Δm| pour une paire.
- **Carte de flux** — Part de Δm portée par chaque rôle de position, à chaque coupe complète.
- **Complétude** — Égalité entre la somme des conductances d'une coupe complète et Δm. L'écart mesuré est l'erreur d'intégration.
- **Composant** — Ce qui écrit dans le flux résiduel : sortie d'un mixer, d'un MLP, ou d'une tête d'attention.
- **Composant stable** — Composant candidat dans (presque) toutes les paires et de même signe dans toutes.
- **Conductance** — $C_X = \int_0^1 \frac{\partial m}{\partial X} \cdot \frac{dX}{d\alpha}\, d\alpha$ : part de Δm qui passe par le changement de X le long du chemin.
- **Conservation** — Égalité, en théorie, de la conductance de chaque position avant et après une opération position par position.
- **Contrefactuel** — Version d'une entrée où l'on a changé un seul détail.
- **Coupe complète** — Ensemble de grandeurs par lequel passe tout le calcul qui mène à la décision.
- **Δm** — $m(a) - m(b)$, la différence de métrique de décision entre les deux entrées d'une paire.
- **Feuille (du graphe)** — Tenseur à partir duquel l'autograd peut dériver ; `requires_grad_(True)` en fait une.
- **float64** — Nombres à virgule flottante en double précision, utilisés pour accumuler les conductances.
- **Intervention** — Modification délibérée du calcul pour observer la conséquence (étape 3).
- **Inversion** — Changement de signe de la métrique entre a et b : la décision du modèle change.
- **Lecture de la métrique à travers les couches** — Décision obtenue en appliquant la normalisation finale et la tête à l'état d'une couche intermédiaire.
- **Médiane** — Valeur du milieu d'une liste triée ; peu sensible aux valeurs extrêmes.
- **N** — Nombre de pas du chemin.
- **Non-intrusion** — Garantie que la lecture ne change pas le calcul : (a) l'API seule et (c) le point d'entrée sans gradient donnent les mêmes probabilités au bit près.
- **Paire contrefactuelle** — Une entrée a (réponse humaine *yes*) et une entrée b (réponse *no*) qui ne diffèrent que par un ou deux tokens.
- **Part de Δm** — Conductance divisée par Δm, en pourcentage. Une part négative s'oppose à la différence.
- **Position dominante** — Position de plus grande |conductance| à une coupe.
- **Positions modifiées** — Positions où les tokens de a et de b diffèrent, calculées par comparaison.
- **Projection de sortie ($W_O$)** — Matrice qui transforme la sortie des têtes en ce que l'attention écrit dans le flux.
- **Rappel** — Part des candidats retrouvés parmi les composants de plus grand |premier ordre|.
- **Règle des trapèzes** — Approximation d'une intégrale par une somme d'aires de trapèzes entre points réguliers.
- **Rôle d'une position** — Tokens modifiés, contexte, question, options, marqueurs ou délimiteurs, déduit de la structure de la séquence.
- **Seuil d'analyse** — |Δm| ≥ 0,01 : en dessous, 1 % de Δm tomberait sous le bruit numérique, et la paire n'est pas analysée.
- **Spearman (corrélation de rang)** — Corrélation entre les rangs de deux listes de valeurs ; 1 si les classements sont identiques.
- **Tirage au hasard (rappel de référence)** — Rappel moyen obtenu en choisissant K composants au hasard : K divisé par le nombre de composants.
