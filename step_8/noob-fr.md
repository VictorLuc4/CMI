# Étape 8 — Les concepts expliqués

Ce document s'adresse à un ingénieur qui découvre les réseaux de neurones et l'interprétabilité. Il explique, dans l'ordre, tout ce qu'il faut pour comprendre le code de l'étape 8 et son [README.md](README.md).

Il suppose lus les `noob-fr.md` des étapes [6](../step_6/noob-fr.md) et [7](../step_7/noob-fr.md). Leurs notions sont rappelées en quelques phrases, avec un lien vers leur explication complète.

Un glossaire figure à la fin.

---

## 1. Ce que fait l'étape 8, en une phrase

Au lieu de dire « le modèle a répondu non à cause des mots *fraud* et *investigation* », on dit « à cause de la phrase *Company B is under investigation for accounting fraud.* ». Puis on vérifie, avec les cinq examens de l'étape 7, si cette justification par phrase est plus souvent digne de confiance que la justification par mot.

---

## 2. Ce qu'il faut avoir en tête

- **Le score** \(m = z_\text{oui} - z_\text{non}\) et le signe \(s\) de la réponse ([étape 6, section 2](../step_6/noob-fr.md#2-ce-quil-faut-avoir-en-tête)).
- **Le poids d'un élément**, par retrait et par masquage, et son statut établi, incertain ou nul ([étape 6, sections 5 et 6](../step_6/noob-fr.md#5-le-poids-dun-élément)). Une phrase est un élément comme un autre : on retire ou on masque tous ses jetons d'un coup.
- **Les phrases** sont découpées par une règle de structure : une phrase finit sur un signe de ponctuation qui contient `.`, `!` ou `?` ([étape 6, section 4](../step_6/noob-fr.md#4-les-éléments--découper-lentrée-en-morceaux)).
- **Les cinq examens** sont la suffisance, la nécessité, la spécificité, la stabilité et la prédiction. S'y ajoutent des seuils fixés avant de mesurer, et le verdict « fiable » ou « non fiable » ([étape 7, sections 4 à 9](../step_7/noob-fr.md#4-quest-ce-quune-explication-fidèle-)).
- **Le manifeste et le rejeu** : un tiers recalcule tout à partir d'un fichier, au bit près ([étape 7, section 11](../step_7/noob-fr.md#11-le-manifeste-et-le-rejeu)).

---

## 3. Pourquoi des dossiers, et pourquoi des étiquettes

Le jeu de l'étape 7 était fait de contextes d'une seule phrase : une explication par phrase y aurait toujours cité « la phrase », ce qui ne dit rien. Le jeu version 2 (`cases.py`) est fait de **dossiers** de 4 phrases, comme un vrai dossier de prêt :

```
fait "job"      (pour)   : The applicant has held a stable job for ten years.
fait "bicycle"  (neutre) : The applicant owns a red bicycle.
fait "payments" (pour)   : The applicant has never missed a payment.
fait "garden"   (neutre) : The applicant enjoys gardening.
question : Should the loan be approved?
```

Chaque phrase porte une **étiquette de fait** (« job », « bicycle »…) et un **rôle** :
- **pour** : le fait plaide pour le oui ;
- **contre** : il plaide pour le non ;
- **neutre** : il n'a rien à voir avec la question.

Ce sont des **annotations** : des informations ajoutées à la main dans les données, qui ne viennent pas du modèle. Elles ne servent jamais à calculer un poids. Elles servent à deux choses :

1. **comparer les paraphrases.** « The applicant has held a stable job for ten years. » et « For ten years, the applicant has had a steady job. » n'ont presque aucun mot en commun, mais portent la même étiquette « job » ;
2. **juger après coup** si la phrase que le modèle a utilisée est un fait pertinent ou une phrase sans rapport.

`verify.py` contrôle que le découpage automatique retrouve exactement les 4 phrases écrites dans les données. Sinon, les étiquettes ne correspondraient plus aux bonnes phrases.

---

## 4. La phrase citée

On pèse chaque phrase par retrait et par masquage (`explain_sentences.py`). La **phrase citée** est la phrase établie la plus lourde qui pousse vers la réponse donnée. On n'en cite qu'une, car la question « pourquoi » attend d'abord la raison principale.

La question n'est jamais citée : elle est ce qu'on demande, pas une raison de répondre.

---

## 5. Les cinq examens, version phrase

Pour `loan_good_1` (réponse oui), avec la phrase citée « job » :

- **Suffisance.** On garde la question et la seule phrase « job » :

  ```
  <bos> <state> The applicant has held a stable job for ten years. <q> Should the loan be approved? ...
  ```

  Le score obtenu, rapporté au score d'origine, doit être positif : la même réponse.
- **Nécessité.** On retire la phrase « job » ; le score doit perdre au moins la moitié de sa valeur.
- **Spécificité, devenue une marge.** À l'étape 7, on comparait à 100 tirages au hasard. Ici, il n'y a que 3 autres phrases, donc au plus 3 alternatives. Une valeur \(p\) calculée sur 3 alternatives ne peut jamais descendre sous 0,05 : au mieux, elle vaut \(1/4\). On mesure donc une **marge** :

  \[
  \text{spécificité} = \frac{\text{recul de la meilleure autre phrase}}{\text{recul de la phrase citée}}.
  \]

  Exemple : la phrase citée fait reculer le score de 3,0 quand on la retire ; la meilleure autre, de 0,9. La spécificité vaut 0,3, et elle passe le seuil de 0,5. La phrase citée pèse plus de deux fois plus que n'importe quelle autre.

  **Une valeur négative** veut dire que toutes les autres phrases poussent contre la réponse : leur retrait rapproche de la réponse au lieu d'en éloigner. Aucune ne concurrence donc la phrase citée, et la mesure passe.
- **Stabilité.** On compte la part des autres paraphrases de même réponse qui citent le même **fait** (même étiquette).
- **Prédiction.** On remplace la phrase citée par 10 phrases tirées dans les **autres** dossiers (graine 0). Par exemple, « The patient likes jazz music. » remplace « The applicant has held a stable job for ten years. ». Si la phrase citée portait vraiment la réponse, la remplacer par une phrase sans rapport doit faire reculer le score. La mesure vaut 1 si c'est le cas en moyenne, 0 sinon. La base est la même mesure sur les phrases non citées : 56 sur 111 reculent, contre 29 sur 33 pour les phrases citées.

---

## 6. Pourquoi un rapport peut exploser

La suffisance et la nécessité sont divisées par \(|m|\). Si le modèle hésite, \(|m|\) est petit (P(oui) proche de 50 %) et le moindre changement donne un rapport énorme.

```
med_fever_2 : P(oui) = 0,495, donc |m| ≈ 0,03
retrait de la phrase citée : le score bouge de 5   →   nécessité ≈ 5 / 0,03 ≈ 160
```

Le verdict reste juste, car une décision aussi hésitante ne reçoit pas d'explication fiable ici. Mais la valeur elle-même ne se lit pas comme une part.

---

## 7. Deux instabilités à ne pas confondre

- **L'instabilité de la réponse.** Trois paraphrases d'un même dossier reçoivent des réponses différentes. Dans `inv_strong`, une entreprise sans dette dont le chiffre d'affaires double reçoit oui, non, non. C'est le **modèle** qui est instable.
- **L'instabilité de l'explication.** Des paraphrases qui reçoivent la même réponse citent des faits différents. C'est l'**explication** qui est instable.

La stabilité de l'étape ne mesure que la seconde, entre paraphrases de même réponse. Quand une paraphrase est la seule de son groupe à donner sa réponse, sa stabilité est non mesurable.

---

## 8. Les fichiers produits, et comment les lire

| Fichier | Contenu |
|---|---|
| `outputs/verify.json` | Les quatre contrôles par décision, et le découpage obtenu |
| `outputs/manifest.json` | Tout ce qu'il faut pour rejouer : modèle, environnement, jeu (version, empreinte), entrées, réservoirs de mots et de phrases, paramètres, seuils |
| `outputs/measures.json` | Clé `sentences` : l'explication par phrase de chaque décision ; clé `words` : l'explication par mot |
| `outputs/replay.json` | Le résultat du rejeu, décision par décision |
| `outputs/justifications/<id>.md` | La justification par phrase, sa fidélité, et le verdict de l'explication par mot en comparaison |
| `outputs/report.md`, `report.json` | Synthèse, verdicts, rôle des phrases citées, réponses par groupe, prédictions, critères |

---

## 9. Les fichiers de l'étape

| Fichier | Rôle |
|---|---|
| `cases.py` | Le jeu version 2 : 12 dossiers de 4 phrases étiquetées, 3 paraphrases chacun |
| `claims.py` | Les seuils des deux méthodes et les paramètres |
| `instrument.py` | Chargement du modèle, sérialisation, boucle recopiée |
| `elements.py` | Décisions construites à partir des dossiers, mots, phrases, retrait, masquage, remplacement, réservoirs |
| `explain_sentences.py` | L'explication par phrase et quatre de ses mesures |
| `explain_words.py` | L'explication par mot de l'étape 7, recopiée |
| `verify.py` | Exactitude et découpage |
| `measure.py` | Les deux explications et le manifeste |
| `replay.py` | Le rejeu à partir du manifeste seul |
| `report.py` | Stabilités, verdicts, justifications, contrôle des nombres, prédictions, critères |

---

## Glossaire

- **Annotation** : information ajoutée à la main dans les données (ici, l'étiquette et le rôle de chaque phrase), jamais utilisée pour calculer un poids.
- **Dossier** : contexte de plusieurs phrases, qui décrit une situation à juger.
- **Étiquette de fait** : nom court du fait qu'énonce une phrase, identique d'une paraphrase à l'autre.
- **Instabilité de la réponse** : des paraphrases d'un même dossier reçoivent des réponses différentes.
- **Marge (spécificité par phrase)** : recul de la meilleure autre phrase, rapporté à celui de la phrase citée ; petite ou négative, la phrase citée domine.
- **Phrase citée** : la phrase établie la plus lourde qui pousse vers la réponse.
- **Rôle d'un fait** : pour, contre ou neutre, vis-à-vis de la réponse oui.
- **Réservoir de phrases** : toutes les phrases du jeu, avec leur dossier ; on y tire les phrases de remplacement parmi les autres dossiers.
