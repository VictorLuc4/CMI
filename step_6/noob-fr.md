# Étape 6 — Les concepts expliqués

Ce document s'adresse à un ingénieur qui découvre les réseaux de neurones et l'interprétabilité. Il explique, dans l'ordre, tout ce qu'il faut pour comprendre le code de l'étape 6 et son [README.md](README.md).

L'étape 6 utilise peu de notions des étapes 2 à 5 : elle ne regarde pas l'intérieur du modèle. Il suffit d'avoir lu les `noob-fr.md` des étapes [0](../step_0/noob-fr.md) et [1](../step_1/noob-fr.md). Les notions qui en viennent sont rappelées en quelques phrases, avec un lien vers leur explication complète.

Un glossaire figure à la fin.

---

## 1. Ce que fait l'étape 6, en une phrase

On pose une question oui/non au modèle, avec un contexte, et on veut savoir **pourquoi** il répond oui ou non. Pour chaque morceau de l'entrée (un mot, une phrase, la question, tout le contexte), on enlève ce morceau, on relance le modèle, et on regarde de combien la réponse bouge.

---

## 2. Ce qu'il faut avoir en tête

- **Jetons (tokens).** Le texte est découpé en morceaux, chacun converti en un nombre entier, son id. « The sky is blue. » devient par exemple `The`, `Ġsky`, `Ġis`, `Ġblue`, `.`. Le `Ġ` note une espace devant le morceau ([étape 0, section 7](../step_0/noob-fr.md#7-la-tokenisation--du-texte-aux-nombres)).
- **Passe forward.** On donne la liste des ids au modèle. Il calcule, couche après couche, et produit des nombres en sortie ([étape 0, section 9](../step_0/noob-fr.md#9-la-passe-forward)).
- **Comment d1 pose une question oui/non.** La séquence d'entrée est construite ainsi ([étape 0, section 11](../step_0/noob-fr.md#11-comment-d1-pose-une-question-ouinon)) :

  ```
  <bos> <state> contexte <q> question <opt> <mask> false </opt> <opt> <mask> true </opt> <decide>
  ```

  Les `<...>` sont des jetons spéciaux, des délimiteurs. Chaque option porte un **marqueur** `<mask>`. Le modèle produit un nombre, un **logit**, à chaque marqueur.
- **Logits et softmax.** Deux logits \(z_\text{non}\) et \(z_\text{oui}\) deviennent deux probabilités par le softmax ([étape 0, section 12](../step_0/noob-fr.md#12-des-logits-aux-probabilités--le-softmax)).
- **Le score de décision** est \(m = z_\text{oui} - z_\text{non}\). Si \(m > 0\), P(oui) > 0,5 et le modèle répond oui. Plus \(|m|\) est grand, plus il est sûr de lui. Avec la température de calibration des questions oui/non, \(T = 1{,}67\) (lue dans `model.config.temperatures`), on a \(\text{P(oui)} = 1 / (1 + e^{-m/T})\). Par exemple, \(m = +1{,}02\) donne P(oui) = 64,9 %, et \(m = 0\) donne 50 %.
- **Identique au bit près.** Deux calculs donnent exactement les mêmes nombres flottants, pas seulement des nombres proches ([étape 1, section 16](../step_1/noob-fr.md#16-larithmétique-flottante-et-le-déterminisme)).

---

## 3. Expliquer une décision : de quoi parle-t-on ?

Une explication « parce que le contexte dit que le ciel est vert » est une affirmation **causale** : sans cette information, la réponse aurait été différente. Pour la vérifier, on ne demande pas au modèle de s'expliquer : d1 ne sait pas écrire, il ne sort que deux nombres. On **intervient** : on modifie l'entrée et on observe la sortie.

Les étapes 2 à 5 intervenaient en comparant deux textes écrits à la main, presque identiques (« The sky is blue. » contre « The sky is green. »). Cela répond à « qu'est-ce qui distingue ces deux textes ? », pas à « pourquoi cette réponse ? ». L'étape 6 travaille avec **un seul texte** : celui de l'utilisateur.

---

## 4. Les éléments : découper l'entrée en morceaux

Un **élément** est un groupe de jetons dont on mesure l'effet. Il y en a quatre sortes, toutes calculées par `elements.py` à partir de la structure de la séquence, jamais de son contenu :

1. **Les mots** (`words`, [elements.py](elements.py)). Dans le contexte puis dans la question, on parcourt les jetons non spéciaux. Un jeton commence un nouveau mot :
   - s'il est le premier du segment ;
   - s'il porte le préfixe d'espace `Ġ` ;
   - s'il n'est fait que de ponctuation ;
   - ou si le jeton d'avant n'était que ponctuation.

   Un jeton fait d'une espace seule s'attache au mot suivant. Par exemple :

   ```
   jetons : The | Ġsky | Ġis | Ġblue | .     Ġbank | rupt     Ġpatient | 's
   mots   : The | sky  | is  | blue  | .     bankrupt         patient's
   ```

2. **Les phrases du contexte** (`sentences`). Une phrase se termine sur un mot de ponctuation qui contient `.`, `!` ou `?`. Un objet JSON, qui n'en contient pas, forme une seule phrase.
3. **La question entière** : tous les jetons non spéciaux entre `<q>` et la première option.
4. **Le contexte entier** : tous les jetons non spéciaux entre `<state>` et `<q>`.

Les jetons spéciaux (délimiteurs, marqueurs) ne sont jamais enlevés : sans eux, le modèle ne saurait plus où est la question ni où lire sa réponse.

---

## 5. Le poids d'un élément

On note \(x\) l'entrée d'origine et \(x \setminus E\) l'entrée sans l'élément \(E\). Le **poids** de \(E\) est :

\[
w(E) = m(x) - m(x \setminus E).
\]

- Si \(w > 0\), enlever \(E\) fait **baisser** le score. \(E\) poussait donc vers oui.
- Si \(w < 0\), enlever \(E\) fait **monter** le score. \(E\) poussait vers non.

Exemple tiré de `sky_b`, avec le contexte « The sky is green. » et la question « Is the sky blue? » :

```
m(x)                    = +1,02   (oui, P(oui) = 64,9 %)
m(x sans « green »)     = +5,40
w(« green »)            = 1,02 − 5,40 = −4,38   → « green » poussait vers non
```

Sans « green », le modèle est bien plus sûr que le ciel est bleu. « green » tirait donc vers non, mais pas assez pour faire changer la réponse.

---

## 6. Deux façons d'enlever, et pourquoi deux

Enlever un mot d'un texte n'est pas une opération évidente pour un réseau de neurones. L'étape en utilise deux, que l'on appelle **références** :

- **Le retrait** (`removed`) : les jetons disparaissent, et la séquence raccourcit. Tout ce qui suit se décale d'une ou plusieurs positions, les marqueurs aussi. `markers_of` ([instrument.py](instrument.py)) les retrouve par leur id.

  ```
  avant  : <bos> <state> The Ġsky Ġis Ġgreen . <q> Is Ġthe Ġsky Ġblue ? <opt> <mask> ...   (marqueurs en 14 et 26)
  après  : <bos> <state> The Ġsky Ġis . <q> Is Ġthe Ġsky Ġblue ? <opt> <mask> ...          (marqueurs en 13 et 25)
  ```

  Le texte de chaque option est écrit par le code du modèle, par exemple « false: no, the statement does not hold ». Il n'est jamais retiré.

- **Le masquage** (`masked`) : les jetons sont remplacés par `<|pad|>`, le jeton de remplissage du modèle (id 0). La séquence garde sa longueur et ses positions.

  ```
  après  : <bos> <state> The Ġsky Ġis <|pad|> . <q> Is Ġthe Ġsky Ġblue ? <opt> <mask> ...  (marqueurs en 14 et 26)
  ```

Aucune des deux n'est une « absence parfaite ». Le retrait produit un texte grammaticalement abîmé (« The sky is . »). Le masquage introduit un jeton que le modèle n'a jamais vu au milieu d'une phrase. On calcule donc les deux poids, \(w_R\) (retrait) et \(w_M\) (masquage), et on ne croit un sens que si les deux s'accordent (`status`, [elements.py](elements.py)) :

| \(w_R\) | \(w_M\) | Statut |
|---|---|---|
| −4,38 | −5,03 | **établi** : même signe, tous deux au-dessus de \(10^{-4}\) |
| −2,09 | +0,52 | **incertain** : signes opposés |
| \(2 \cdot 10^{-5}\) | \(3 \cdot 10^{-5}\) | **nul** : tous deux sous le seuil |

Le seuil de \(10^{-4}\) vient de l'étape 1 : en dessous, une différence de score n'est pas interprétée ([étape 1, section 18](../step_1/noob-fr.md#18-le-bruit-numérique)).

---

## 7. Pourquoi ne pas simplement retaper le texte sans le mot ?

On pourrait écrire « The sky is . » et appeler l'API. Mais l'API **re-tokenise** le texte, et le découpage des mots voisins peut alors changer. On ne saurait plus si l'effet vient du mot enlevé ou du nouveau découpage.

L'étape travaille donc directement sur la liste des ids, avec une **boucle recopiée** du modèle (`forward`, [instrument.py](instrument.py)). C'est le même calcul, opération par opération, que le modèle d'origine, mais il accepte n'importe quelle liste d'ids. L'étape 3 l'a introduite pour intervenir à l'intérieur du modèle ([étape 3, section 7](../step_3/noob-fr.md#7-le-point-dentrée--recopier-la-boucle-du-tronc)). Ici, aucune intervention interne n'est faite : la boucle est réduite à son calcul.

`verify.py` contrôle trois choses, au bit près, pour chacune des 90 décisions :

1. la boucle recopiée redonne les probabilités de l'API ;
2. une séquence où l'on n'enlève rien redonne le même score ;
3. retirer tous les jetons du contexte donne exactement la séquence que construit l'API pour un contexte vide, et les mêmes probabilités.

Le troisième contrôle garantit que le « score sans contexte » des justifications est celui que l'API donnerait vraiment si l'on posait la question sans contexte.

---

## 8. Le rôle du contexte

On compare \(m(x)\) au score sans contexte, \(m_\varnothing\).

- Si les signes diffèrent, **le contexte fait basculer la réponse**. Par exemple, dans `q_package`, la question « Did the package arrive on time? » obtient P(oui) = 92,4 % sans contexte. Avec « The package did not arrive on time. », elle obtient 1,3 %.
- S'ils sont égaux, le modèle aurait répondu pareil sans contexte : le contexte n'a fait que renforcer ou affaiblir sa réponse.

C'est l'information la plus robuste d'une justification. Elle est exacte au bit près (contrôle 3) et ne dépend d'aucun choix de référence, puisqu'un contexte vide est une entrée normale pour le modèle.

---

## 9. Le contrôle du classement : comparer au hasard

Une justification classe les mots du plus lourd au plus léger. Ce classement est-il meilleur que le hasard ? On le teste (`explain`, [weights.py](weights.py)) :

1. On prend les \(k = \min(3, n)\) mots établis les plus lourds qui poussent vers la réponse donnée.
2. On les retire **ensemble** et on mesure le **recul** du score vers l'autre réponse :
   \[
   \text{recul} = s \cdot (m(x) - m(x \setminus \text{les } k \text{ mots})), \quad s = +1 \text{ si la réponse est oui, } -1 \text{ sinon.}
   \]
   Un recul positif veut dire qu'on s'éloigne de la réponse donnée.
3. On recommence 100 fois en retirant \(k\) mots **tirés au hasard** parmi tous les mots. Le générateur est `random.Random(0)` : la graine 0 rend les tirages identiques à chaque exécution.
4. On calcule une **valeur p** :
   \[
   p = \frac{1 + \#\{\text{tirages dont le recul} \ge \text{celui des } k \text{ mots}\}}{101}.
   \]

Exemple : si 2 tirages sur 100 font au moins aussi bien, \(p = 3/101 \approx 0{,}030\). Une valeur p petite signifie que le hasard fait rarement aussi bien : le classement désigne de vrais mots lourds. On fixe le seuil à 0,05 : au-dessus, le classement n'est pas soutenu. On ajoute 1 au numérateur et au dénominateur pour que \(p\) ne soit jamais exactement 0 avec seulement 100 tirages. La notion de comparaison au hasard est présentée à l'[étape 3, section 14](../step_3/noob-fr.md#14-la-spécificité--comparer-au-hasard).

---

## 10. La non-additivité

Si les poids s'additionnaient, retirer ensemble deux mots de poids +2 et +3 ferait reculer le score de 5. En pratique, le recul conjoint est souvent bien plus petit que la somme.

```
sky_b : poids seuls de « ? », « blue », « sky »  →  somme  9,53
        retrait des trois ensemble               →  recul  4,41
```

Le réseau n'est pas une somme de contributions indépendantes. Retirer « blue » change déjà la façon dont le reste de la phrase est lu, si bien que retirer ensuite « sky » ne coûte plus autant. Le README donne la médiane du rapport « recul conjoint / somme » sur les décisions : 0,456.

---

## 11. La bascule

On retire les mots qui soutiennent la réponse, du plus lourd au plus léger, un de plus à chaque fois, jusqu'à ce que le signe de \(m\) change. On rapporte les mots retirés. Exemple de `q_invest_mixed` :

```
m(x) = −0,83 (non). On retire « Z » (le plus lourd vers non) : m = +0,15 → la réponse devient oui.
```

C'est une recherche **gloutonne** : elle prend toujours le choix qui paraît le meilleur sur le moment, sans revenir en arrière. Elle ne garantit pas le plus petit ensemble de mots qui fasse basculer la réponse.

---

## 12. Les prédictions et la base du hasard

Comme aux étapes précédentes, les prédictions sont écrites dans `doc/PLAN.md` **avant** toute mesure ([étape 3, section 16](../step_3/noob-fr.md#16-écrire-les-hypothèses-avant-les-résultats)). Ainsi, on ne peut pas ajuster ce qu'on prédit à ce qu'on a observé.

Une part « supérieure à la moitié » ne veut pas toujours dire grand-chose. Il faut la comparer à ce que donnerait le hasard :

- **P1** demande que le mot modifié dans une paire soit le plus lourd de son segment. Un segment compte environ 6 mots : au hasard, on tomberait juste environ une fois sur 6. Sur 70 textes, on attend 11,6 réussites au hasard ; on en observe 40. C'est nettement mieux.
- **P2** demande que la phrase la plus lourde soit la phrase décisive, parmi deux phrases. Au hasard, on tombe juste une fois sur deux. On attend 4,5 réussites sur 9 ; on en observe 5. Ce n'est pas mieux que le hasard, même si la part dépasse la moitié.

---

## 13. La justification écrite

`report.py` écrit, pour chaque décision, un fichier `outputs/justifications/<id>.md` par **gabarit** : des phrases fixes, remplies avec les nombres des mesures. Aucun nombre n'est écrit à la main. Il contient sept parties : Réponse, Rôle du contexte, Éléments qui ont pesé, Éléments incertains, Bascule, Contrôle du classement, Limite.

Pour vérifier qu'aucun nombre n'est inventé, `report.py` procède en trois temps :

1. il extrait tous les nombres du texte, sauf ceux du texte de l'entrée cité entre guillemets « … » ;
2. il calcule toutes les écritures possibles des mesures de la décision ;
3. il échoue si un nombre du texte n'en fait pas partie.

La partie **Limite** rappelle que les poids décrivent le calcul du modèle (ce qui a fait bouger son score), pas la justesse de sa réponse. Si le modèle répond oui à « Can fish fly? », la justification dira honnêtement sur quoi il s'est appuyé. Elle ne rend pas la réponse juste.

---

## 14. Les fichiers produits, et comment les lire

| Fichier | Contenu |
|---|---|
| `outputs/verify.json` | Les trois contrôles d'exactitude, par décision, et l'environnement |
| `outputs/weights.json` | Toutes les mesures, par décision : score, contexte, question, phrases, mots (avec `w_removal`, `w_mask`, `status`, `toward`), contrôle, bascule, mots modifiés de la paire |
| `outputs/justifications/<id>.md` | La justification d'une décision |
| `outputs/justifications.md` | Les 90 justifications à la suite |
| `outputs/report.md`, `report.json` | Synthèse, P(oui) sans contexte par question, prédictions, critères |

Pour lire un mot dans `weights.json` : `"w_removal": -4.38` veut dire que le retirer fait monter le score de 4,38, donc qu'il poussait vers non. `"toward": false` veut dire qu'il poussait contre la réponse donnée.

---

## 15. Les fichiers de l'étape

| Fichier | Rôle |
|---|---|
| `cases.py` | Les données : les 35 paires recopiées et les 20 questions nouvelles |
| `instrument.py` | Chargement du modèle, sérialisation, boucle recopiée réduite, `markers_of` |
| `elements.py` | Liste des décisions, découpage en mots et phrases, retrait, masquage, score, statut |
| `verify.py` | Les trois contrôles d'exactitude |
| `weights.py` | Les poids, le rôle du contexte, le contrôle du classement et la bascule |
| `report.py` | Les justifications, le contrôle des nombres, les prédictions et les critères |

---

## Glossaire

- **Bascule** : ensemble de mots dont le retrait change la réponse ; ici trouvé par une recherche gloutonne.
- **Base du hasard** : nombre de réussites qu'on attendrait si le choix était fait au hasard ; sert à juger une prédiction.
- **Élément** : groupe de jetons dont on mesure le poids (mot, phrase, question, contexte).
- **Établi, incertain, nul** : statut d'un poids selon l'accord des deux références.
- **Gabarit** : phrase fixe dont les trous sont remplis par des nombres mesurés.
- **Glouton** : qui prend à chaque pas le meilleur choix immédiat, sans revenir en arrière.
- **Graine** : nombre qui fixe la suite des tirages d'un générateur aléatoire, pour pouvoir la rejouer.
- **Jeton de remplissage (`<|pad|>`)** : jeton prévu pour compléter des séquences de longueurs différentes ; utilisé ici pour masquer.
- **Marqueur** : jeton `<mask>` d'une option, où le modèle produit le logit de cette option.
- **Masquage** : remplacer les jetons d'un élément par `<|pad|>`, sans changer la longueur.
- **Non-additivité** : le poids de plusieurs éléments retirés ensemble n'est pas la somme de leurs poids seuls.
- **Poids** \(w(E) = m(x) - m(x \setminus E)\) : positif, l'élément poussait vers oui ; négatif, vers non.
- **Recul** : déplacement du score vers l'autre réponse quand on retire des mots.
- **Référence** : la façon d'« enlever » un élément (retrait ou masquage).
- **Retrait** : supprimer les jetons d'un élément ; la séquence raccourcit.
- **Rôle du contexte** : comparaison du score avec et sans contexte.
- **Score de décision** \(m = z_\text{oui} - z_\text{non}\) : positif, le modèle répond oui.
- **Valeur p** : part (corrigée) des tirages au hasard qui font au moins aussi bien ; petite, le résultat n'est pas dû au hasard.
