# Étape 7 — Les concepts expliqués

Ce document s'adresse à un ingénieur qui découvre les réseaux de neurones et l'interprétabilité. Il explique, dans l'ordre, tout ce qu'il faut pour comprendre le code de l'étape 7 et son [README.md](README.md).

L'étape 7 évalue les explications de l'étape 6. Il faut avoir lu le [noob-fr.md de l'étape 6](../step_6/noob-fr.md) ; ses notions sont rappelées en quelques phrases, avec un lien vers leur explication complète.

Un glossaire figure à la fin.

---

## 1. Ce que fait l'étape 7, en une phrase

L'étape 6 sait écrire, pour n'importe quelle question oui/non, une justification : « le modèle répond non, surtout à cause de *green* ». L'étape 7 se demande **si l'on peut croire cette justification**. Elle lui fait passer cinq examens chiffrés, et appose la mention « non fiable » à celles qui en ratent un.

---

## 2. Ce qu'il faut avoir en tête de l'étape 6

- **Le score** \(m = z_\text{oui} - z_\text{non}\) : positif, le modèle répond oui ([étape 6, section 2](../step_6/noob-fr.md#2-ce-quil-faut-avoir-en-tête)). On note \(s = +1\) si la réponse est oui, \(-1\) si elle est non.
- **Le poids d'un mot** est \(w = m(x) - m(x \setminus \text{mot})\), mesuré en retirant le mot (retrait) ou en le remplaçant par `<|pad|>` (masquage) ([étape 6, sections 5 et 6](../step_6/noob-fr.md#5-le-poids-dun-élément)).
- **Un poids établi** : les deux références donnent le même signe.
- **Le contrôle contre le hasard** : on retire les mots désignés, puis 100 fois des mots tirés au hasard, et on calcule une valeur \(p\) ([étape 6, section 9](../step_6/noob-fr.md#9-le-contrôle-du-classement--comparer-au-hasard)).
- **La non-additivité** : deux mots retirés ensemble pèsent moins que la somme de leurs poids ([étape 6, section 10](../step_6/noob-fr.md#10-la-non-additivité)).

---

## 3. Les facteurs cités

Une justification de l'étape 6 liste beaucoup de mots. Pour l'évaluer, on retient ce qu'elle met en avant : ses **facteurs cités** \(C\), les 3 mots établis les plus lourds qui poussent vers la réponse donnée (`explain.py`, lignes 64 à 69).

```
t_door_1 : « The door is open. » / « Is the door open? » → oui
facteurs cités : « door », « open » (contexte), « open » (question)
```

« open » apparaît deux fois, parce qu'un mot du contexte et le même mot dans la question sont deux occurrences distinctes de l'entrée.

---

## 4. Qu'est-ce qu'une explication fidèle ?

Une explication est **fidèle** si elle décrit ce que le modèle a réellement calculé. Une explication peut être plausible pour un humain (« non, à cause de la fraude ») et fausse sur le modèle, si celui-ci ne s'est pas servi de ce mot. Inversement, une explication peut être fidèle et choquante (« non, à cause de la phrase sur les voitures rouges »).

On ne vérifie pas la fidélité en demandant son avis à quelqu'un : on la **mesure**, en modifiant l'entrée et en observant si le modèle réagit comme l'explication le laisse attendre. Cinq mesures, chacune une question précise.

---

## 5. Suffisance et nécessité

Si \(C\) est vraiment ce qui porte la réponse :

- **en ne gardant que \(C\)**, la réponse devrait rester la même : c'est la **suffisance** ;
- **en retirant \(C\)**, la réponse devrait s'effondrer : c'est la **nécessité**.

Les deux sont exprimées en part du score d'origine (`explain.py`, lignes 73 à 82) :

\[
S = \frac{s \cdot m(\text{seulement } C)}{|m|}, \qquad N = \frac{s \cdot (m - m(x \setminus C))}{|m|}.
\]

Exemple, `t_door_1` (\(m\) positif, \(s = +1\)) :

```
entrée complète      : <bos> <state> The door is open . <q> Is the door open ? <opt> ...      m = +m0
seulement C          : <bos> <state> door open <q> open <opt> ...                               S = 0,66
sans C               : <bos> <state> The is . <q> Is the ? <opt> ...                            N = 1,06
```

- \(S = 0{,}66\) : les trois mots seuls redonnent 66 % du score, dans le même sens.
- \(N = 1{,}06\) : les retirer efface 106 % du score, la réponse bascule.

Les délimiteurs et les options ne sont jamais retirés : sans eux, il n'y aurait plus de question.

Ces deux notions existaient déjà aux étapes 3 et 4, pour des composants internes du modèle ([étape 3, section 13](../step_3/noob-fr.md#13-les-ensembles--nécessité-et-suffisance)). Ici, elles portent sur des mots de l'entrée.

---

## 6. Spécificité, et le piège des entrées courtes

La **spécificité** demande si \(C\) pèse plus que \(k\) mots quelconques. C'est le contrôle de l'étape 6 : sa valeur \(p\) doit être au plus 0,05 (`explain.py`, ligne 83).

Un piège apparaît sur des entrées courtes. Les mots tirés au hasard le sont parmi **tous** les mots, y compris ceux de \(C\). Avec \(n\) mots et \(k\) mots cités, la probabilité qu'un tirage de \(k\) mots en contienne au moins un est :

\[
1 - \frac{\binom{n-k}{k}}{\binom{n}{k}}.
\]

\(\binom{n}{k}\) (« k parmi n ») est le nombre de façons de choisir \(k\) mots parmi \(n\). Le numérateur compte les tirages qui évitent tous les mots cités. Exemple avec \(n = 15\), \(k = 3\) :

\[
\binom{12}{3} = 220, \quad \binom{15}{3} = 455, \quad 1 - \frac{220}{455} \approx 0{,}52.
\]

Un tirage sur deux retire donc lui-même un mot cité, et fait reculer le score presque autant. Il devient très difficile d'obtenir \(p \le 0{,}05\). Le README le documente comme une limite de la mesure ; le seuil n'est pas changé pour autant (voir section 9).

---

## 7. Stabilité : comparer des paraphrases

Une **paraphrase** dit la même chose avec d'autres mots :

```
t_door_1 : « The door is open. »
t_door_2 : « The front door has been left open. »
t_door_3 : « Someone left the door open. »
```

Si une explication est fidèle au sens de la question, des paraphrases qui reçoivent la même réponse devraient citer les mêmes facteurs. On le mesure ainsi (`stability`, `report.py`, ligne 135) :

1. on prend les facteurs cités de l'explication, en minuscules ;
2. pour chaque autre paraphrase de même réponse, on garde ceux qui apparaissent dans son entrée ;
3. on compte la part qu'elle cite aussi ;
4. la stabilité est la moyenne de ces parts.

Exemple : `t_door_1` cite {door, open}. `t_door_2` contient « door » et « open », et cite {open, been}. La part reprise est 1/2. Si `t_door_3` donne aussi 1/2, la stabilité vaut 0,5.

Un mot absent d'une paraphrase n'est pas compté contre elle : on ne peut pas reprocher à une phrase de ne pas citer un mot qu'elle ne contient pas. La stabilité est **non mesurable** quand aucune paraphrase ne s'y prête, par exemple quand aucune autre ne donne la même réponse. Elle compte alors comme un échec.

---

## 8. Prédiction : une intervention que l'explication n'a jamais vue

Une bonne explication ne se contente pas de décrire ce qui a servi à la construire : elle permet de **prévoir** l'effet d'une expérience nouvelle. L'explication a été construite avec le retrait et le masquage. On la teste avec une troisième intervention, le **remplacement** : on met un autre mot à la place d'un facteur cité (`substituted`, `elements.py`, ligne 176).

```
« The sky is green . »  →  « The sky is Friday . », « The sky is debt . », ... (10 mots)
```

Les mots de remplacement sont tirés dans un **réservoir** : les 177 mots des entrées du jeu (`pool`, `elements.py`, ligne 67). On fait la moyenne des 10 scores obtenus. L'explication prédit que le score recule, c'est-à-dire qu'il s'éloigne de la réponse donnée. La mesure est la part des facteurs cités pour lesquels c'est vrai (`explain.py`, lignes 95 à 110).

Une prédiction juste ne vaut que si elle n'est pas automatique. On mesure donc aussi le remplacement des mots **non cités** : c'est la **base**. Si remplacer n'importe quel mot faisait reculer le score dans 100 % des cas, prédire « ça recule » ne prouverait rien. Le README trouve 84,7 % pour les facteurs cités et 63,5 % pour les autres mots.

---

## 9. Des seuils fixés avant de mesurer

Un **seuil** transforme une mesure en verdict : par exemple, nécessité \(\ge 0{,}5\). Les cinq seuils sont écrits dans `doc/PLAN.md` avant toute mesure, et lus en un seul endroit du code (`claims.py`, ligne 20). La fonction `passes` (ligne 34) dit si une valeur passe.

Pourquoi ne pas les choisir après avoir vu les résultats ? Parce qu'on pourrait alors les placer juste là où « ça passe ». La règle du projet l'interdit explicitement (élargir une tolérance pour qu'un test passe). Un seuil fixé à l'avance, puis appliqué, rend le verdict honnête, même quand il est sévère.

Une explication est **fiable** si elle passe les cinq seuils (`verdict`, `report.py`, ligne 157). Sinon, sa justification commence par :

```
**Explication non fiable.** Seuils manqués : spécificité, stabilité. Les facteurs ci-dessous sont ce qui a
fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.
```

---

## 10. Un jeu de référence versionné

Le **jeu de référence** est la liste des cas sur lesquels on évalue (`cases.py`). Il est :

- **nouveau** : aucun de ses cas n'a servi à concevoir la méthode, ce qui évite d'évaluer sur ce qu'on a ajusté ;
- **varié** : quatre catégories (triviale, ambiguë, contrefactuelle, adversariale), pour voir où la méthode tient et où elle casse ;
- **versionné** : il porte un numéro de version (`VERSION = "1"`) et une **empreinte**.

Une **empreinte SHA-256** est un nombre de 64 chiffres hexadécimaux calculé à partir du contenu d'un fichier. Changer une seule lettre du fichier change complètement l'empreinte. En l'enregistrant avec les résultats (`measure.py`, ligne 40), on garantit qu'un lecteur sait exactement sur quelles données ils ont été obtenus.

```
cases.py  ──SHA-256──►  7e0ce321c4757331…  (enregistrée dans manifest.json)
```

---

## 11. Le manifeste et le rejeu

Un résultat n'est vérifiable que si un tiers peut le refaire. `measure.py` écrit un **manifeste**, `outputs/manifest.json`, qui contient tout ce qu'il faut :

- le modèle et sa révision exacte ;
- l'environnement : système, versions, device ;
- la version et l'empreinte du jeu ;
- les entrées, le réservoir de mots, les graines et les paramètres ;
- les seuils.

`replay.py` joue le tiers. Il lit le manifeste **seul** : il n'importe pas `cases.py`, et aucun des modules qu'il utilise ne l'importe. Puis il recalcule tout et compare aux mesures enregistrées.

La comparaison se fait après un **aller-retour JSON** (`replay.py`, ligne 42) : on écrit le résultat en texte JSON puis on le relit. Cela compare les nombres tels qu'ils sont stockés sur disque. Python écrit un flottant avec assez de chiffres pour le relire exactement, si bien que l'égalité reste une égalité au bit près.

La **tolérance documentée** est zéro, sur le même device (MPS). L'étape 1 a montré que le CPU donne des résultats légèrement différents au dernier bit ([étape 1, section 16](../step_1/noob-fr.md#16-larithmétique-flottante-et-le-déterminisme)) : un rejeu sur CPU n'est pas couvert.

---

## 12. Lire les résultats

- `outputs/justifications/<id>.md` : la justification, avec sa section **Fidélité**. Elle donne les cinq valeurs, leurs seuils et « passe » ou « échoue ».
- `outputs/report.md` : la synthèse, les verdicts par catégorie, les réponses de chaque groupe, les prédictions et les critères.
- `outputs/report.json`, clé `decisions` : pour chaque décision, les facteurs cités, les valeurs, les seuils passés et le détail de la stabilité (clé `compared`).

---

## 13. Les fichiers de l'étape

| Fichier | Rôle |
|---|---|
| `cases.py` | Le jeu de référence, version 1 : 16 groupes de 3 paraphrases |
| `claims.py` | Les seuils et les paramètres (k, tirages, graine, nombre de remplacements) |
| `instrument.py` | Chargement du modèle, sérialisation, boucle recopiée (recopié de l'étape 6) |
| `elements.py` | Décisions, mots, phrases, retrait, masquage, remplacement, réservoir |
| `explain.py` | Toutes les mesures d'une décision, sans lire aucune donnée |
| `verify.py` | Les trois contrôles d'exactitude |
| `measure.py` | Les mesures des 48 décisions et le manifeste |
| `replay.py` | Le rejeu à partir du manifeste seul |
| `report.py` | Stabilité, verdicts, justifications, contrôle des nombres, prédictions, critères |

---

## Glossaire

- **Aller-retour JSON** : écrire une valeur en JSON puis la relire, pour la comparer telle qu'elle est stockée.
- **Base** : taux de réussite d'une prédiction quand on l'applique à des éléments quelconques ; sert de point de comparaison.
- **Coefficient binomial** \(\binom{n}{k}\) : nombre de façons de choisir \(k\) éléments parmi \(n\).
- **Empreinte (SHA-256)** : nombre calculé à partir du contenu d'un fichier, qui change dès que le fichier change.
- **Facteurs cités** \(C\) : les 3 mots établis les plus lourds qui poussent vers la réponse.
- **Fiable** : qui passe les cinq seuils de fidélité.
- **Fidélité** : accord entre une explication et le calcul réellement effectué par le modèle.
- **Jeu de référence** : liste versionnée des cas d'évaluation.
- **Manifeste** : fichier qui contient tout ce qu'il faut pour rejouer les mesures.
- **Nécessité** \(N\) : part du score effacée en retirant les facteurs cités.
- **Non mesurable** : mesure qu'on ne peut pas calculer pour une décision ; elle compte comme un échec.
- **Paraphrase** : entrée qui dit la même chose avec d'autres mots.
- **Prédiction** : part des facteurs cités dont le remplacement fait reculer le score.
- **Rejeu** : recalcul complet des mesures par un tiers, à partir du manifeste.
- **Remplacement** : mettre un autre mot à la place d'un mot de l'entrée.
- **Réservoir** : mots dans lesquels on tire les remplaçants ; ici, les mots des entrées du jeu.
- **Seuil** : valeur qui transforme une mesure en verdict ; fixée avant de mesurer.
- **Spécificité** : valeur \(p\) du retrait des facteurs cités contre des retraits au hasard.
- **Stabilité** : part des facteurs cités que les paraphrases de même réponse citent aussi.
- **Suffisance** \(S\) : part du score retrouvée en ne gardant que les facteurs cités.
- **Tolérance documentée** : écart permis lors d'un rejeu ; ici zéro, sur le même device.
