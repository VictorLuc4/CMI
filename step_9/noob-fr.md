# Étape 9 — Les concepts expliqués

Ce document s'adresse à un ingénieur qui découvre les réseaux de neurones et l'interprétabilité. Il explique, dans l'ordre, tout ce qu'il faut pour comprendre le code de l'étape 9 et son [README.md](README.md).

Il suppose lus les `noob-fr.md` des étapes [3](../step_3/noob-fr.md), [4](../step_4/noob-fr.md) et [8](../step_8/noob-fr.md). Leurs notions sont rappelées en quelques phrases, avec un lien vers leur explication complète.

Un glossaire figure à la fin.

---

## 1. Ce que fait l'étape 9, en une phrase

L'étape 8 disait : « le modèle a répondu non surtout à cause de *cette phrase* ». L'étape 9 suit cette phrase **à l'intérieur** du modèle. Par quels composants, et à quelles positions de la séquence, son effet passe-t-il pour arriver jusqu'à la décision ?

---

## 2. Ce qu'il faut avoir en tête

- **Le score** \(m = z_\text{oui} - z_\text{non}\) : positif, le modèle répond oui ; négatif, non ([étape 6, section 2](../step_6/noob-fr.md#2-ce-quil-faut-avoir-en-tête)).
- **La phrase citée** : la phrase du dossier dont le retrait fait le plus reculer le score vers l'autre réponse ([étape 8, section 4](../step_8/noob-fr.md#4-la-phrase-citée)). Son explication a reçu un verdict, « fiable » ou « non fiable », après cinq examens ([étape 8, section 5](../step_8/noob-fr.md#5-les-cinq-examens-version-phrase)).
- **Le masquage** : remplacer des jetons par le jeton de remplissage `<|pad|>`, qui ne porte aucun sens. La séquence garde sa longueur ([étape 6, section 6](../step_6/noob-fr.md#6-deux-façons-denlever-et-pourquoi-deux)).
- **Une intervention** : pendant le calcul sur une entrée, on remplace la valeur d'un point par celle qu'il avait sur une autre entrée ([étape 3, sections 3 et 4](../step_3/noob-fr.md#3-intervenir--remplacer-une-valeur-pendant-le-calcul)).
- **Le débruitage D et le bruitage N** : les deux directions d'une intervention, en part de l'écart \(\Delta m\) entre les deux entrées ([étape 3, section 5](../step_3/noob-fr.md#5-deux-directions--débruitage-et-bruitage)).
- **Une unité** : un composant (le mixer ou le MLP d'une couche) pris à un rôle de position. Exemple : le MLP de la couche 0 de la tête, aux marqueurs, `head.0.mlp@marqueurs` ([étape 3, section 6](../step_3/noob-fr.md#6-les-unités--un-composant-à-un-rôle-de-position)).
- **Nécessité, suffisance, spécificité, part du modèle** d'un ensemble d'unités ([étape 3, sections 13 à 15](../step_3/noob-fr.md#13-les-ensembles--nécessité-et-suffisance)).
- **La règle gloutonne** et **l'intervention de chemin** ([étape 4, sections 6 et 9](../step_4/noob-fr.md#6-ce-que-lintervention-remplace-et-ce-quelle-fige)).

---

## 3. Le problème des étapes 2 à 4 : il fallait deux textes

Une intervention compare deux calculs. Aux étapes 2 à 4, ces deux calculs venaient de deux textes **jumeaux**, écrits à la main, qui ne différaient que par un mot :

```
a : The sky is blue.   →  oui
b : The sky is green.  →  non
```

Les deux séquences avaient la même longueur, donc chaque position de l'une correspondait à la même position de l'autre. C'est ce qui permet de dire « à la position 5, remplace la valeur de a par celle de b ».

Mais pour une décision réelle, celle d'un dossier de prêt par exemple, personne n'a écrit de jumeau. C'était le blocage.

---

## 4. La paire générée : la décision et la même sans sa phrase

L'idée de l'étape 9 est de **fabriquer** le jumeau à partir de la décision elle-même. On prend l'entrée réelle \(x\), puis on masque la phrase citée pour obtenir \(x'\) :

```
x  : … The applicant has two cats .  Should the loan be approved? …
x' : … <pad> <pad> <pad> <pad> <pad> <pad>  Should the loan be approved? …
```

Les deux séquences ont la même longueur : le masquage remplace, il ne retire rien. Toutes les positions se correspondent, et les marqueurs ne bougent pas. Les outils des étapes 3 et 4 s'appliquent alors **tels quels**.

C'est `prepare` qui construit la paire (`interventions.py`, ligne 110). Elle contrôle aussi que les seules positions qui diffèrent sont exactement celles de la phrase citée.

L'écart à expliquer est

\[
\Delta m = m(x) - m(x'),
\]

le poids par masquage de la phrase citée, déjà mesuré à l'étape 8. `verify.py` vérifie qu'il est identique au bit près à celui de l'étape 8.

Exemple, `inv_strong_2` (« Is company A a good investment? ») : la phrase citée est « Its chief executive enjoys sailing on weekends. ».

```
m(x)  = -0,62   (réponse non)
m(x') = +0,65   (sans la phrase, la réponse serait oui)
Δm    = -1,27
```

---

## 5. Six rôles de position

Chaque position reçoit un rôle, calculé à partir de la structure de la séquence (`role`, `interventions.py`, ligne 75) :

| Rôle | Positions |
|---|---|
| `citée` | les jetons de la phrase citée, les seules qui diffèrent entre \(x\) et \(x'\) |
| `contexte` | les jetons des autres phrases du dossier |
| `question` | les jetons de la question |
| `options` | les textes des deux options (« false: no, … », « true: yes, … ») |
| `marqueurs` | les deux jetons `<|mask|>`, où la tête lit la décision |
| `délimiteurs` | le début de séquence et les jetons qui séparent les segments |

36 composants × 6 rôles donnent **216 unités**.

---

## 6. Pourquoi la phrase « voyage »

Le modèle est **bidirectionnel** : à chaque couche d'attention, chaque position peut lire toutes les autres. L'information de la phrase citée part donc de ses propres positions et se recopie, couche après couche, vers d'autres positions, jusqu'aux marqueurs.

Les composants n'ont pas tous la même portée :
- un **MLP** calcule position par position, et ne mélange rien ;
- une **convolution** courte ne lit que ses voisines immédiates ;
- une **attention** peut aller chercher l'information n'importe où.

C'est pourquoi les unités au rôle `citée` des premières couches (qui lisent la phrase là où elle est écrite) et les unités aux `marqueurs` des dernières couches (qui portent la décision) sont les deux bouts du chemin.

Un détail utile : la convolution de la couche 0 ne voit que trois positions de part et d'autre. À une position éloignée de la phrase citée, sa sortie est exactement la même dans \(x\) et dans \(x'\). L'intervention ne change alors rien, et le **raccourci exact** évite la passe ([étape 3, section 10](../step_3/noob-fr.md#10-le-raccourci-exact)).

---

## 7. Le circuit d'une seule décision

À l'étape 4, on cherchait un circuit **commun** à 16 paires, et il couvrait 95 % du modèle. Ici, on cherche un circuit **par décision**, avec la même règle gloutonne (`greedy`, `circuit.py`, ligne 29) :

1. on part de l'ensemble vide ;
2. à chaque tour, on essaie d'ajouter chacune des unités restantes, et on garde celle qui donne la plus grande **suffisance** \(S\) ;
3. on s'arrête dès que \(S \ge 0{,}80\).

À chaque tour, on garde la meilleure unité, même si aucune ne fait monter \(S\) : la suffisance peut donc baisser d'un tour à l'autre, puis remonter d'un coup quand un chemin se complète. Pour `log_stock_1`, elle descend de 0,614 à 0,303 sur les derniers tours, puis saute à 1,323.

La suffisance d'un ensemble \(H\) se mesure ainsi : toutes les unités **hors** de \(H\) reçoivent leur valeur de \(x'\), comme si elles n'avaient jamais vu la phrase. Seules les unités de \(H\) voient encore la phrase. On regarde quelle part de \(\Delta m\) survit :

\[
S(H) = \frac{m(x \leftarrow x' \text{ hors de } H) - m(x')}{\Delta m}.
\]

Pour `inv_strong_2`, la recherche s'arrête à 24 unités, avec \(S = 0{,}817\). Les premières unités ajoutées n'apportent presque rien seules : \(S\) reste proche de 0 pendant les quatre premiers tours. Un chemin ne sert que s'il est complet, du début jusqu'à la décision. C'est la **non-additivité** déjà vue à l'étape 6 ([section 10](../step_6/noob-fr.md#10-la-non-additivité)), cette fois à l'intérieur du modèle.

Chaque tour essaie jusqu'à 216 unités, à environ 32 ms la passe, soit près de 7 secondes. Un circuit de 24 unités prend donc quelques minutes ; un circuit de 170 unités, plus de 25 minutes.

---

## 8. Mesurer le circuit trouvé

`circuit_measures` (`circuit.py`, ligne 67) mesure :

- **la nécessité** \(N\) : on prive toutes les unités du circuit de la phrase. Quelle part de \(\Delta m\) disparaît ?
- **la reproduction** : le circuit seul garde-t-il la réponse de \(x\) ?
- **l'inversion** : neutraliser le circuit donne-t-il la réponse de \(x'\) ?
- **la part du modèle** : les cases (composant, position) couvertes, sur les 36 × L cases du calcul. Une unité aux marqueurs ne couvre que 2 positions : elle pèse peu dans cette part ;
- **la spécificité** : on tire 100 ensembles de même taille hors du circuit (graine 0), et on mesure leur nécessité. La valeur

\[
p = \frac{1 + \#\{\text{ensembles au hasard qui effacent au moins autant}\}}{101}
\]

est petite si le circuit fait nettement mieux que le hasard. Si le circuit dépasse 108 unités, la moitié de 216, il ne reste pas assez d'unités hors de lui pour tirer des ensembles de même taille. La spécificité est alors **indéfinie**, et le rapport le dit.

Pour `inv_strong_2` :

```
24 unités, 4,6 % du calcul
S = 81,7 %   N = 99,7 %
p = 0,218 : 21 ensembles au hasard sur 100 effacent au moins autant
```

**Pourquoi la nécessité ne discrimine pas.** Priver de la phrase n'importe quel ensemble qui contient quelques écritures tardives aux marqueurs suffit à tout effacer. Beaucoup d'ensembles au hasard y arrivent, et c'est pourquoi \(p\) n'est pas petit. L'étape 3 l'avait déjà constaté : la nécessité sature ([README de l'étape 3](../step_3/README.md#what-this-implies-for-step-4)). La suffisance, elle, est exigeante : les unités hors du circuit ne voient plus du tout la phrase.

---

## 9. Les arêtes et le graphe

Un circuit dit **quelles** unités portent l'effet, pas **comment** elles se le passent. Les arêtes le disent. L'intervention de chemin de l'étape 4 (`path_run`, `paths.py`, ligne 96) mesure l'effet qui passe par un seul chemin d'un émetteur vers un récepteur, en figeant tous les autres.

On mesure trois sortes d'arêtes (`circuit_edges`, `paths.py`, ligne 161) :

1. **de la phrase citée vers chaque unité du circuit** : qui lit la phrase ?
2. **entre unités du circuit**, dans le sens du calcul : qui passe l'effet à qui ?
3. **de chaque unité vers la décision** : qui écrit directement ce que la tête lit aux marqueurs ?

Le nombre d'arêtes du deuxième type croît comme le carré de la taille du circuit : 320 arêtes pour 24 unités, plus de 14 000 pour 169.

Le **graphe** d'une décision rassemble ces nœuds et ces arêtes, chacun avec son D et son N. Il est écrit en JSON, pour une machine, et en Markdown, pour un humain (`graph_of` et `graph_md`, `report.py`, lignes 86 et 96).

Pour `inv_strong_2` :

```
phrase citée ──D 148,3 %──▶ trunk.0.conv@citée          (la lit à ses positions)
              …
head.0.mlp@marqueurs ──N 73,0 %──▶ décision             (l'écriture directe la plus forte)
head.1.mlp@marqueurs ──N 21,8 %──▶ décision
```

Un D de 148 % veut dire que ce seul chemin restaure plus que tout l'écart. C'est encore la non-additivité : les autres chemins, eux, tirent en sens inverse.

---

## 10. Le complément de justification

La justification de l'étape 8 est reprise mot pour mot. `section` (`report.py`, ligne 119) y ajoute « Par où passe l'effet de la phrase citée ». Cette section donne, en clair :
- l'écart que l'on suit ;
- la taille, la part, la suffisance, la nécessité et la spécificité du circuit ;
- les trois unités qui lisent le plus la phrase, et les trois écritures directes les plus fortes.

Chaque nombre de cette section est retrouvé dans les mesures de la décision (`allowed_numbers`, `report.py`, ligne 168). Un nombre inventé ferait échouer le rapport.

---

## 11. Des principes ? Le recouvrement entre circuits

« Sur quels principes repose la décision » demande plus qu'un circuit par décision : il faut que des mécanismes **se retrouvent** d'une décision à l'autre. On le mesure par l'**indice de Jaccard** de deux circuits :

\[
J(A, B) = \frac{|A \cap B|}{|A \cup B|}.
\]

Exemple : si \(A\) a 10 unités, \(B\) en a 12, et 6 sont communes, alors \(J = 6 / (10 + 12 - 6) = 6/16 = 0{,}375\). Il vaut 1 pour deux circuits identiques, et 0 pour deux circuits sans unité commune.

La prédiction P4 compare le Jaccard médian des paires de décisions **du même domaine** (deux dossiers de logistique, par exemple) à celui des paires de **domaines différents**.

---

## 12. La corrélation de rang

Pour savoir si deux grandeurs montent ensemble, la taille du circuit et \(|\Delta m|\) par exemple, on peut comparer leurs **rangs** plutôt que leurs valeurs. On classe les décisions par taille de circuit, puis par \(|\Delta m|\), et on mesure à quel point les deux classements se ressemblent. C'est la **corrélation de Spearman** (`spearman`, `report.py`, ligne 203).

Exemple à trois décisions :

```
décision   taille   rang   |Δm|   rang
A            24      0     1,27     1
B            28      1     1,02     0
C           209      2    11,69     2
```

Les deux classements sont presque les mêmes : seuls A et B sont échangés. La corrélation vaut 1 si les classements sont identiques, −1 s'ils sont inversés, et autour de 0 s'ils n'ont rien à voir. Sur les 11 décisions de l'étape, elle vaut 0,78.

---

## 13. Le rejeu sans la recherche

`replay.py` repart du seul manifeste : le contexte, la question, les positions de la phrase citée et le circuit trouvé. Il reconstruit la paire, puis recalcule les scores, les 216 effets, les mesures du circuit et toutes les arêtes. Il les compare au bit près aux mesures enregistrées.

Il ne refait pas la recherche gloutonne. C'est la procédure qui **choisit** le circuit, elle prend plusieurs heures, et son résultat est une donnée du rejeu. On vérifie quand même que la suffisance recalculée est exactement celle de la fin de la recherche.

---

## 14. Les fichiers produits, et comment les lire

| Fichier | Contenu |
|---|---|
| `outputs/verify.json` | Les six contrôles d'exactitude, par décision |
| `outputs/measures/<id>.json` | Pour chaque décision : les scores, les 216 effets ; pour les fiables, le circuit, l'historique de la recherche, les mesures et les arêtes |
| `outputs/manifest.json` | Tout ce qu'il faut pour rejouer |
| `outputs/replay.json` | Le résultat du rejeu, par décision |
| `outputs/graphs/<id>.json`, `<id>.md` | Le graphe d'une décision fiable |
| `outputs/justifications/<id>.md` | La justification de l'étape 8 et la section ajoutée |
| `outputs/report.json`, `report.md` | Synthèse, comparaison, prédictions, critères |

---

## 15. Les fichiers de l'étape

| Fichier | Rôle |
|---|---|
| `claims.py` | Paramètres, seuils et prédictions, fixés avant la mesure |
| `source.py` | Lecture des décisions et des justifications de l'étape 8 |
| `instrument.py` | Boucle du tronc recopiée, avec ses points nommés |
| `elements.py` | Découpage en mots et en phrases, masquage |
| `interventions.py` | Paire générée, rôles, interventions, mesures d'ensemble |
| `paths.py` | Nœuds, intervention de chemin, règle des arêtes |
| `circuit.py` | Effets par unité, recherche gloutonne, mesures du circuit, arêtes |
| `verify.py` | Les six contrôles d'exactitude |
| `measure.py` | Toutes les mesures, puis le manifeste |
| `replay.py` | Le rejeu à partir du manifeste |
| `report.py` | Graphes, justifications, comparaison, prédictions, critères |

---

## Glossaire

- **Arête** : un chemin d'un nœud vers un nœud plus tardif du calcul, mesuré par une intervention de chemin.
- **Circuit d'une décision** : le plus petit ensemble trouvé par la règle gloutonne qui, voyant seul la phrase citée, en restaure au moins 80 % de l'effet.
- **Graphe d'une décision** : la phrase citée, les unités du circuit et la décision, reliés par les arêtes mesurées.
- **Corrélation de Spearman** : ressemblance entre deux classements, de −1 (inversés) à 1 (identiques).
- **Indice de Jaccard** : taille de l'intersection de deux ensembles divisée par celle de leur réunion.
- **Paire générée** : l'entrée réelle et la même entrée où la phrase citée est masquée.
- **Rôle `citée`** : les positions des jetons de la phrase citée.
- **Saturation de la nécessité** : beaucoup d'ensembles différents effacent tout l'effet, ce qui rend la nécessité peu discriminante.
- **Spécificité indéfinie** : un circuit de plus de la moitié des unités ne peut pas être comparé à des ensembles de même taille pris hors de lui.
