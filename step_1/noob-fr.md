# Étape 1 — Les concepts expliqués

Ce document s'adresse à un ingénieur qui découvre les réseaux de neurones. Il explique, dans l'ordre, tout ce qu'il faut savoir pour comprendre le code de l'étape 1 et son [README.md](README.md).

Il suppose lu le [noob-fr.md de l'étape 0](../step_0/noob-fr.md). Ce document-là explique ce que sont un tenseur, sa forme, un token, un embedding, une passe forward, un logit, le softmax, la température et la métrique $z_\text{true} - z_\text{false}$. Ces notions sont rappelées en une phrase quand elles reviennent ici.

Un glossaire figure à la fin.

---

## 1. Ce que fait l'étape 1, en une phrase

On ouvre le modèle pour **lire tous ses calculs intermédiaires** pendant qu'il décide. On mesure aussi **à quel point la décision dépend de chacun d'eux** : c'est le gradient. Enfin, on **prouve que cette observation ne change pas la décision**.

On n'interprète encore rien : on construit l'instrument de mesure, et on vérifie qu'il est fiable.

---

## 2. Le calcul de d1 vu de l'intérieur

À l'étape 0, le modèle était une boîte noire : du texte entrait, deux probabilités sortaient. Voici l'intérieur. Les formes de tenseurs sont données pour une séquence de $L$ tokens (36 pour « The sky is blue. »).

```
ids (L,)
  │  embedding : chaque id devient un vecteur de 1024 nombres
  ▼
(1, L, 1024)  ← le "1" est la dimension de lot : une seule séquence à la fois
  │
  │  TRONC : 16 couches. Chacune lit le flux résiduel et y ajoute deux contributions :
  │    1. un "mixer" (convolution courte ou attention), qui mélange les positions entre elles
  │    2. un MLP, qui transforme chaque position séparément
  ▼
(1, L, 1024)
  │  normalisation finale
  │
  │  TÊTE DE DÉCISION : + embedding du type de question, puis 2 couches transformer
  ▼
(1, L, 1024)
  │  on ne garde que les 2 positions <mask> (une par option)
  ▼
(1, 2, 1024)
  │  scorer : un petit réseau qui transforme chaque vecteur en un seul nombre
  ▼
2 logits [z_false, z_true]  →  métrique z_true − z_false  →  P(yes) = sigmoïde(métrique / T)
```

La **dimension de lot** (*batch*) permet en général de traiter plusieurs séquences en même temps. Ici, on en traite toujours une seule, d'où le `1` en tête des formes.

Les sections 3 à 8 décrivent chaque brique. Les sections 9 et suivantes décrivent la façon dont on les observe.

---

## 3. Le flux résiduel : le tableau blanc partagé

C'est le concept le plus important pour lire le modèle.

À chaque position de la séquence, il y a un vecteur de 1024 nombres. Pris ensemble, ces vecteurs forment le **flux résiduel** (*residual stream*). Chaque couche **lit** ce flux, calcule quelque chose, puis **ajoute** son résultat au flux, au lieu de le remplacer :

```
h = h + mixer(norm(h))     # le mixer écrit sa contribution
h = h + mlp(norm(h))       # le MLP écrit la sienne
```

Une analogie utile : le flux résiduel est un **tableau blanc**. Chaque couche y lit ce qui est écrit, puis y ajoute ses propres notes sans rien effacer. À la fin, la tête de décision lit le tableau.

Exemple avec des vecteurs de 2 nombres au lieu de 1024 :

| | valeur |
|---|---|
| flux avant la couche | $[1.0,\ 2.0]$ |
| contribution du mixer | $[0.5,\ -1.0]$ |
| flux après le mixer | $[1.5,\ 1.0]$ |
| contribution du MLP | $[-0.2,\ 0.3]$ |
| flux après la couche | $[1.3,\ 1.3]$ |

Dans le code, on nomme ces états `resid_pre` (avant la couche), `resid_mid` (après le mixer) et `resid_post` (après le MLP). On nomme les contributions `mixer_out` et `mlp_out`. Le contrôle de cohérence `resid_pre + mixer_out = resid_mid` (dans `verify.py`, fonction `coherence`, ligne 132) vérifie exactement l'addition du tableau ci-dessus.

---

## 4. La normalisation

Avant de lire le flux, chaque bloc le **normalise** : il ramène chaque vecteur à une taille standard, pour que les calculs restent dans une plage de valeurs stable.

Le tronc utilise **RMSNorm**. Chaque vecteur est divisé par la racine de la moyenne de ses carrés, puis multiplié par des poids appris $w$ :

$$\text{RMSNorm}(x) = \frac{x}{\sqrt{\text{moyenne}(x^2) + \varepsilon}} \cdot w$$

Exemple avec $x = [3, 4]$ et $w = [1, 1]$ : la moyenne des carrés vaut $(9 + 16) / 2 = 12.5$, sa racine vaut $3.536$, et le résultat vaut $[0.849,\ 1.131]$.

La tête utilise **LayerNorm**, qui retire d'abord la moyenne du vecteur. L'idée est la même.

Point important pour l'observation : la normalisation **ne modifie pas le flux**. Elle en fait une copie normalisée pour le bloc qui suit. C'est pour cela qu'on lit le flux résiduel **à l'entrée** des normalisations (`operator_norm`, `ffn_norm`).

---

## 5. Le MLP : un calcul position par position

Le **MLP** (*multi-layer perceptron*) transforme le vecteur de chaque position **indépendamment des autres positions**. Il agrandit d'abord le vecteur (de 1024 à 4608 nombres dans le tronc), lui applique une fonction non linéaire, puis le réduit à 1024 nombres.

Les 4608 valeurs intermédiaires sont souvent appelées **neurones**. On les lit au point `mlp.hidden`.

Le tronc utilise une variante appelée **SwiGLU** :

$$\text{MLP}(x) = W_2\big(\text{SiLU}(W_1 x) \odot W_3 x\big)$$

- $W_1$, $W_2$ et $W_3$ sont des matrices de poids.
- $\odot$ est le produit élément par élément.
- $\text{SiLU}(u) = u \cdot \sigma(u)$, où $\sigma$ est la sigmoïde. C'est une courbe **lisse** : elle n'a pas d'angle.

La tête utilise un MLP classique avec **ReLU**, qui vaut $\text{ReLU}(u) = \max(0, u)$. Cette courbe a un **angle** en $u = 0$ : sa pente passe brusquement de 0 à 1. Ce détail compte pour les différences finies (section 14).

---

## 6. La convolution courte : chaque position ne voit que ses voisines

Dix des seize couches du tronc utilisent comme mixer une **convolution courte** (`ShortConv`). C'est le moyen le plus simple de mélanger les positions entre elles.

1. Une projection (`in_proj`) produit trois vecteurs de 1024 nombres à chaque position : $B$, $C$ et $x$. On les lit ensemble au point `conv.bcx`.
2. À chaque position $p$, on combine $B \cdot x$ de trois positions : la précédente, $p$ elle-même et la suivante, avec trois poids appris $w_0$, $w_1$ et $w_2$ par canal :
   $$y_p = w_0 (Bx)_{p-1} + w_1 (Bx)_p + w_2 (Bx)_{p+1}$$
3. On multiplie par $C$, puis une projection de sortie (`out_proj`) écrit le résultat dans le flux. On lit $C \cdot y$ au point `conv.out_pre`.

Une couche de convolution ne propage donc l'information **que d'une position vers ses voisines**. C'est exactement ce que montre la vue brute des divergences (`outputs/divergence.md`). Changer « blue » en « green » ne modifie d'abord que les positions voisines. La question, plus loin dans la séquence, n'est touchée qu'après la première couche d'**attention**.

---

## 7. L'attention : chaque position peut lire toutes les autres

Six couches du tronc (2, 5, 8, 10, 12, 14) et les deux couches de la tête utilisent comme mixer l'**attention**. C'est le mécanisme qui permet à une position de récupérer de l'information n'importe où dans la séquence.

### Le principe

Chaque position produit trois vecteurs :

- une **requête** $q$ : ce que je cherche ;
- une **clé** $k$ : ce que je contiens ;
- une **valeur** $v$ : ce que je transmets si l'on me choisit.

Pour une position donnée, on compare sa requête aux clés de toutes les positions par un produit scalaire. On transforme ces **scores** en poids positifs de somme 1 par un softmax. Ce sont les **poids d'attention**. On fait enfin la moyenne des valeurs, pondérée par ces poids.

### Exemple avec 3 positions

Supposons que la requête de la position 1 obtienne les scores $[2, 1, 0]$ avec les clés des positions 1, 2 et 3.

- Le softmax donne $[e^2, e^1, e^0] / (e^2 + e^1 + e^0) = [0.665,\ 0.245,\ 0.090]$.
- Avec les valeurs $v_1 = [1, 0]$, $v_2 = [0, 1]$ et $v_3 = [1, 1]$, la sortie vaut :
  $$0.665 \cdot [1, 0] + 0.245 \cdot [0, 1] + 0.090 \cdot [1, 1] = [0.755,\ 0.335]$$

La position 1 a donc surtout lu sa propre valeur, un peu celle de la position 2 et très peu celle de la position 3.

Le tableau de tous ces poids, pour toutes les paires de positions, forme une matrice $L \times L$ appelée **pattern d'attention**. On le stocke au point `attn.pattern`.

### Les raffinements utilisés par d1

- **Plusieurs têtes.** On fait ce calcul 16 fois en parallèle, avec des projections différentes. Chaque tête travaille sur des vecteurs de 64 nombres. Les 16 sorties sont mises bout à bout ($16 \times 64 = 1024$), ce qui donne le point `attn.z`. Une projection de sortie écrit ensuite le résultat dans le flux.
- **GQA** (*grouped-query attention*). Dans le tronc, il y a 16 têtes de requête mais seulement 8 têtes de clés et valeurs : chaque paire de têtes de requête partage les mêmes clés et valeurs. C'est pour cela que `attn.k` a la forme `(1, L, 8, 64)` alors que `attn.q` a la forme `(1, L, 16, 64)`.
- **RoPE** (*rotary position embedding*). Avant le produit scalaire, $q$ et $k$ sont « tournés » d'un angle qui dépend de leur position. Le score dépend ainsi de la distance entre les deux positions, et le modèle sait qui est près de qui.
- **Normalisation de q et k.** Elle se fait avant RoPE, d'où les points `attn.q` et `attn.k`, lus en sortie de `q_layernorm` et `k_layernorm`.
- **Bidirectionnel.** Chaque position peut lire toutes les autres, avant comme après elle (voir l'étape 0, section 10). Aucun masque n'interdit de regarder « le futur ».

---

## 8. La tête de décision

La tête prend le flux en sortie du tronc et procède en quatre temps :

1. elle ajoute à toutes les positions un vecteur appris qui dépend du **type de question** (oui/non, choix, note) : c'est le point `head.type_emb` ;
2. elle applique **deux couches transformer** classiques (`nn.TransformerEncoderLayer` de PyTorch). Chacune comprend une attention à 16 têtes, puis un MLP à ReLU, chacun précédé d'une LayerNorm et entouré d'une connexion résiduelle ;
3. elle **extrait** les vecteurs aux positions des deux marqueurs `<mask>` : c'est le point `head.markers` ;
4. elle passe chacun de ces vecteurs dans le **scorer** (LayerNorm, couche linéaire, GELU, couche linéaire), qui rend un logit par option : c'est le point `head.logits`.

---

## 9. Les hooks : poser des capteurs sans toucher au moteur

Un réseau PyTorch est composé de **modules** (`nn.Module`) : une couche linéaire, une normalisation, une attention, une couche entière, etc. PyTorch permet d'attacher à n'importe quel module une fonction appelée automatiquement à chaque passage dans ce module. Cette fonction s'appelle un **hook**. Il en existe deux sortes :

- un **forward pre-hook**, appelé juste **avant** le module, avec ses entrées ;
- un **forward hook**, appelé juste **après** le module, avec ses entrées et sa sortie.

Un hook peut **lire** les valeurs et les ranger quelque part. Il peut aussi **renvoyer** une nouvelle valeur, qui remplace alors l'entrée ou la sortie du module.

Nos hooks de lecture ne renvoient **rien** (`None`), donc ils ne remplacent rien. Ils sont définis dans `instrument.py`, fonction `_reader` (ligne 360), et attachés par `attach_readers` (ligne 386).

```python
# Hook de lecture : range la sortie du module dans `store`, sans la modifier.
def post_hook(module, args, output):
    store[name] = output      # pas de "return" : la sortie continue telle quelle
```

**Pourquoi lire certains états à l'entrée du module suivant ?** Les états du flux résiduel (`resid_pre`, `resid_mid`) sont produits par une addition (`h = h + x`) écrite directement dans la boucle du tronc. Ce n'est pas un module, donc on ne peut pas y attacher de hook. On lit donc ces états au moment où ils **entrent** dans le module suivant, la normalisation (section 4).

La liste complète des 145 points lus est **générée** à partir de la structure du modèle chargé (`observation_points`, ligne 252) et documentée dans `outputs/catalogue.md`.

Un seul type de hook **modifie** le calcul : celui qui ajoute une perturbation, dans `verify.py` (`attach_perturbation`, ligne 200). Il ne sert qu'à vérifier les gradients (sections 14 et 15) et n'est jamais actif pendant une capture.

---

## 10. Les noyaux fusionnés et les grandeurs recalculées

Un **noyau** (*kernel*) est la routine qui exécute une opération sur le processeur : un produit de matrices, un softmax, etc.

Pour aller plus vite, les bibliothèques utilisent des **noyaux fusionnés**, qui enchaînent plusieurs opérations en une seule routine. L'attention en est l'exemple typique. La fonction `scaled_dot_product_attention` calcule les scores, le softmax et la moyenne pondérée d'un seul tenant, **sans jamais stocker le pattern d'attention** en mémoire.

Le pattern n'existe donc nulle part, et on ne peut pas le lire avec un hook. On le **recalcule** à partir de ce qu'on a lu ($q$ et $k$, plus RoPE). C'est la fonction `recompute` (`instrument.py`, ligne 504). Puis on **vérifie** que ce recalcul est juste : le pattern recalculé, appliqué aux valeurs lues, doit redonner la sortie réelle des têtes (`attn.z`). L'écart mesuré est d'au plus $1.0 \times 10^{-6}$ en relatif.

---

## 11. L'annotation des positions

Pour qu'une mesure soit lisible, il faut savoir à quoi correspond chaque position : est-ce un mot du contexte, un mot de la question ou un marqueur ?

La séquence suit toujours le même format, défini par le code du modèle :

```
<bos> <state> contexte <q> question (<opt> <mask> texte de l'option </opt>)+ <decide>
```

La fonction `annotate` (`instrument.py`, ligne 135) parcourt la séquence et attribue un **segment** à chaque position. Chaque délimiteur ouvre un nouveau segment : `bos`, `state`, `question`, `option` ou `decide`. Elle indique aussi l'option concernée et marque les positions `<mask>`.

Elle ne dépend **que de la structure** de la séquence, jamais de son contenu. Elle fonctionne donc pour n'importe quelle question, comme l'exige la règle « rien de spécifique à un exemple ».

---

## 12. Le gradient : la sensibilité de la décision

### L'idée

Le **gradient** d'une sortie par rapport à une grandeur intermédiaire répond à une question précise : *si je change très légèrement cette grandeur, de combien la sortie change-t-elle ?*

Exemple avec une fonction de deux variables, $f(x_1, x_2) = 3x_1 - 2x_2 + x_1 x_2$, au point $(1, 2)$ :

- $f(1, 2) = 3 - 4 + 2 = 1$ ;
- la **dérivée partielle** par rapport à $x_1$ vaut $\partial f / \partial x_1 = 3 + x_2 = 5$ ;
- la dérivée partielle par rapport à $x_2$ vaut $\partial f / \partial x_2 = -2 + x_1 = -1$ ;
- le **gradient** est le vecteur des dérivées partielles : $[5, -1]$.

On le vérifie en augmentant $x_1$ de $0.01$ : $f(1.01, 2) = 3.03 - 4 + 2.02 = 1.05$. La sortie a bien augmenté de $0.05 = 5 \times 0.01$.

### Dans notre cas

La sortie est la **métrique de décision** $z_\text{true} - z_\text{false}$ (voir l'étape 0, section 12) : positive pour *yes*, négative pour *no*. Pour chaque point lu, par exemple `trunk.5.mlp_out` de forme `(1, L, 1024)`, le gradient a **la même forme** que le point. Chacun de ses nombres dit à quel point la métrique réagirait à un petit changement de la valeur correspondante.

### Ce que le gradient dit, et ce qu'il ne dit pas

Le gradient est une information **locale** : il décrit la pente au point exact où l'on se trouve. Si la fonction est courbée, ou présente des angles comme ReLU, un changement plus grand peut avoir un effet très différent de ce que prédit la pente. C'est pourquoi le gradient, à lui seul, ne prouve aucune causalité. Les interventions des étapes suivantes seront nécessaires.

---

## 13. Autograd : comment PyTorch calcule les gradients

Calculer à la main les dérivées d'un réseau de 600 millions de paramètres est impossible. PyTorch le fait automatiquement : c'est l'**autograd**.

1. **Pendant la passe forward**, si le mode gradient est actif, PyTorch enregistre chaque opération effectuée et ce dont elle dépend. On obtient un **graphe de calcul**.
2. **Pendant la passe arrière** (*backward*), PyTorch parcourt ce graphe à l'envers, de la sortie vers les entrées. Il applique la **règle de dérivation en chaîne** : si $m = g(h)$ et $h = f(x)$, alors $\partial m / \partial x = (\partial m / \partial h) \cdot (\partial h / \partial x)$.

Trois détails du code s'y rattachent :

- **`torch.no_grad()`** désactive l'enregistrement du graphe. C'est plus rapide et c'est le mode de l'API publique du modèle.
- **`torch.autograd.grad(métrique, [tenseurs])`** renvoie le gradient de la métrique par rapport à chaque tenseur de la liste, en une seule passe arrière. Il est appelé dans `run`, à la ligne 466 de `instrument.py`.
- **`.tolist()`** convertit un tenseur en liste Python. L'API publique le fait sur les probabilités, ce qui **coupe le graphe**, et aucun gradient n'est alors possible. C'est pour cela que l'étape construit son propre **point d'entrée différentiable** (`forward`, ligne 187). C'est une copie fidèle de l'assemblage du modèle, mais qui s'arrête aux logits, sans conversion en liste.

---

## 14. Les différences finies : vérifier un gradient « à la main »

### La formule

Pour vérifier une dérivée sans autograd, on fait ce qu'on a fait à la section 12 : on change un peu l'entrée et on regarde de combien la sortie change. La version la plus précise est la **différence finie centrée** :

$$f'(x) \approx \frac{f(x + s) - f(x - s)}{2s}$$

Exemple avec $f(x) = x^3$ en $x = 1$, dont la dérivée exacte vaut 3 :

| pas $s$ | estimation | erreur |
|---|---|---|
| 0.1 | $(1.331 - 0.729) / 0.2 = 3.01$ | 0.01 |
| 0.01 | $(1.030301 - 0.970299) / 0.02 = 3.0001$ | 0.0001 |

L'erreur est divisée par 100 quand le pas est divisé par 10 : elle est proportionnelle à $s^2$. On l'appelle **erreur de troncature**, et elle vient de la courbure de la fonction.

### Le dilemme du pas

Sur ordinateur, réduire le pas ne marche pas indéfiniment. Avec un pas minuscule, $f(x + s)$ et $f(x - s)$ sont presque égaux, et leur différence est noyée dans les erreurs d'arrondi (section 16). On a donc deux erreurs qui varient en sens contraire :

```
erreur
  │\                         /
  │ \  arrondis         courbure
  │  \                     /
  │   \___             ___/
  │       \___________/
  └──────────────────────────── taille du pas
         trop petit   bon   trop grand
```

L'étude `fd_study.py` mesure cette courbe sur tous les cas et tous les points. Le meilleur pas est celui qui fait varier la métrique d'environ 0.01 (voir le README).

### Dans un espace à des milliers de dimensions

Un point comme `trunk.5.mlp_out` contient $L \times 1024$ nombres. On ne vérifie pas chaque nombre séparément. On vérifie la **dérivée dans une direction** : la direction $u$ du gradient lui-même, ramenée à une longueur 1. Dans cette direction, la dérivée attendue est exactement la **norme** du gradient (sa longueur $\|g\|$). Si le gradient calculé était faux (mauvais tenseur, mauvais signe, mauvaise échelle), la différence finie ne retrouverait pas cette norme.

### L'extrapolation de Richardson

Puisque l'erreur de troncature vaut environ $a \cdot s^2$, on peut l'éliminer en combinant deux pas :

$$\frac{4 \cdot D(s/2) - D(s)}{3}$$

où $D(s)$ est la différence finie au pas $s$. Le terme en $s^2$ s'annule. Sur ce modèle, Richardson au pas 0.1 fait mieux que la différence centrée au même pas (62.8 % des points sous $10^{-3}$, contre 42.6 %), mais moins bien que la différence centrée au pas 0.01 (78.8 %). L'erreur ne se réduit donc pas au seul terme en $s^2$ (voir le README).

### Les limites rencontrées

Le point le plus mal vérifié est `head.1.attn_in`, l'entrée de l'attention de la dernière couche de la tête. C'est le pire point à tous les pas, sauf au plus petit, où les arrondis dominent partout (`outputs/fd_study.md`). Son gradient est parmi les plus petits du catalogue : 20 à 500 fois plus petit que la médiane, selon le cas. Or le pas est choisi pour que la métrique varie d'une quantité fixe. Plus le gradient est petit, plus il faut aller loin, et plus la courbure de la fonction se fait sentir.

Un petit gradient ne suffit pourtant pas à l'expliquer : `head.1.mlp_out` a un gradient encore plus petit et se vérifie bien. Une différence entre les deux : le chemin qui part de `head.1.attn_in` traverse le softmax de l'attention et la ReLU de la tête (section 5), qui a un angle ; celui qui part de `head.1.mlp_out` n'en traverse aucun. C'est une hypothèse, pas un résultat établi.

Ce n'est pas un défaut du gradient, dont la plomberie est vérifiée exactement (section 15), mais une limite de la méthode de vérification. C'est aussi un avertissement pour la suite : à ces endroits, la pente ne prédit pas bien l'effet d'un changement de taille réaliste.

---

## 15. Le contrôle exact de plomberie

Les différences finies vérifient deux choses à la fois :

- que **autograd** calcule juste, ce qui est le travail de PyTorch, testé par des millions d'utilisateurs ;
- que **notre plomberie** est juste : le tenseur dont on rapporte le gradient est bien celui qui circule dans le calcul.

Le second point est notre vraie responsabilité. On le vérifie **exactement**, sans arrondi ni pas, par une astuce (`gradient_plumbing`, `verify.py`, ligne 236) :

1. on ajoute au point un tenseur $\delta$ **rempli de zéros** mais déclaré différentiable (`torch.zeros_like(x, requires_grad=True)`, ligne 251) ;
2. puisque $\delta = 0$, la passe forward donne exactement les mêmes valeurs ;
3. le gradient de la métrique par rapport à $\delta$ est, par définition, le gradient par rapport au point ;
4. il doit donc être **identique au bit près** au gradient lu par nos hooks.

Il l'est pour les 145 points des 8 cas, soit 1160 comparaisons sur 1160.

---

## 16. L'arithmétique flottante et le déterminisme

### Les calculs en float32 ne sont pas exacts

Un nombre float32 n'a qu'environ 7 chiffres significatifs (voir l'étape 0, section 4). Chaque opération arrondit son résultat. Conséquence surprenante : **l'ordre des opérations change le résultat**. En float32 :

- $(10^8 + 1) - 10^8 = 0$, car $10^8 + 1$ s'arrondit à $10^8$ ;
- $(10^8 - 10^8) + 1 = 1$.

Un produit de matrices fait des milliers d'additions. Selon le noyau utilisé, il ne les fait pas dans le même ordre, et les derniers chiffres du résultat diffèrent.

### Déterminisme et identité au bit près

- Un calcul est **déterministe** si, relancé à l'identique (même entrée, même noyau, même device), il donne exactement le même résultat. On l'a vérifié : 5 exécutions identiques par cas, sur MPS comme sur CPU.
- Deux résultats sont **identiques au bit près** si tous leurs nombres sont exactement égaux, jusqu'au dernier bit. On le teste avec `torch.equal`. Une simple addition refaite avec les mêmes opérandes donne toujours le même résultat au bit près, c'est pourquoi certains contrôles de cohérence ont une **tolérance nulle**.
- Un recalcul par un autre chemin (section 10) ne peut pas être identique au bit près. On mesure alors l'**écart relatif** : l'écart maximal divisé par la plus grande valeur de référence. On le compare à une tolérance ($10^{-5}$, soit environ 80 fois la précision relative du float32, $1.19 \times 10^{-7}$).

---

## 17. Quand PyTorch change de chemin de calcul sans prévenir

PyTorch choisit lui-même le noyau à utiliser, selon les circonstances. L'étape en a mis deux cas en évidence :

- **Sur CPU, le chemin rapide de la tête.** `nn.TransformerEncoderLayer` dispose d'un noyau fusionné très rapide (le *fast path*). PyTorch ne l'utilise que si aucun hook n'est attaché à la couche et si le mode gradient est inactif. Attacher un simple hook de lecture fait donc basculer la couche sur le chemin normal, et les derniers chiffres de P(yes) changent (au plus $6 \times 10^{-8}$). C'est pour cela que le CPU n'est pas le device de référence.
- **Sur MPS, l'attention en mode gradient.** On compare, point par point, les activations de la passe avec gradient à celles de la passe sans gradient, dans l'ordre du calcul. Dans les 8 cas, le premier point qui diffère est `trunk.2.attn.z`, la sortie des têtes de la première couche d'attention, alors que $q$, $k$ et $v$ sont encore identiques. C'est donc le calcul de l'attention lui-même (`scaled_dot_product_attention`) qui change quand le gradient est actif. L'explication la plus probable est que PyTorch choisit un autre noyau, capable de préparer la passe arrière ; son code n'a pas été inspecté. L'écart se propage ensuite à tout ce qui suit, et atteint au plus $2 \times 10^{-5}$ sur la métrique. Sur CPU, les deux passes sont identiques au bit près.

D'où l'organisation de `run` (`instrument.py`, ligne 409) :

- une **passe sans gradient**, identique au bit près à l'API publique, fournit les sorties et les activations ;
- une **seconde passe, avec gradient**, ne sert qu'aux gradients. Son écart avec la première est mesuré et rapporté.

---

## 18. Le bruit numérique

Le même modèle, avec les mêmes poids et la même entrée, donne sur MPS et sur CPU des métriques qui diffèrent d'au plus $5.1 \times 10^{-5}$. Les deux calculs sont légitimes : la différence vient uniquement de l'ordre des opérations dans les noyaux.

Cet écart est une bonne mesure du **bruit numérique**. Aux étapes suivantes, un effet sur la métrique plus petit que ce bruit ne pourra pas être distingué d'un simple arrondi. On ne pourra donc pas le considérer comme réel.

---

## 19. Le stockage des captures

Une capture est écrite en deux fichiers :

- un fichier **safetensors** contient les tenseurs : activations et gradients. C'est un format simple, qui stocke uniquement des nombres, avec leur nom et leur forme. Il ne permet pas d'exécuter du code à l'ouverture, contrairement au format `pickle` de Python. On peut le relire sans le modèle ;
- un fichier **JSON** contient le contexte : le cas, l'environnement, les tokens annotés, les probabilités et la métrique.

Une capture complète pèse environ 1,8 Mo par token. Le pattern d'attention, de taille $L \times L$, grossit plus vite que le reste quand la séquence s'allonge.

---

## 20. Lire la vue brute des divergences

`compare_pairs.py` compare deux cas qui ne diffèrent que d'un détail (« blue » et « green », par exemple). Pour chaque état du flux résiduel et chaque position $p$, il calcule l'**écart relatif** entre les deux vecteurs :

$$\frac{\|a_p - b_p\|}{\|a_p\|}$$

où $\|\cdot\|$ est la longueur du vecteur. Il vaut 0 si les deux cas sont identiques à cette position, et environ 1 si le vecteur a changé autant que sa propre taille.

Le tableau obtenu (`outputs/divergence.md`) montre **quand** et **où** la différence se propage. Il dit dans quelles couches elle atteint la question, puis les marqueurs. Il ne dit **pas pourquoi**, et ne prouve rien de causal : c'est un point de départ pour formuler des hypothèses à l'étape 2.

---

## 21. Les fichiers de l'étape

| Fichier | Rôle | Concepts |
|---|---|---|
| `cases.py` | Les cas de travail et les paires, sous forme de données | 11 |
| `instrument.py` | Chargement, point d'entrée différentiable, points d'observation, hooks, recalculs, annotations, stockage | 2 à 13, 17, 19 |
| `catalogue.py` | Génère `outputs/catalogue.md` | 9 |
| `capture.py` | Capture, sauvegarde, relecture et coûts | 19 |
| `verify.py` | Toutes les vérifications ; échoue si un critère n'est pas tenu | 3, 10, 14 à 18 |
| `fd_study.py` | Étude des tailles de pas des différences finies | 14 |
| `compare_pairs.py` | Vue brute des divergences entre paires | 20 |

---

## Glossaire

| Terme | Définition |
|---|---|
| **Annotation** | Rôle de chaque position (segment, option, marqueur), déduit de la structure de la séquence. |
| **Attention** | Mixer qui permet à chaque position de lire toutes les autres, par une moyenne pondérée de leurs valeurs. |
| **Autograd** | Mécanisme de PyTorch qui calcule automatiquement les gradients à partir du graphe de calcul. |
| **Bit près (identique au)** | Tous les nombres sont exactement égaux, jusqu'au dernier bit. |
| **Bruit numérique** | Variation d'un résultat due uniquement aux arrondis et à l'ordre des opérations. |
| **Chemin rapide** (*fast path*) | Noyau fusionné que PyTorch utilise pour certaines couches quand rien ne l'en empêche (hook, gradient). |
| **Clé, requête, valeur** | Les trois vecteurs que chaque position produit pour l'attention. |
| **Convolution courte** | Mixer qui combine chaque position avec ses deux voisines immédiates. |
| **Déterministe** | Qui donne exactement le même résultat quand on le relance à l'identique. |
| **Différence finie centrée** | Estimation d'une dérivée par $(f(x+s) - f(x-s)) / 2s$. |
| **Dimension de lot** (*batch*) | Première dimension d'un tenseur, qui permet de traiter plusieurs séquences à la fois (ici une seule). |
| **Écart relatif** | Écart maximal divisé par la plus grande valeur de référence. |
| **Erreur de troncature** | Erreur d'une différence finie due à la courbure de la fonction ; proportionnelle à $s^2$. |
| **Extrapolation de Richardson** | Combinaison de deux différences finies qui élimine l'erreur en $s^2$. |
| **Flux résiduel** | Les vecteurs de toutes les positions, que chaque couche lit et complète par addition. |
| **GQA** | Attention où plusieurs têtes de requête partagent les mêmes clés et valeurs. |
| **Gradient** | Vecteur des dérivées partielles : sensibilité de la sortie à chaque valeur d'un tenseur. |
| **Graphe de calcul** | Enregistrement des opérations de la passe forward, utilisé par autograd. |
| **Hook** | Fonction attachée à un module PyTorch, appelée avant (*pre-hook*) ou après (*hook*) son exécution. |
| **LayerNorm / RMSNorm** | Normalisations qui ramènent chaque vecteur à une taille standard. |
| **MLP** | Bloc qui transforme chaque position indépendamment, en passant par une dimension plus grande. |
| **Mixer** | Bloc d'une couche qui mélange les positions entre elles : convolution courte ou attention. |
| **Module** | Brique d'un réseau PyTorch (`nn.Module`), à laquelle on peut attacher des hooks. |
| **Neurone** | Une des valeurs intermédiaires d'un MLP (point `mlp.hidden`). |
| **Noyau** (*kernel*) / **noyau fusionné** | Routine qui exécute une opération sur le processeur ; version qui en enchaîne plusieurs sans stocker les intermédiaires. |
| **Passe arrière** (*backward*) | Parcours du graphe de calcul à l'envers pour calculer les gradients. |
| **Pattern d'attention** | Matrice $L \times L$ des poids d'attention d'une tête. |
| **Plomberie (contrôle de)** | Vérification exacte que le gradient lu correspond bien au tenseur qui circule dans le calcul. |
| **Point d'entrée différentiable** | Notre copie de l'assemblage du modèle, qui garde le graphe de calcul jusqu'aux logits. |
| **Point d'observation** | Un tenseur intermédiaire lu par un hook, identifié par un nom stable. |
| **ReLU, SiLU, GELU** | Fonctions non linéaires ; ReLU a un angle en 0, SiLU et GELU sont lisses. |
| **RoPE** | Rotation de $q$ et $k$ selon leur position, qui rend l'attention sensible aux distances. |
| **safetensors** | Format de fichier qui ne stocke que des tenseurs, sûr et relisable sans le modèle. |
| **Tête d'attention** | Un des 16 calculs d'attention menés en parallèle dans une couche. |
| **Tolérance** | Écart maximal accepté pour qu'un contrôle soit considéré comme tenu. |
