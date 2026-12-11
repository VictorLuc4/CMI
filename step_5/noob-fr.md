# Étape 5 — Les concepts expliqués

Ce document s'adresse à un ingénieur qui découvre les réseaux de neurones et l'interprétabilité. Il explique, dans l'ordre, tout ce qu'il faut pour comprendre le code de l'étape 5 et son [README.md](README.md).

Il suppose lus les `noob-fr.md` des étapes [0](../step_0/noob-fr.md) à [4](../step_4/noob-fr.md). Les notions qui en viennent sont rappelées en quelques phrases, avec un lien vers leur explication complète.

Un glossaire figure à la fin.

---

## 1. Ce que fait l'étape 5, en une phrase

L'étape 4 a mesuré des effets. L'étape 5 les dit en français, une justification par paire de textes, et rattache chaque nombre au fichier d'où il sort.

---

## 2. Ce qu'il faut avoir en tête

- **Le score** est le poids de la réponse oui, moins le poids de la réponse non. Positif, le modèle penche vers oui ([étape 2, section 4](../step_2/noob-fr.md#4-la-paire-contrefactuelle)).
- **Une paire** réunit deux textes qui ne diffèrent que par quelques morceaux. On explique l'écart entre eux, pas un texte seul.
- **La nécessité** N dit quelle part de l'écart disparaît quand on remplace les écritures d'un ensemble de composants par celles de l'autre texte. **La suffisance** S dit quelle part reste quand on ne garde que ces écritures ([étape 3, section 13](../step_3/noob-fr.md#13-les-ensembles--nécessité-et-suffisance)).
- **L'écriture directe** fige tout le calcul après un composant. L'effet mesuré est alors celui de ce composant, pas celui de tout ce qui suit ([étape 4, section 6](../step_4/noob-fr.md#6-ce-que-lintervention-remplace-et-ce-quelle-fige)).

Les nombres de cette étape sont déjà écrits dans `step_4/outputs/`. Le code ne relance pas le modèle.

---

## 3. Pourquoi ce n'est pas un modèle qui écrit

Deux contraintes du projet : le modèle analysé n'explique pas sa propre réponse, et aucun autre modèle n'écrit l'explication à sa place.

Le texte est donc un **squelette**. Les phrases sont dans le code. Seuls changent les nombres, les mots des deux textes, et le composant que le calcul désigne comme le plus fort. `claims.py` fixe les tournures avant que `explain.py` ne remplisse les paires.

Un exemple de squelette, avec les nombres de la paire `sky`, qui ne sont pas des constantes du code :

> Sur le premier texte, le score vaut +9,9. Sur le second, il vaut +1,0. L'écart, premier moins second, vaut +8,9.

Le même squelette, sur une autre paire, met d'autres nombres. `score_sentence` (`explain.py`, ligne 136) lit `metric_a`, `metric_b` et `delta` dans `verify_report.json`.

---

## 4. L'ordre des phrases

`justify` (ligne 296) empile toujours les mêmes phrases.

1. **comparaison.** Les deux contextes et les deux questions, lus dans `cases.py`. Si le contexte est le même, la phrase parle de deux questions. Si la question est la même, elle parle de deux contextes.
2. **principe.** La phrase fixe de `claims.py` : un score positif veut dire que oui l'emporte.
3. **score.** Les deux scores et l'écart.
4. **tokens.** Les morceaux qui diffèrent. Le fichier les donne avec un préfixe `Ġ` quand le morceau commence par une espace. `visible` (ligne 50) retire ce préfixe pour le lecteur. La citation, elle, garde le morceau brut.
5. **necessite.** Le score obtenu en remplaçant les écritures des 200 composants, et la part d'écart perdue.
6. **part.** La part des cases du modèle que ces 200 composants couvrent, et la phrase qui dit que ce n'est pas pour autant un petit mécanisme.
7. **suffisance.** La part d'écart qui reste en ne gardant que ces écritures, plus la même part pour l'ensemble de 77 composants.
8. **specificite.** La comparaison à des groupes tirés au hasard. Elle n'existe pas pour les 200 : il n'en reste pas assez en dehors. Elle existe pour les 77. p = (1 + k) / 101, où k est le nombre de groupes au moins aussi forts. Si k vaut 0, la phrase dit « aucun ».
9. **ecriture** ou **non_mesure.** Si le fichier d'arêtes de la paire existe, le composant de H3 dont l'écriture directe vers la décision a le plus grand N. Sinon, la phrase dit que le trajet n'a pas été mesuré.
10. **limite.** Rien n'explique un texte pris seul.

---

## 5. Comment le plus fort est choisi

`direct_ranking` (ligne 85) lit, pour chaque unité de H3, l'arête qui va de cette unité à la décision. Il trie par N décroissant, puis par D, puis par le nom.

La phrase nomme le premier et le second de ce tri. Elle ne contient pas le nom `head.0.mlp@marqueurs` écrit en dur. Sur les 11 paires mesurées, le tri le donne chaque fois. Sur `age`, le second n'est pas le même que sur les dix autres. Le code suit le tri.

Deux noms ont une périphrase, dans `GLOSS` (`claims.py`). Les autres restent en nom technique. On n'invente pas une description pour un composant que le tri n'avait pas désigné à l'avance.

Une arête dont le récepteur n'est pas la décision n'est pas lue. Une tête, dont le nom contient `.h`, est refusée par `verify.py`.

---

## 6. La formulation qui suit la suffisance

`band_of` (`claims.py`, ligne 28) regarde le nombre, puis choisit une phrase de `BANDS`.

- Négatif : le remplacement renverse le sens de l'écart.
- Sous 0,50 (`HALF`, ligne 25) : moins de la moitié.
- Entre 0,50 et le seuil `target` lu dans `circuit.json` (0,80) : plus de la moitié, sous le seuil.
- À partir du seuil : au moins le seuil.

Si la part dépasse 1, une phrase de plus dit que le remplacement amplifie l'écart. 0,50 est un choix de mots. Ce n'est pas un seuil de réussite. L'étape 6 fixera les seuils de fidélité.

---

## 7. Ce que vérifie l'autre script

`explain.py` pourrait écrire un nombre faux. `verify.py` ne le croit pas. Il relit `circuit.json`, `verify_report.json` et les fichiers d'arêtes, et il refait le tri.

Pour chaque citation :

- la valeur écrite dans la justification est celle du fichier (`check_source`, ligne 95) ;
- l'écriture française de ce nombre, par exemple `+61,7 %`, est dans la phrase ;
- la formulation de la suffisance est celle que `band_of` redonne à partir de S ;
- le composant nommé comme le plus fort est le premier du tri refait.

Les fonctions `fr_num`, `fr_pct`, `fr_part` et `fr_p` sont recopiées dans `verify.py`. Elles ne sont pas importées d'`explain.py` : si l'une des deux copies change, le contrôle échoue, parce que le texte et le contrôle n'attendent plus la même écriture.

`verify.py` échoue aussi si une phrase obligatoire manque, si le fragment `trunk.10.attn.h` apparaît, ou si `explain.py` charge le modèle.

---

## 8. Les fichiers, et comment les lire

| Fichier | Contenu |
|---|---|
| `outputs/<id>.md` | La justification d'une paire, en phrases. |
| `outputs/explanations.md` | Les 35, plus la ligne qui dit si le même composant est en tête sur toutes les paires mesurées. |
| `outputs/explanations.json` | Les mêmes phrases, avec la liste des citations. C'est le fichier qu'une machine relit. |
| `outputs/validation.md` | Le résultat du contrôle. |

Une citation se lit ainsi. `{"kind": "circuit", "pair": "sky", "field": "S", "value": 0.825, "format": "pct"}` veut dire : la phrase annonce S de la paire `sky`, la valeur est celle de `circuit.json`, et le texte doit contenir son écriture en pourcent.

---

## 9. Les fichiers de l'étape

| Fichier | Ce qu'il faut y regarder |
|---|---|
| `cases.py` | Les deux jeux. Des données. |
| `claims.py` | `DECISION`, `FORBIDDEN_FRAGMENT`, `HALF`, `BANDS`, `GLOSS`, `band_of`. |
| `explain.py` | `justify`, `direct_ranking`, `score_sentence`, `sufficiency_sentence`, `writing_sentence`. |
| `verify.py` | `check_source`, `ranking`, `check_pair`. |

---

## Glossaire

- **Citation** — Le lien entre une phrase et le champ du fichier de mesures qui porte son nombre.
- **Écriture directe** — L'effet d'un composant quand tout le calcul est figé après lui. Ici, le récepteur est la décision.
- **Justification** — Les phrases produites pour une paire. Elles disent l'écart entre les deux textes, les tokens qui diffèrent, et les parts mesurées.
- **Nécessité** — Part de l'écart perdue quand les écritures de l'ensemble sont remplacées par celles de l'autre texte.
- **Périphrase** — La formulation en français d'un nom technique. Deux seulement sont prévues. Les autres noms restent techniques.
- **Score** — Poids de oui, moins poids de non. Positif : oui l'emporte.
- **Squelette** — Une phrase dont les mots sont fixés et dont les nombres sont lus dans les mesures.
- **Suffisance** — Part de l'écart qui reste quand on ne garde que les écritures de l'ensemble.
- **Trajet non mesuré** — La phrase écrite quand la paire n'a pas de fichier d'arêtes. Elle ne nomme aucun composant interne.
