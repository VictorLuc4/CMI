# Étape 0 — Les concepts expliqués

Ce document s'adresse à un ingénieur qui n'a jamais travaillé avec des réseaux de neurones. Il explique, dans l'ordre, tout ce qu'il faut savoir pour comprendre [main.py](main.py) et [README.md](README.md).

Aucun concept n'est utilisé avant d'avoir été expliqué. Un glossaire figure à la fin.

---

## 1. Ce que fait l'étape 0, en une phrase

On télécharge un modèle de décision, on lui donne un petit texte (le *contexte*) et une question fermée, et on lit sa réponse : une probabilité pour *oui* et une probabilité pour *non*.

---

## 2. Un réseau de neurones est une fonction avec beaucoup de paramètres

Une fonction ordinaire, par exemple $y = 2x + 1$, a deux nombres fixés : 2 et 1. Ce sont ses **paramètres**.

Un réseau de neurones est une fonction du même genre, en beaucoup plus grande :

- elle prend des nombres en entrée et rend des nombres en sortie ;
- entre les deux, elle enchaîne des opérations simples : multiplications, additions et quelques fonctions non linéaires ;
- ses paramètres, qu'on appelle aussi **poids**, n'ont pas été écrits à la main. Ils ont été **appris** pendant l'**entraînement** : on a montré au réseau des millions d'exemples, et on a ajusté les poids petit à petit pour que ses sorties ressemblent aux réponses attendues.

Le modèle utilisé ici, `d1-omni-600M`, compte **587 143 681 paramètres**, soit environ 600 millions, d'où « 600M » dans son nom. Une fois l'entraînement terminé, ces poids sont figés. Utiliser le modèle consiste seulement à **évaluer la fonction** sur une nouvelle entrée. On appelle cela l'**inférence**.

Le point essentiel pour ce projet est le suivant. La fonction est entièrement connue : on a tous les poids et toutes les opérations. Mais avec 600 millions de nombres, personne ne peut « lire » pourquoi elle rend tel résultat. C'est ce que le projet cherche à rendre possible.

---

## 3. Les tenseurs : les tableaux de nombres que le réseau manipule

Un **tenseur** est un tableau de nombres à une ou plusieurs dimensions :

| Nombre de dimensions | Nom courant | Exemple de forme |
|---|---|---|
| 0 | scalaire | `()`, par exemple la probabilité 0.9974 |
| 1 | vecteur | `(1024,)`, une liste de 1024 nombres |
| 2 | matrice | `(36, 1024)`, 36 lignes de 1024 nombres |
| 3 et plus | tenseur | `(1, 36, 1024)` |

La **forme** (*shape*) donne la taille de chaque dimension. Dans ce projet, on la note entre parenthèses. Par exemple, `(36, 1024)` veut dire « 36 positions de texte, chacune décrite par 1024 nombres ».

La bibliothèque **PyTorch** (`import torch`, ligne 10 de `main.py`) fournit les tenseurs et toutes les opérations dessus. Le modèle d1 est écrit avec PyTorch.

---

## 4. La précision numérique : float32 ou float16

Un ordinateur stocke un nombre à virgule sur un nombre fixe de bits :

- **float32** utilise 32 bits, soit environ 7 chiffres significatifs ;
- **float16** utilise 16 bits, soit environ 3 chiffres significatifs, et occupe deux fois moins de mémoire.

À chaque opération, le résultat est arrondi à la précision disponible. Sur des milliards d'opérations, ces arrondis s'accumulent.

Le modèle a été entraîné en float32, et c'est cette précision que l'on utilise (`DTYPE = torch.float32`, ligne 28). Plus tard, on comparera des valeurs internes très proches les unes des autres. On veut alors qu'une différence observée vienne du calcul lui-même, et non d'un arrondi.

---

## 5. Le device : sur quel processeur le calcul s'exécute

Un réseau de neurones fait essentiellement des multiplications de matrices. Un **GPU** (processeur graphique) en fait des milliers en parallèle, là où un **CPU** en enchaîne peu à la fois.

- Sur un Mac à puce Apple, l'accès au GPU passe par **MPS** (*Metal Performance Shaders*).
- Ligne 24 de `main.py`, on choisit MPS s'il est disponible, sinon le CPU.
- Ligne 49, `model.to(DEVICE)` copie tous les poids dans la mémoire du device choisi. Les poids et les données doivent se trouver sur le même device pour pouvoir être combinés.

Un même calcul peut donner des résultats très légèrement différents sur CPU et sur MPS : les opérations n'y sont pas exécutées dans le même ordre, donc les arrondis diffèrent. L'étape 1 mesurera ces écarts.

---

## 6. Hugging Face, les révisions et `trust_remote_code`

**Hugging Face Hub** est une plateforme qui héberge des modèles. Chaque modèle est un dépôt git, comme un dépôt de code. Celui de d1 contient :

- `model.safetensors`, les 587 millions de poids (2,35 Go) ;
- `config.json`, la description de l'architecture : nombre de couches, tailles, etc. ;
- `tokenizer.json`, le découpage du texte en tokens (voir la section 7) ;
- des fichiers Python (`modeling_d1.py`, `encoder.py`, `prompt.py`, etc.), qui contiennent **le code de la fonction** elle-même.

La bibliothèque **transformers** sait télécharger et charger ces dépôts. C'est le rôle de `AutoModel.from_pretrained(...)`, ligne 46. Au premier lancement, tout est téléchargé dans `~/.cache/huggingface`. Ensuite, tout est lu localement.

Deux paramètres de cet appel méritent une explication :

- **`trust_remote_code=True`.** L'architecture d1 est récente et n'est pas incluse dans transformers. Son code est fourni par le dépôt du modèle, et transformers l'exécute. Autrement dit, **on exécute du code Python téléchargé sur internet**. C'est un risque réel : si le dépôt changeait, un code différent s'exécuterait sur la machine.
- **`revision=REVISION`** (ligne 21). C'est l'identifiant d'un commit git précis du dépôt. On est ainsi certain d'utiliser toujours les mêmes poids et le même code, celui qui a été relu. C'est à la fois une mesure de sécurité et une condition de reproductibilité.

---

## 7. La tokenisation : du texte aux nombres

Un réseau de neurones ne manipule que des nombres. Le texte doit donc être converti, en deux temps :

1. On le **découpe en tokens**, des morceaux de mots tirés d'un vocabulaire fixe. Celui de d1 en compte 65 536.
2. On remplace chaque token par son **identifiant** (*id*), c'est-à-dire son numéro dans le vocabulaire.

Exemple réel, tiré du premier cas :

| Texte | Tokens | Ids |
|---|---|---|
| `The sky is blue.` | `The`, `Ġsky`, `Ġis`, `Ġblue`, `.` | 1098, 12123, 856, 7043, 523 |

Le symbole `Ġ` signifie « précédé d'une espace ». `Ġsky` et `sky` sont deux tokens différents.

Il existe aussi des **tokens spéciaux**, qui ne correspondent à aucun texte et servent de balises : début de séquence, début du contexte, début de la question, etc. Le code de d1 s'en sert pour structurer l'entrée (voir la section 11).

---

## 8. L'embedding : des ids aux vecteurs

Un id comme 12123 n'est qu'un numéro. Il ne dit rien du sens de `Ġsky`. La première opération du réseau est donc l'**embedding** : une grande table de 65 536 lignes sur 1024 colonnes, qui associe à chaque id un vecteur de 1024 nombres. Cette table fait partie des poids appris.

Après cette étape, notre séquence de 36 ids devient un tenseur de forme `(36, 1024)`. Tout le reste du calcul transforme ce tableau.

---

## 9. La passe forward

Une **passe forward** est l'évaluation de la fonction, depuis l'entrée jusqu'à la sortie : les tokens passent par l'embedding, puis par toutes les couches du réseau, et l'on obtient la sortie. Les poids ne sont pas modifiés.

Deux détails de `main.py` s'y rattachent :

- **`model.eval()`** (ligne 53) bascule le modèle en mode évaluation. Certains mécanismes ne servent qu'à l'entraînement : le *dropout*, par exemple, met à zéro des valeurs au hasard. En mode évaluation, ils sont désactivés, et la même entrée donne toujours la même sortie.
- **`model.probabilities(...)`** (ligne 69) effectue une passe forward complète et renvoie les probabilités.

---

## 10. Modèle génératif ou modèle de décision

Les modèles les plus connus, comme ChatGPT, sont **génératifs**. Ils produisent une réponse token par token : une passe forward donne le token suivant, on l'ajoute à l'entrée, on recommence, et ainsi de suite. Ils sont **causaux**, c'est-à-dire que chaque position ne « voit » que les tokens qui la précèdent.

```
Génératif (causal) :     "Le ciel est"  → passe →  "bleu"  → passe →  "."  → ...
Décision (d1) :          contexte + question + options  → UNE passe →  un score par option
```

d1 est un **modèle de décision** :

- il ne génère aucun texte ;
- toutes les options possibles font partie de l'entrée, et une seule passe forward donne un score pour chacune ;
- son réseau principal est un **encodeur bidirectionnel** : chaque position peut lire toutes les autres, avant comme après elle.

C'est pratique pour notre projet. Il n'y a qu'un seul calcul à comprendre par décision, et la réponse n'est pas noyée dans un texte libre qu'il faudrait analyser.

---

## 11. Comment d1 pose une question oui/non

Une question **`noul`** est une question oui/non (ligne 63). Le code de d1 transforme le contexte, la question et les deux options en **une seule séquence de tokens**. Voici celle du premier cas, simplifiée :

```
<début> <contexte> The sky is blue. <question> Is the sky blue?
        <option> <mask> false: no, the statement does not hold </option>
        <option> <mask> true: yes, the statement holds </option> <décision>
```

La séquence réelle, token par token, figure dans [README.md](README.md#what-the-model-receives). On y voit que :

- chaque option est précédée d'un token spécial **`<mask>`**, appelé ici **marqueur** ;
- le contexte et la question n'ont pas de balise de fin : la balise suivante en tient lieu.

Le réseau traite toute la séquence en une seule fois :

```
tokens (36)  →  embedding (36, 1024)  →  tronc : 16 couches (36, 1024)
             →  tête de décision (36, 1024)  →  lecture aux 2 marqueurs (2, 1024)
             →  scorer  →  2 logits
```

- Le **tronc** est la partie principale du réseau : 16 couches qui transforment progressivement les vecteurs. Grâce à la bidirectionnalité, le vecteur de chaque marqueur peut intégrer l'information du contexte, de la question et de son option.
- La **tête de décision** est un petit réseau final. Il lit le vecteur à la position de chaque marqueur et en tire **un seul nombre par option**, appelé **logit**.

Le détail interne du tronc et de la tête sera expliqué à l'étape 1.

---

## 12. Des logits aux probabilités : le softmax

Un **logit** est un score brut, sans unité. Il peut être négatif, et seul l'écart entre les logits a un sens. Pour obtenir des probabilités positives dont la somme vaut 1, on applique le **softmax** :

$$P(\text{option}_i) = \frac{e^{z_i}}{\sum_j e^{z_j}}$$

Exemple numérique avec deux logits $z = [1, 3]$ :

- $e^1 \approx 2.72$ et $e^3 \approx 20.09$, dont la somme vaut $22.81$ ;
- les probabilités valent donc $[2.72 / 22.81,\ 20.09 / 22.81] = [0.119,\ 0.881]$.

L'option au plus grand logit est la plus probable.

### La température

Avant le softmax, d1 divise les logits par une **température** $T$. Avec $T = 2$, les logits $[1, 3]$ deviennent $[0.5, 1.5]$, et les probabilités passent de $[0.119, 0.881]$ à $[0.269, 0.731]$. Une température supérieure à 1 rend donc le modèle moins catégorique.

La valeur de $T$ a été réglée par les auteurs du modèle pour que les probabilités soient **calibrées**. Cela signifie que, parmi toutes les fois où le modèle annonce 0.8, il a raison environ 80 % du temps. Pour une question oui/non sur du texte, $T = 1.666$.

### Le cas de deux options

Avec deux options seulement, le softmax se simplifie. Tout dépend de l'**écart** entre les deux logits :

$$P(\text{yes}) = \frac{1}{1 + e^{-(z_\text{true} - z_\text{false})/T}}$$

Cette fonction en forme de S s'appelle la **sigmoïde**. La décision entière se résume donc à **un seul nombre**, $z_\text{true} - z_\text{false}$ :

- s'il est positif, la réponse est *yes* ;
- s'il est négatif, la réponse est *no* ;
- plus il est éloigné de zéro, plus le modèle est confiant.

En inversant la formule à partir des probabilités obtenues, on retrouve cet écart pour nos deux cas :

| Contexte | P(yes) | $z_\text{true} - z_\text{false}$, déduit |
|---|---|---|
| The sky is blue. | 0.9974 | ≈ 9.90 |
| The sky is green. | 0.6486 | ≈ 1.02 |

Les étapes suivantes chercheront à expliquer d'où vient ce nombre : quelles parties du calcul le font monter, et lesquelles le font baisser.

---

## 13. Une décision et une probabilité ne sont pas une explication

Ligne 72, la décision est simplement l'option la plus probable. Le script affiche ensuite P(yes), P(no) et la décision.

Dans le second cas, le modèle répond *yes* avec P(yes) = 0.65, alors que le contexte affirme que le ciel est vert. Cela montre que la réponse n'est pas une simple lecture du contexte : ce que le modèle a appris du monde pendant son entraînement pèse aussi dans le calcul.

Mais **ces trois nombres ne disent pas pourquoi**. Le modèle a-t-il ignoré le mot « green » ? L'a-t-il lu, puis l'a-t-il fait passer après une connaissance plus forte ? Ou a-t-il compris la question comme portant sur le monde, et non sur le texte ? Le score de confiance ne permet pas de trancher.

C'est précisément la thèse du projet ([doc/GOAL.md](../doc/GOAL.md)). Pour répondre, il faut ouvrir la fonction et examiner les calculs qu'elle effectue réellement. Ce travail commence à l'étape 1.

---

## 14. La reproductibilité de l'environnement : uv

**uv** est un gestionnaire de projets Python. Il s'appuie sur deux fichiers :

- `pyproject.toml` liste les dépendances du projet : `torch`, `transformers` et `torchvision` (le README explique pourquoi ce dernier est nécessaire) ;
- `uv.lock` fige la version exacte de chaque bibliothèque installée, y compris les dépendances de ces dépendances.

`uv run step_0/main.py` exécute le script dans cet environnement précis. Combiné à la révision épinglée du modèle, on obtient le même code, les mêmes poids et les mêmes bibliothèques à chaque exécution.

---

## 15. Relire `main.py` avec ces concepts

| Lignes | Ce qui se passe | Section |
|---|---|---|
| 10, 13 | Import de PyTorch et du chargeur de modèles Hugging Face | 3, 6 |
| 16, 21 | Le modèle à charger et sa révision exacte | 6 |
| 24 | Choix du device : MPS ou CPU | 5 |
| 28 | Choix de la précision : float32 | 4 |
| 35-38 | Les cas, sous forme de données : un contexte et une question chacun | 1 |
| 46 | Téléchargement ou lecture du cache, puis chargement des poids et du code | 6 |
| 49 | Copie des poids sur le device | 5 |
| 53 | Passage en mode évaluation | 9 |
| 63 | Construction d'une question `noul` (oui/non) | 11 |
| 69 | Une passe forward : tokenisation, embedding, tronc, tête, softmax | 7 à 12 |
| 72 | Décision : l'option la plus probable | 13 |

---

## Glossaire

| Terme | Définition |
|---|---|
| **Bidirectionnel** | Se dit d'un réseau où chaque position peut lire toutes les autres, avant et après elle. |
| **Calibration** | Propriété des probabilités d'un modèle qui correspondent à sa fréquence réelle de bonnes réponses. |
| **Causal** (modèle) | Se dit d'un réseau où chaque position ne lit que les positions précédentes. C'est le cas des modèles génératifs. Ce sens est différent de « causal » dans *interprétabilité causale*. |
| **Contexte** (*state*) | Le texte sur lequel porte la question. |
| **Device** | Le processeur qui exécute le calcul : CPU, GPU, MPS. |
| **Embedding** | Table apprise qui associe à chaque id de token un vecteur de nombres (ici 1024). |
| **Entraînement** | Phase, antérieure à ce projet, pendant laquelle les poids ont été ajustés sur des exemples. |
| **float32 / float16** | Formats de nombres à virgule sur 32 ou 16 bits. Ils diffèrent en précision et en mémoire. |
| **Inférence** | Utilisation d'un modèle entraîné sur une nouvelle entrée, sans modifier ses poids. |
| **Logit** | Score brut d'une option, avant transformation en probabilité. |
| **Marqueur** (`<mask>`) | Token spécial placé devant chaque option, dont la tête de décision lit le vecteur. |
| **Modèle de décision** | Modèle qui note des options fournies en entrée, en une passe forward, sans générer de texte. |
| **Modèle génératif** | Modèle qui produit sa réponse token par token, par passes forward successives. |
| **MPS** | Interface d'accès au GPU des Mac à puce Apple. |
| **`noul`** | Type de question oui/non dans d1. |
| **Paramètres / poids** | Les nombres appris qui définissent la fonction du réseau. |
| **Passe forward** | Évaluation du réseau, de l'entrée jusqu'à la sortie. |
| **Révision** | Identifiant d'un commit précis d'un dépôt, qui fige poids et code. |
| **Sigmoïde** | $\sigma(x) = 1 / (1 + e^{-x})$, la forme que prend le softmax à deux options. |
| **Softmax** | Transformation de logits en probabilités positives de somme 1. |
| **Température** | Diviseur appliqué aux logits avant le softmax, qui règle la confiance affichée. |
| **Tenseur** | Tableau de nombres à une ou plusieurs dimensions, décrit par sa forme. |
| **Tête de décision** | Petit réseau final qui transforme les vecteurs des marqueurs en logits. |
| **Token / id** | Morceau de texte du vocabulaire, et son numéro. |
| **Tronc** | Partie principale du réseau (16 couches), qui transforme les vecteurs de toutes les positions. |
| **`trust_remote_code`** | Option qui autorise transformers à exécuter le code Python fourni par le dépôt du modèle. |
