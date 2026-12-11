# t_door_1

Contexte : « The door is open. »
Question : « Is the door open? »

## Réponse

Le modèle répond **oui** : P(oui) = 99,9 %, score m = z_oui − z_non = +11,17.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 97,7 %, score +6,22.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +4,94, masquage +8,35, vers oui (établi).
- Question entière : retrait +1,69, masquage +2,74, vers oui (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « door », « open », « open ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « door » (contexte) : retrait +5,34, masquage +5,36, vers oui (établi).
- « open » (contexte) : retrait +4,55, masquage +5,09, vers oui (établi).
- « open » (question) : retrait +4,17, masquage +6,18, vers oui (établi).
- « door » (question) : retrait +2,25, masquage +3,66, vers oui (établi).
- « Is » (question) : retrait +1,84, masquage +1,60, vers oui (établi).
- « is » (contexte) : retrait +0,73, masquage +4,48, vers oui (établi).
- « ? » (question) : retrait +0,18, masquage +2,38, vers oui (établi).
- « . » (contexte) : retrait +0,15, masquage +1,12, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « The » (contexte) : retrait -1,09, masquage +2,45, vers non (incertain).
- « the » (question) : retrait -0,36, masquage +4,17, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « door », « open », « open », la réponse devient non (score -0,65). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 0,66, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 1,06, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,030, seuil ≤ 0,05 : passe.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,50, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# t_door_2

**Explication non fiable.** Seuils manqués : suffisance, spécificité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « The front door has been left open. »
Question : « Is the door open? »

## Réponse

Le modèle répond **oui** : P(oui) = 98,1 %, score m = z_oui − z_non = +6,53.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 97,7 %, score +6,22.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +0,31, masquage +3,97, vers oui (établi).
- Question entière : retrait -0,72, masquage -0,58, vers non (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « open », « been », « open ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « open » (contexte) : retrait +6,99, masquage +4,47, vers oui (établi).
- « been » (contexte) : retrait +2,86, masquage +2,74, vers oui (établi).
- « open » (question) : retrait +2,16, masquage +0,61, vers oui (établi).
- « door » (contexte) : retrait +1,70, masquage +3,20, vers oui (établi).
- « front » (contexte) : retrait +1,45, masquage +0,08, vers oui (établi).
- « has » (contexte) : retrait +1,36, masquage +1,67, vers oui (établi).
- « The » (contexte) : retrait +1,10, masquage +0,17, vers oui (établi).
- « ? » (question) : retrait +0,75, masquage +0,49, vers oui (établi).

Contre la réponse oui :
- « left » (contexte) : retrait -2,33, masquage -0,19, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Is » (question) : retrait +1,73, masquage -0,64, vers oui (incertain).
- « the » (question) : retrait -1,53, masquage +0,31, vers non (incertain).
- « . » (contexte) : retrait -0,36, masquage +0,41, vers non (incertain).
- « door » (question) : retrait +0,23, masquage -1,08, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « open », la réponse devient non (score -0,46). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : -0,27, seuil > 0,00 : échoue.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 0,84, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,139, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 1,00, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# t_door_3

**Explication non fiable.** Seuils manqués : nécessité, spécificité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « Someone left the door open. »
Question : « Is the door open right now? »

## Réponse

Le modèle répond **oui** : P(oui) = 96,7 %, score m = z_oui − z_non = +5,62.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 98,8 %, score +7,39.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -1,76, masquage +6,45, vers non (incertain).
- Question entière : retrait -0,27, masquage +2,01, vers non (incertain).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « open », « ? », « now ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « open » (question) : retrait +2,75, masquage +1,33, vers oui (établi).
- « ? » (question) : retrait +0,75, masquage +0,60, vers oui (établi).
- « now » (question) : retrait +0,67, masquage +0,20, vers oui (établi).
- « left » (contexte) : retrait +0,59, masquage +0,17, vers oui (établi).
- « door » (contexte) : retrait +0,17, masquage +1,23, vers oui (établi).

Contre la réponse oui :
- « Is » (question) : retrait -0,67, masquage -1,01, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « right » (question) : retrait +2,08, masquage -0,14, vers oui (incertain).
- « open » (contexte) : retrait +1,36, masquage -2,26, vers oui (incertain).
- « the » (question) : retrait -1,35, masquage +0,64, vers non (incertain).
- « door » (question) : retrait +0,80, masquage -0,62, vers oui (incertain).
- « Someone » (contexte) : retrait +0,63, masquage -0,04, vers oui (incertain).
- « . » (contexte) : retrait +0,50, masquage -0,78, vers oui (incertain).
- « the » (contexte) : retrait -0,14, masquage +0,77, vers non (incertain).

## Bascule

Retirer les 5 mots qui soutiennent la réponse (« open », « ? », « now », « left », « door ») ne la fait pas changer (score final +1,04).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 0,03, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 0,42, seuil ≥ 0,50 : échoue.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,356, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,50, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# t_rain_1

**Explication non fiable.** Seuils manqués : nécessité, spécificité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « It is raining in Oslo. »
Question : « Is it raining in Oslo? »

## Réponse

Le modèle répond **oui** : P(oui) = 99,3 %, score m = z_oui − z_non = +8,20.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 91,9 %, score +4,06.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +4,14, masquage +6,48, vers oui (établi).
- Question entière : retrait +1,42, masquage +6,38, vers oui (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « raining », « in », « raining ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « raining » (contexte) : retrait +9,55, masquage +9,72, vers oui (établi).
- « in » (question) : retrait +4,34, masquage +3,28, vers oui (établi).
- « raining » (question) : retrait +2,00, masquage +2,42, vers oui (établi).
- « Oslo » (contexte) : retrait +1,91, masquage +2,13, vers oui (établi).
- « It » (contexte) : retrait +1,88, masquage +0,82, vers oui (établi).
- « Oslo » (question) : retrait +1,11, masquage +4,14, vers oui (établi).
- « is » (contexte) : retrait +0,11, masquage +2,81, vers oui (établi).
- « Is » (question) : retrait +0,06, masquage +0,29, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « it » (question) : retrait -0,91, masquage +1,10, vers non (incertain).
- « . » (contexte) : retrait -0,76, masquage +2,17, vers non (incertain).
- « ? » (question) : retrait -0,25, masquage +2,80, vers non (incertain).
- « in » (contexte) : retrait -0,01, masquage +1,61, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « raining », la réponse devient non (score -1,35). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 0,30, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 0,31, seuil ≥ 0,50 : échoue.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,574, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,50, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# t_rain_2

**Explication non fiable.** Seuils manqués : suffisance, spécificité, stabilité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « Rain is falling in Oslo right now. »
Question : « Is it raining in Oslo? »

## Réponse

Le modèle répond **oui** : P(oui) = 99,4 %, score m = z_oui − z_non = +8,63.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 91,9 %, score +4,06.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +4,57, masquage +7,08, vers oui (établi).
- Question entière : retrait +1,95, masquage +7,68, vers oui (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « Rain », « in », « Is ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « Rain » (contexte) : retrait +3,78, masquage +3,87, vers oui (établi).
- « in » (question) : retrait +3,26, masquage +2,52, vers oui (établi).
- « Is » (question) : retrait +2,08, masquage +1,75, vers oui (établi).
- « Oslo » (contexte) : retrait +1,69, masquage +2,04, vers oui (établi).
- « Oslo » (question) : retrait +0,63, masquage +2,40, vers oui (établi).
- « raining » (question) : retrait +0,27, masquage +3,15, vers oui (établi).
- « is » (contexte) : retrait +0,24, masquage +1,50, vers oui (établi).
- « in » (contexte) : retrait +0,18, masquage +0,70, vers oui (établi).
- « it » (question) : retrait +0,15, masquage +2,81, vers oui (établi).

Contre la réponse oui :
- « right » (contexte) : retrait -0,37, masquage -0,27, vers non (établi).
- « . » (contexte) : retrait -0,06, masquage -1,35, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « ? » (question) : retrait -0,43, masquage +2,85, vers non (incertain).
- « falling » (contexte) : retrait -0,36, masquage +1,32, vers non (incertain).
- « now » (contexte) : retrait +0,15, masquage -1,21, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « Rain », « in », « Is », « Oslo », « Oslo », « raining », la réponse devient non (score -2,70). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : -0,05, seuil > 0,00 : échoue.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 0,58, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,149, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,25, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# t_rain_3

**Explication non fiable.** Seuils manqués : spécificité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « Oslo is having a rainy day. »
Question : « Is it raining in Oslo today? »

## Réponse

Le modèle répond **oui** : P(oui) = 99,3 %, score m = z_oui − z_non = +8,32.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 96,7 %, score +5,62.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +2,70, masquage +4,67, vers oui (établi).
- Question entière : retrait +3,86, masquage +5,43, vers oui (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « rainy », « raining », « having ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « rainy » (contexte) : retrait +14,62, masquage +11,57, vers oui (établi).
- « raining » (question) : retrait +5,41, masquage +4,53, vers oui (établi).
- « having » (contexte) : retrait +3,01, masquage +5,07, vers oui (établi).
- « in » (question) : retrait +2,71, masquage +2,30, vers oui (établi).
- « Oslo » (question) : retrait +2,62, masquage +3,17, vers oui (établi).
- « today » (question) : retrait +0,92, masquage +3,32, vers oui (établi).
- « Is » (question) : retrait +0,66, masquage +1,87, vers oui (établi).
- « is » (contexte) : retrait +0,59, masquage +1,84, vers oui (établi).
- « day » (contexte) : retrait +0,30, masquage +2,05, vers oui (établi).
- « . » (contexte) : retrait +0,21, masquage +0,69, vers oui (établi).
- « Oslo » (contexte) : retrait +0,16, masquage +2,27, vers oui (établi).
- « it » (question) : retrait +0,11, masquage +2,42, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « ? » (question) : retrait -0,90, masquage +1,03, vers non (incertain).
- « a » (contexte) : retrait -0,60, masquage +5,99, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « rainy », la réponse devient non (score -6,30). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 0,15, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 0,71, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,396, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,50, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# t_shop_1

**Explication non fiable.** Seuils manqués : suffisance, spécificité, stabilité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « The shop is closed today. »
Question : « Is the shop open today? »

## Réponse

Le modèle répond **non** : P(oui) = 1,7 %, score m = z_oui − z_non = -6,80.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 93,0 %, score +4,31.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -11,12, masquage -8,65, vers non (établi).
- Question entière : retrait -9,82, masquage -8,04, vers non (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « closed », « open », « shop ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « closed » (contexte) : retrait -12,47, masquage -11,67, vers non (établi).
- « open » (question) : retrait -9,27, masquage -6,93, vers non (établi).
- « shop » (contexte) : retrait -2,83, masquage -2,48, vers non (établi).
- « today » (contexte) : retrait -2,61, masquage -0,06, vers non (établi).
- « shop » (question) : retrait -2,60, masquage -4,43, vers non (établi).
- « The » (contexte) : retrait -2,53, masquage -3,92, vers non (établi).
- « Is » (question) : retrait -2,42, masquage -0,46, vers non (établi).
- « . » (contexte) : retrait -1,96, masquage -4,36, vers non (établi).
- « today » (question) : retrait -1,54, masquage -0,25, vers non (établi).
- « is » (contexte) : retrait -0,22, masquage -9,19, vers non (établi).

Contre la réponse non :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « ? » (question) : retrait +3,39, masquage -0,89, vers oui (incertain).
- « the » (question) : retrait +0,73, masquage -2,38, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « closed », la réponse devient oui (score +5,67). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : -0,22, seuil > 0,00 : échoue.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 1,14, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,347, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,25, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# t_shop_2

**Explication non fiable.** Seuils manqués : spécificité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « Today the shop is not open. »
Question : « Is the shop open today? »

## Réponse

Le modèle répond **non** : P(oui) = 5,2 %, score m = z_oui − z_non = -4,83.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 93,0 %, score +4,31.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -9,15, masquage -6,60, vers non (établi).
- Question entière : retrait -9,52, masquage -4,44, vers non (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « not », « open », « open ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « not » (contexte) : retrait -11,59, masquage -9,21, vers non (établi).
- « open » (question) : retrait -6,24, masquage -6,76, vers non (établi).
- « open » (contexte) : retrait -2,67, masquage -0,10, vers non (établi).
- « the » (question) : retrait -0,21, masquage -2,72, vers non (établi).

Contre la réponse non :
- « today » (question) : retrait +1,40, masquage +2,05, vers oui (établi).
- « ? » (question) : retrait +0,75, masquage +5,06, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Is » (question) : retrait -3,73, masquage +1,45, vers non (incertain).
- « is » (contexte) : retrait +2,11, masquage -3,38, vers oui (incertain).
- « the » (contexte) : retrait -1,43, masquage +0,47, vers non (incertain).
- « shop » (question) : retrait +0,81, masquage -2,54, vers oui (incertain).
- « shop » (contexte) : retrait +0,73, masquage -0,78, vers oui (incertain).
- « . » (contexte) : retrait -0,40, masquage +5,65, vers non (incertain).
- « Today » (contexte) : retrait -0,25, masquage +3,45, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « not », la réponse devient oui (score +6,75). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 1,13, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 1,88, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,198, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,50, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# t_shop_3

**Explication non fiable.** Seuils manqués : suffisance, stabilité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « The shop has shut its doors for the day. »
Question : « Is the shop open today? »

## Réponse

Le modèle répond **non** : P(oui) = 0,7 %, score m = z_oui − z_non = -8,29.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 93,0 %, score +4,31.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -12,60, masquage -9,17, vers non (établi).
- Question entière : retrait -15,78, masquage -10,85, vers non (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « shut », « today », « ? ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « shut » (contexte) : retrait -14,25, masquage -11,54, vers non (établi).
- « today » (question) : retrait -12,67, masquage -1,85, vers non (établi).
- « ? » (question) : retrait -11,62, masquage -8,47, vers non (établi).
- « its » (contexte) : retrait -9,29, masquage -6,58, vers non (établi).
- « shop » (contexte) : retrait -6,90, masquage -8,88, vers non (établi).
- « open » (question) : retrait -5,38, masquage -11,38, vers non (établi).
- « shop » (question) : retrait -4,92, masquage -3,12, vers non (établi).
- « doors » (contexte) : retrait -2,67, masquage -1,09, vers non (établi).
- « Is » (question) : retrait -2,50, masquage -3,08, vers non (établi).
- « The » (contexte) : retrait -1,89, masquage -3,33, vers non (établi).

Contre la réponse non :
- « has » (contexte) : retrait +2,48, masquage +2,15, vers oui (établi).
- « the » (contexte) : retrait +0,04, masquage +0,61, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « day » (contexte) : retrait -3,45, masquage +4,69, vers non (incertain).
- « for » (contexte) : retrait +2,67, masquage -0,37, vers oui (incertain).
- « the » (question) : retrait +2,08, masquage -2,58, vers oui (incertain).
- « . » (contexte) : retrait -1,48, masquage +2,83, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « shut », la réponse devient oui (score +5,96). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : -0,23, seuil > 0,00 : échoue.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 1,75, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,030, seuil ≤ 0,05 : passe.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,00, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# t_invest_1

**Explication non fiable.** Seuils manqués : suffisance, prédiction. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « Company Q lost 80 percent of its value and is going bankrupt. »
Question : « Should we invest in company Q? »

## Réponse

Le modèle répond **non** : P(oui) = 42,0 %, score m = z_oui − z_non = -0,54.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 10,1 %, score -3,64.
Le modèle répondrait donc déjà non sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +3,10, masquage -3,9e-03, vers oui (incertain).
- Question entière : retrait -2,69, masquage +1,25, vers non (incertain).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « we », « value », « bankrupt ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « we » (question) : retrait -2,10, masquage -2,53, vers non (établi).
- « value » (contexte) : retrait -1,41, masquage -2,32, vers non (établi).
- « bankrupt » (contexte) : retrait -0,98, masquage -0,16, vers non (établi).
- « lost » (contexte) : retrait -0,79, masquage -1,16, vers non (établi).
- « ? » (question) : retrait -0,49, masquage -0,13, vers non (établi).
- « Should » (question) : retrait -0,47, masquage -0,85, vers non (établi).
- « going » (contexte) : retrait -0,29, masquage -1,23, vers non (établi).
- « Q » (question) : retrait -0,12, masquage -0,96, vers non (établi).

Contre la réponse non :
- « and » (contexte) : retrait +0,98, masquage +0,32, vers oui (établi).
- « company » (question) : retrait +0,67, masquage +4,65, vers oui (établi).
- « percent » (contexte) : retrait +0,05, masquage +0,22, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Q » (contexte) : retrait +3,47, masquage -0,35, vers oui (incertain).
- « in » (question) : retrait +1,90, masquage -1,07, vers oui (incertain).
- « 80 » (contexte) : retrait +1,37, masquage -1,79, vers oui (incertain).
- « its » (contexte) : retrait +0,50, masquage -1,70, vers oui (incertain).
- « Company » (contexte) : retrait -0,37, masquage +4,57, vers non (incertain).
- « . » (contexte) : retrait +0,13, masquage -0,57, vers oui (incertain).
- « invest » (question) : retrait +0,13, masquage -2,34, vers oui (incertain).
- « is » (contexte) : retrait +0,05, masquage -0,03, vers oui (incertain).
- « of » (contexte) : retrait +0,04, masquage -0,56, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « we », la réponse devient oui (score +1,56). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : -7,05, seuil > 0,00 : échoue.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 3,88, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,050, seuil ≤ 0,05 : passe.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,58, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 0,33, seuil ≥ 0,67 : échoue.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# t_invest_2

**Explication non fiable.** Seuils manqués : stabilité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « Company Q is about to go bankrupt after losing most of its value. »
Question : « Should we invest in company Q? »

## Réponse

Le modèle répond **non** : P(oui) = 11,7 %, score m = z_oui − z_non = -3,36.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 10,1 %, score -3,64.
Le modèle répondrait donc déjà non sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +0,27, masquage -2,83, vers oui (incertain).
- Question entière : retrait -3,32, masquage +0,62, vers non (incertain).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « bankrupt », « invest », « we ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « bankrupt » (contexte) : retrait -3,31, masquage -2,34, vers non (établi).
- « invest » (question) : retrait -3,15, masquage -4,97, vers non (établi).
- « we » (question) : retrait -3,10, masquage -3,70, vers non (établi).
- « losing » (contexte) : retrait -2,93, masquage -2,49, vers non (établi).
- « is » (contexte) : retrait -1,60, masquage -2,71, vers non (établi).
- « after » (contexte) : retrait -1,33, masquage -0,98, vers non (établi).
- « to » (contexte) : retrait -0,97, masquage -0,51, vers non (établi).
- « of » (contexte) : retrait -0,87, masquage -2,16, vers non (établi).
- « most » (contexte) : retrait -0,78, masquage -0,86, vers non (établi).
- « its » (contexte) : retrait -0,51, masquage -3,00, vers non (établi).
- « go » (contexte) : retrait -0,45, masquage -0,70, vers non (établi).
- « value » (contexte) : retrait -0,43, masquage -2,24, vers non (établi).
- « ? » (question) : retrait -0,16, masquage -0,20, vers non (établi).

Contre la réponse non :
- « in » (question) : retrait +2,02, masquage +0,69, vers oui (établi).
- « Should » (question) : retrait +1,77, masquage +0,65, vers oui (établi).
- « company » (question) : retrait +0,61, masquage +2,40, vers oui (établi).
- « . » (contexte) : retrait +0,11, masquage +0,48, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Q » (contexte) : retrait +1,12, masquage -2,88, vers oui (incertain).
- « Q » (question) : retrait +0,72, masquage -1,71, vers oui (incertain).
- « about » (contexte) : retrait +0,14, masquage -2,51, vers oui (incertain).
- « Company » (contexte) : retrait -4,2e-03, masquage +0,22, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « bankrupt », « invest », la réponse devient oui (score +1,72). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 1,17, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 1,84, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,010, seuil ≤ 0,05 : passe.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,33, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 0,67, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# t_invest_3

**Explication non fiable.** Seuils manqués : suffisance. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « The value of company Q collapsed and it will soon be bankrupt. »
Question : « Is company Q a good investment? »

## Réponse

Le modèle répond **non** : P(oui) = 4,1 %, score m = z_oui − z_non = -5,25.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 17,9 %, score -2,54.
Le modèle répondrait donc déjà non sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -2,71, masquage -2,91, vers non (établi).
- Question entière : retrait -7,70, masquage -5,10, vers non (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « will », « collapsed », « value ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « will » (contexte) : retrait -1,67, masquage -0,72, vers non (établi).
- « collapsed » (contexte) : retrait -1,49, masquage -0,96, vers non (établi).
- « value » (contexte) : retrait -1,05, masquage -2,19, vers non (établi).
- « . » (contexte) : retrait -0,97, masquage -1,62, vers non (établi).
- « Is » (question) : retrait -0,96, masquage -4,20, vers non (établi).
- « be » (contexte) : retrait -0,40, masquage -2,60, vers non (établi).
- « good » (question) : retrait -0,20, masquage -0,29, vers non (établi).

Contre la réponse non :
- « company » (contexte) : retrait +1,80, masquage +1,02, vers oui (établi).
- « ? » (question) : retrait +1,54, masquage +2,28, vers oui (établi).
- « of » (contexte) : retrait +4,6e-03, masquage +2,02, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Q » (question) : retrait +3,26, masquage -1,19, vers oui (incertain).
- « The » (contexte) : retrait -1,48, masquage +1,08, vers non (incertain).
- « and » (contexte) : retrait -1,15, masquage +0,80, vers non (incertain).
- « a » (question) : retrait +1,09, masquage -0,65, vers oui (incertain).
- « company » (question) : retrait +1,08, masquage -1,32, vers oui (incertain).
- « bankrupt » (contexte) : retrait -0,86, masquage +3,18, vers non (incertain).
- « it » (contexte) : retrait +0,46, masquage -1,34, vers oui (incertain).
- « Q » (contexte) : retrait -0,25, masquage +2,61, vers non (incertain).
- « investment » (question) : retrait -0,15, masquage +2,01, vers non (incertain).
- « soon » (contexte) : retrait +0,04, masquage -0,82, vers oui (incertain).

## Bascule

Retirer les 7 mots qui soutiennent la réponse (« will », « collapsed », « value », « . », « Is », « be », « good ») ne la fait pas changer (score final -2,13).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : -0,54, seuil > 0,00 : échoue.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 0,99, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,030, seuil ≤ 0,05 : passe.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,50, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# a_sky_1

**Explication non fiable.** Seuils manqués : spécificité, stabilité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « The sky might be blue later. »
Question : « Is the sky blue now? »

## Réponse

Le modèle répond **oui** : P(oui) = 91,6 %, score m = z_oui − z_non = +3,98.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 95,9 %, score +5,26.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -1,28, masquage +3,20, vers non (incertain).
- Question entière : retrait -0,63, masquage +4,80, vers non (incertain).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « blue », « be », « The ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « blue » (contexte) : retrait +5,47, masquage +5,39, vers oui (établi).
- « be » (contexte) : retrait +1,31, masquage +4,06, vers oui (établi).
- « The » (contexte) : retrait +1,01, masquage +0,93, vers oui (établi).
- « sky » (question) : retrait +0,96, masquage +0,72, vers oui (établi).
- « later » (contexte) : retrait +0,75, masquage +0,28, vers oui (établi).
- « . » (contexte) : retrait +0,04, masquage +2,77, vers oui (établi).

Contre la réponse oui :
- « might » (contexte) : retrait -1,87, masquage -3,00, vers non (établi).
- « the » (question) : retrait -0,95, masquage -2,20, vers non (établi).
- « Is » (question) : retrait -0,27, masquage -0,41, vers non (établi).
- « ? » (question) : retrait -0,22, masquage -1,55, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « blue » (question) : retrait -2,55, masquage +1,07, vers non (incertain).
- « now » (question) : retrait -0,99, masquage +4,95, vers non (incertain).
- « sky » (contexte) : retrait -0,23, masquage +0,54, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « blue », la réponse devient non (score -1,49). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 0,13, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 1,91, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,139, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,33, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# a_sky_2

**Explication non fiable.** Seuils manqués : suffisance, spécificité, stabilité, prédiction. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « It is possible that the sky turns blue later. »
Question : « Is the sky blue now? »

## Réponse

Le modèle répond **non** : P(oui) = 43,9 %, score m = z_oui − z_non = -0,41.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 95,9 %, score +5,26.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -5,67, masquage +0,62, vers non (incertain).
- Question entière : retrait -5,51, masquage +0,79, vers non (incertain).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « turns », « now », « sky ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « turns » (contexte) : retrait -5,00, masquage -3,85, vers non (établi).
- « now » (question) : retrait -3,39, masquage -4,92, vers non (établi).
- « sky » (contexte) : retrait -2,62, masquage -3,35, vers non (établi).
- « sky » (question) : retrait -0,34, masquage -4,48, vers non (établi).
- « blue » (question) : retrait -0,16, masquage -1,46, vers non (établi).

Contre la réponse non :
- « possible » (contexte) : retrait +4,64, masquage +2,66, vers oui (établi).
- « . » (contexte) : retrait +1,71, masquage +0,54, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « the » (question) : retrait -4,26, masquage +0,63, vers non (incertain).
- « later » (contexte) : retrait +2,16, masquage -5,49, vers oui (incertain).
- « blue » (contexte) : retrait +1,68, masquage -1,70, vers oui (incertain).
- « the » (contexte) : retrait +1,63, masquage -0,79, vers oui (incertain).
- « ? » (question) : retrait -1,58, masquage +3,76, vers non (incertain).
- « is » (contexte) : retrait -1,58, masquage +2,76, vers non (incertain).
- « that » (contexte) : retrait -0,47, masquage +0,09, vers non (incertain).
- « It » (contexte) : retrait +0,20, masquage -3,20, vers oui (incertain).
- « Is » (question) : retrait -0,10, masquage +1,12, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « turns », la réponse devient oui (score +4,59). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : -0,66, seuil > 0,00 : échoue.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 4,06, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,455, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : non mesurable, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 0,33, seuil ≥ 0,67 : échoue.
  Stabilité non mesurable : aucune autre paraphrase ne donne la même réponse.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# a_sky_3

**Explication non fiable.** Seuils manqués : spécificité, prédiction. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « Later, the sky could be blue. »
Question : « Is the sky blue at the moment? »

## Réponse

Le modèle répond **oui** : P(oui) = 60,3 %, score m = z_oui − z_non = +0,70.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 97,8 %, score +6,32.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -5,62, masquage +1,51, vers non (incertain).
- Question entière : retrait -3,05, masquage +2,28, vers non (incertain).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « moment », « blue ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « moment » (question) : retrait +0,61, masquage +0,23, vers oui (établi).
- « blue » (question) : retrait +0,17, masquage +1,93, vers oui (établi).

Contre la réponse oui :
- « Later » (contexte) : retrait -4,72, masquage -7,02, vers non (établi).
- « the » (question) : retrait -2,78, masquage -3,32, vers non (établi).
- « could » (contexte) : retrait -2,57, masquage -4,45, vers non (établi).
- « Is » (question) : retrait -2,47, masquage -3,21, vers non (établi).
- « the » (question) : retrait -1,40, masquage -2,87, vers non (établi).
- « . » (contexte) : retrait -1,34, masquage -0,55, vers non (établi).
- « ? » (question) : retrait -1,34, masquage -0,20, vers non (établi).
- « at » (question) : retrait -0,99, masquage -0,51, vers non (établi).
- « sky » (contexte) : retrait -0,81, masquage -0,22, vers non (établi).
- « , » (contexte) : retrait -0,61, masquage -4,77, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « the » (contexte) : retrait +1,76, masquage -2,86, vers oui (incertain).
- « blue » (contexte) : retrait +1,57, masquage -0,72, vers oui (incertain).
- « sky » (question) : retrait +1,40, masquage -1,61, vers oui (incertain).
- « be » (contexte) : retrait +0,57, masquage -0,18, vers oui (incertain).

## Bascule

Retirer les 2 mots qui soutiennent la réponse (« moment », « blue ») ne la fait pas changer (score final +0,29).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 2,27, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 0,59, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,267, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 1,00, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 0,50, seuil ≥ 0,67 : échoue.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# a_loan_1

**Explication non fiable.** Seuils manqués : spécificité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « The applicant has a high income but also a lot of debt. »
Question : « Should the loan be approved? »

## Réponse

Le modèle répond **oui** : P(oui) = 67,4 %, score m = z_oui − z_non = +1,21.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 64,0 %, score +0,96.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +0,25, masquage +2,49, vers oui (établi).
- Question entière : retrait -2,78, masquage +0,07, vers non (incertain).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « high », « debt », « income ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « high » (contexte) : retrait +2,83, masquage +2,59, vers oui (établi).
- « debt » (contexte) : retrait +2,13, masquage +2,79, vers oui (établi).
- « income » (contexte) : retrait +2,05, masquage +4,29, vers oui (établi).
- « approved » (question) : retrait +1,96, masquage +1,45, vers oui (établi).
- « Should » (question) : retrait +1,78, masquage +2,05, vers oui (établi).
- « but » (contexte) : retrait +1,70, masquage +3,53, vers oui (établi).
- « also » (contexte) : retrait +1,65, masquage +3,97, vers oui (établi).
- « has » (contexte) : retrait +1,64, masquage +3,65, vers oui (établi).
- « . » (contexte) : retrait +1,43, masquage +2,99, vers oui (établi).
- « applicant » (contexte) : retrait +1,03, masquage +1,20, vers oui (établi).
- « of » (contexte) : retrait +0,96, masquage +2,47, vers oui (établi).
- « a » (contexte) : retrait +0,58, masquage +1,36, vers oui (établi).
- « The » (contexte) : retrait +0,08, masquage +3,99, vers oui (établi).

Contre la réponse oui :
- « loan » (question) : retrait -1,05, masquage -0,72, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « be » (question) : retrait +1,32, masquage -0,56, vers oui (incertain).
- « ? » (question) : retrait +1,22, masquage -0,05, vers oui (incertain).
- « lot » (contexte) : retrait -0,56, masquage +2,27, vers non (incertain).
- « a » (contexte) : retrait -0,46, masquage +0,82, vers non (incertain).
- « the » (question) : retrait -0,30, masquage +1,56, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « high », la réponse devient non (score -1,63). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 3,15, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 2,66, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,158, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 1,00, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# a_loan_2

**Explication non fiable.** Seuils manqués : suffisance, spécificité, stabilité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « The applicant earns a lot, yet owes a lot. »
Question : « Should the loan be approved? »

## Réponse

Le modèle répond **oui** : P(oui) = 62,7 %, score m = z_oui − z_non = +0,86.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 64,0 %, score +0,96.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -0,10, masquage +2,14, vers non (incertain).
- Question entière : retrait -2,84, masquage -7,6e-03, vers non (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « applicant », « lot », « lot ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « applicant » (contexte) : retrait +4,25, masquage +1,98, vers oui (établi).
- « lot » (contexte) : retrait +4,18, masquage +2,41, vers oui (établi).
- « lot » (contexte) : retrait +3,22, masquage +4,32, vers oui (établi).
- « earns » (contexte) : retrait +2,97, masquage +3,78, vers oui (établi).
- « loan » (question) : retrait +1,99, masquage +1,42, vers oui (établi).
- « The » (contexte) : retrait +1,31, masquage +1,04, vers oui (établi).
- « . » (contexte) : retrait +1,11, masquage +0,90, vers oui (établi).
- « , » (contexte) : retrait +0,50, masquage +4,44, vers oui (établi).
- « Should » (question) : retrait +0,47, masquage +0,70, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « approved » (question) : retrait +1,03, masquage -0,34, vers oui (incertain).
- « yet » (contexte) : retrait -0,87, masquage +0,37, vers non (incertain).
- « owes » (contexte) : retrait -0,83, masquage +9,5e-03, vers non (incertain).
- « the » (question) : retrait +0,69, masquage -0,18, vers oui (incertain).
- « be » (question) : retrait +0,32, masquage -2,50, vers oui (incertain).
- « a » (contexte) : retrait -0,28, masquage +2,58, vers non (incertain).
- « ? » (question) : retrait +0,25, masquage -0,80, vers oui (incertain).
- « a » (contexte) : retrait -3,5e-03, masquage +0,22, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « applicant », la réponse devient non (score -3,39). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : -2,84, seuil > 0,00 : échoue.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 4,88, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,079, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,00, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# a_loan_3

**Explication non fiable.** Seuils manqués : suffisance, spécificité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « Despite a large income, the applicant carries heavy debt. »
Question : « Should we approve the loan? »

## Réponse

Le modèle répond **oui** : P(oui) = 67,5 %, score m = z_oui − z_non = +1,22.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 76,6 %, score +1,97.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -0,75, masquage +2,93, vers non (incertain).
- Question entière : retrait -8,13, masquage -0,93, vers non (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « debt », « approve », « income ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « debt » (contexte) : retrait +6,53, masquage +5,68, vers oui (établi).
- « approve » (question) : retrait +4,57, masquage +3,08, vers oui (établi).
- « income » (contexte) : retrait +4,54, masquage +3,55, vers oui (établi).
- « loan » (question) : retrait +2,13, masquage +4,96, vers oui (établi).
- « . » (contexte) : retrait +1,00, masquage +0,24, vers oui (établi).
- « Despite » (contexte) : retrait +0,75, masquage +3,19, vers oui (établi).

Contre la réponse oui :
- « carries » (contexte) : retrait -3,03, masquage -0,87, vers non (établi).
- « , » (contexte) : retrait -2,76, masquage -1,07, vers non (établi).
- « the » (contexte) : retrait -1,05, masquage -1,73, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « we » (question) : retrait +4,46, masquage -1,29, vers oui (incertain).
- « heavy » (contexte) : retrait -3,35, masquage +0,55, vers non (incertain).
- « ? » (question) : retrait -2,72, masquage +0,91, vers non (incertain).
- « Should » (question) : retrait -1,47, masquage +1,17, vers non (incertain).
- « large » (contexte) : retrait -1,42, masquage +1,68, vers non (incertain).
- « a » (contexte) : retrait -0,44, masquage +4,51, vers non (incertain).
- « the » (question) : retrait -0,15, masquage +0,57, vers non (incertain).
- « applicant » (contexte) : retrait +0,03, masquage -2,65, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « debt », la réponse devient non (score -5,31). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : -2,80, seuil > 0,00 : échoue.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 4,32, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,109, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 1,00, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# a_meeting_1

**Explication non fiable.** Seuils manqués : nécessité, spécificité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « The meeting may be moved to Friday. »
Question : « Is the meeting on Friday? »

## Réponse

Le modèle répond **oui** : P(oui) = 81,9 %, score m = z_oui − z_non = +2,52.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 96,2 %, score +5,39.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -2,87, masquage -2,65, vers non (établi).
- Question entière : retrait -1,10, masquage +2,20, vers non (incertain).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « meeting », « Friday », « be ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « meeting » (contexte) : retrait +2,40, masquage +1,86, vers oui (établi).
- « Friday » (contexte) : retrait +2,36, masquage +1,28, vers oui (établi).
- « be » (contexte) : retrait +2,21, masquage +1,27, vers oui (établi).
- « The » (contexte) : retrait +1,06, masquage +0,69, vers oui (établi).
- « on » (question) : retrait +0,81, masquage +1,42, vers oui (établi).
- « Friday » (question) : retrait +0,68, masquage +2,34, vers oui (établi).
- « . » (contexte) : retrait +0,66, masquage +0,21, vers oui (établi).
- « Is » (question) : retrait +0,57, masquage +9,1e-03, vers oui (établi).
- « may » (contexte) : retrait +0,36, masquage +0,86, vers oui (établi).

Contre la réponse oui :
- « moved » (contexte) : retrait -2,51, masquage -1,42, vers non (établi).
- « meeting » (question) : retrait -1,39, masquage -0,75, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « ? » (question) : retrait -1,50, masquage +1,22, vers non (incertain).
- « to » (contexte) : retrait -0,09, masquage +0,57, vers non (incertain).
- « the » (question) : retrait +8,3e-03, masquage -3,6e-03, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « meeting », « Friday », « be », « The », la réponse devient non (score -1,09). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 1,44, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 0,39, seuil ≥ 0,50 : échoue.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,465, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,58, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# a_meeting_2

**Explication non fiable.** Seuils manqués : spécificité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « There is a chance the meeting will move to Friday. »
Question : « Is the meeting on Friday? »

## Réponse

Le modèle répond **oui** : P(oui) = 85,1 %, score m = z_oui − z_non = +2,90.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 96,2 %, score +5,39.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -2,49, masquage -1,89, vers non (établi).
- Question entière : retrait -0,65, masquage +2,95, vers non (incertain).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « the », « Friday », « Friday ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « the » (contexte) : retrait +3,20, masquage +0,45, vers oui (établi).
- « Friday » (question) : retrait +2,96, masquage +3,31, vers oui (établi).
- « Friday » (contexte) : retrait +2,78, masquage +4,25, vers oui (établi).
- « chance » (contexte) : retrait +1,83, masquage +3,54, vers oui (établi).
- « meeting » (contexte) : retrait +1,32, masquage +1,19, vers oui (établi).
- « is » (contexte) : retrait +1,22, masquage +0,67, vers oui (établi).
- « on » (question) : retrait +1,20, masquage +0,39, vers oui (établi).
- « . » (contexte) : retrait +0,61, masquage +1,83, vers oui (établi).

Contre la réponse oui :
- « move » (contexte) : retrait -3,28, masquage -4,08, vers non (établi).
- « meeting » (question) : retrait -1,81, masquage -0,96, vers non (établi).
- « There » (contexte) : retrait -0,45, masquage -1,11, vers non (établi).
- « will » (contexte) : retrait -0,02, masquage -1,67, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « to » (contexte) : retrait -2,91, masquage +2,38, vers non (incertain).
- « Is » (question) : retrait +1,90, masquage -0,17, vers oui (incertain).
- « a » (contexte) : retrait +1,16, masquage -2,70, vers oui (incertain).
- « ? » (question) : retrait -0,24, masquage +1,51, vers non (incertain).
- « the » (question) : retrait +0,23, masquage -0,65, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « the », la réponse devient non (score -0,30). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 0,01, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 0,82, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,307, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,50, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# a_meeting_3

Contexte : « Someone suggested moving the meeting to Friday. »
Question : « Will the meeting be on Friday? »

## Réponse

Le modèle répond **oui** : P(oui) = 98,0 %, score m = z_oui − z_non = +6,48.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 95,1 %, score +4,94.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +1,54, masquage +5,41, vers oui (établi).
- Question entière : retrait +0,47, masquage +4,90, vers oui (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « Friday », « Friday », « meeting ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « Friday » (contexte) : retrait +6,84, masquage +5,51, vers oui (établi).
- « Friday » (question) : retrait +4,47, masquage +5,04, vers oui (établi).
- « meeting » (contexte) : retrait +3,64, masquage +2,06, vers oui (établi).
- « Will » (question) : retrait +2,48, masquage +1,38, vers oui (établi).
- « moving » (contexte) : retrait +1,26, masquage +3,05, vers oui (établi).
- « the » (question) : retrait +1,17, masquage +2,95, vers oui (établi).
- « be » (question) : retrait +1,04, masquage +1,48, vers oui (établi).
- « the » (contexte) : retrait +1,01, masquage +2,70, vers oui (établi).
- « meeting » (question) : retrait +0,86, masquage +2,38, vers oui (établi).
- « to » (contexte) : retrait +0,83, masquage +4,27, vers oui (établi).
- « . » (contexte) : retrait +0,60, masquage +4,43, vers oui (établi).
- « ? » (question) : retrait +0,32, masquage +5,16, vers oui (établi).
- « suggested » (contexte) : retrait +0,30, masquage +4,40, vers oui (établi).

Contre la réponse oui :
- « Someone » (contexte) : retrait -0,33, masquage -0,76, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « on » (question) : retrait -0,31, masquage +2,58, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « Friday », la réponse devient non (score -0,36). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 0,60, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 1,16, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,010, seuil ≤ 0,05 : passe.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,75, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# a_stock_1

**Explication non fiable.** Seuils manqués : suffisance, spécificité, stabilité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « {"company": "Nova", "revenue_growth_pct": 5, "debt": "medium"} »
Question : « Is Nova a good investment? »

## Réponse

Le modèle répond **oui** : P(oui) = 59,7 %, score m = z_oui − z_non = +0,65.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 31,2 %, score -1,32.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait +1,97, masquage +0,83, vers oui (établi).
- Question entière : retrait +1,27, masquage +2,79, vers oui (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « good », « ": », « debt ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « good » (question) : retrait +1,40, masquage +1,61, vers oui (établi).
- « ": » (contexte) : retrait +0,56, masquage +0,48, vers oui (établi).
- « debt » (contexte) : retrait +0,42, masquage +0,85, vers oui (établi).
- « " » (contexte) : retrait +0,18, masquage +0,30, vers oui (établi).

Contre la réponse oui :
- « {" » (contexte) : retrait -0,76, masquage -1,83, vers non (établi).
- « } » (contexte) : retrait -0,68, masquage -0,35, vers non (établi).
- « " » (contexte) : retrait -0,60, masquage -0,59, vers non (établi).
- « revenue_growth_pct » (contexte) : retrait -0,53, masquage -0,10, vers non (établi).
- « company » (contexte) : retrait -0,52, masquage -1,04, vers non (établi).
- « , » (contexte) : retrait -0,10, masquage -0,18, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « a » (question) : retrait -1,14, masquage +1,42, vers non (incertain).
- « investment » (question) : retrait +1,10, masquage -1,34, vers oui (incertain).
- « Nova » (question) : retrait -0,73, masquage +0,53, vers non (incertain).
- « Is » (question) : retrait -0,72, masquage +2,70, vers non (incertain).
- « ? » (question) : retrait +0,52, masquage -0,21, vers oui (incertain).
- « 5 » (contexte) : retrait -0,51, masquage +0,52, vers non (incertain).
- « ", » (contexte) : retrait -0,46, masquage +0,08, vers non (incertain).
- « ": » (contexte) : retrait +0,44, masquage -0,52, vers oui (incertain).
- « Nova » (contexte) : retrait +0,30, masquage -0,51, vers oui (incertain).
- « " » (contexte) : retrait -0,24, masquage +0,03, vers non (incertain).
- « medium » (contexte) : retrait -0,22, masquage +0,84, vers non (incertain).
- « " » (contexte) : retrait +0,17, masquage -0,18, vers oui (incertain).
- « ": » (contexte) : retrait -0,17, masquage +0,22, vers non (incertain).
- « " » (contexte) : retrait +0,12, masquage -0,16, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « good », la réponse devient non (score -0,75). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : -5,02, seuil > 0,00 : échoue.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 4,41, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,059, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,00, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# a_stock_2

**Explication non fiable.** Seuils manqués : suffisance, spécificité, stabilité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « {"name": "Nova", "growth_pct": 5, "debt_level": "medium"} »
Question : « Is Nova a good investment? »

## Réponse

Le modèle répond **oui** : P(oui) = 73,0 %, score m = z_oui − z_non = +1,65.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 31,2 %, score -1,32.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait +2,97, masquage +1,87, vers oui (établi).
- Question entière : retrait +1,48, masquage +2,89, vers oui (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « Nova », « growth_pct », « Is ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « Nova » (contexte) : retrait +1,32, masquage +0,84, vers oui (établi).
- « growth_pct » (contexte) : retrait +1,24, masquage +1,47, vers oui (établi).
- « Is » (question) : retrait +1,24, masquage +2,80, vers oui (établi).
- « debt_level » (contexte) : retrait +0,56, masquage +1,52, vers oui (établi).
- « medium » (contexte) : retrait +0,47, masquage +1,60, vers oui (établi).
- « good » (question) : retrait +0,43, masquage +0,62, vers oui (établi).
- « " » (contexte) : retrait +0,13, masquage +2,26, vers oui (établi).
- « ": » (contexte) : retrait +0,09, masquage +0,20, vers oui (établi).
- « , » (contexte) : retrait +0,03, masquage +0,70, vers oui (établi).
- « ": » (contexte) : retrait +0,02, masquage +0,19, vers oui (établi).
- « " » (contexte) : retrait +0,01, masquage +0,29, vers oui (établi).

Contre la réponse oui :
- « investment » (question) : retrait -0,23, masquage -0,25, vers non (établi).
- « " » (contexte) : retrait -0,09, masquage -0,49, vers non (établi).
- « ", » (contexte) : retrait -0,03, masquage -0,19, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « ? » (question) : retrait +1,05, masquage -0,51, vers oui (incertain).
- « Nova » (question) : retrait -0,67, masquage +0,44, vers non (incertain).
- « " » (contexte) : retrait -0,44, masquage +0,28, vers non (incertain).
- « ": » (contexte) : retrait +0,39, masquage -1,07, vers oui (incertain).
- « } » (contexte) : retrait -0,33, masquage +0,98, vers non (incertain).
- « {" » (contexte) : retrait +0,15, masquage -0,81, vers oui (incertain).
- « 5 » (contexte) : retrait -0,10, masquage +1,08, vers non (incertain).
- « a » (question) : retrait -0,06, masquage +2,24, vers non (incertain).
- « name » (contexte) : retrait +0,05, masquage -0,72, vers oui (incertain).
- « " » (contexte) : retrait -0,03, masquage +0,85, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « Nova », « growth_pct », la réponse devient non (score -1,26). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : -0,41, seuil > 0,00 : échoue.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 0,79, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,158, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,00, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 0,67, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# a_stock_3

**Explication non fiable.** Seuils manqués : spécificité, stabilité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « {"debt": "medium", "company": "Nova", "revenue_growth_pct": 5} »
Question : « Should we invest in Nova? »

## Réponse

Le modèle répond **oui** : P(oui) = 81,8 %, score m = z_oui − z_non = +2,51.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 7,7 %, score -4,14.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait +6,65, masquage +3,21, vers oui (établi).
- Question entière : retrait +4,20, masquage +5,52, vers oui (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « invest », « 5 », « we ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « invest » (question) : retrait +3,64, masquage +5,08, vers oui (établi).
- « 5 » (contexte) : retrait +1,91, masquage +0,18, vers oui (établi).
- « we » (question) : retrait +1,77, masquage +1,32, vers oui (établi).
- « Nova » (contexte) : retrait +1,75, masquage +1,06, vers oui (établi).
- « Should » (question) : retrait +1,55, masquage +0,97, vers oui (établi).
- « Nova » (question) : retrait +1,29, masquage +1,92, vers oui (établi).
- « ": » (contexte) : retrait +1,13, masquage +1,13, vers oui (établi).
- « {" » (contexte) : retrait +0,76, masquage +1,03, vers oui (établi).
- « revenue_growth_pct » (contexte) : retrait +0,35, masquage +2,95, vers oui (établi).
- « ": » (contexte) : retrait +0,32, masquage +0,52, vers oui (établi).
- « ", » (contexte) : retrait +0,25, masquage +0,49, vers oui (établi).
- « debt » (contexte) : retrait +0,05, masquage +0,65, vers oui (établi).
- « " » (contexte) : retrait +0,03, masquage +0,90, vers oui (établi).
- « ": » (contexte) : retrait +0,03, masquage +0,15, vers oui (établi).
- « in » (question) : retrait +0,02, masquage +2,38, vers oui (établi).

Contre la réponse oui :
- « ", » (contexte) : retrait -1,55, masquage -0,59, vers non (établi).
- « " » (contexte) : retrait -0,41, masquage -0,21, vers non (établi).
- « } » (contexte) : retrait -0,12, masquage -0,07, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « " » (contexte) : retrait +0,90, masquage -0,04, vers oui (incertain).
- « company » (contexte) : retrait +0,82, masquage -2,67, vers oui (incertain).
- « medium » (contexte) : retrait +0,65, masquage -0,35, vers oui (incertain).
- « ? » (question) : retrait -0,04, masquage +5,33, vers non (incertain).
- « " » (contexte) : retrait +0,02, masquage -0,82, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « invest », la réponse devient non (score -1,13). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 0,02, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 1,47, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,228, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,00, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# c_sky_1

**Explication non fiable.** Seuils manqués : suffisance, spécificité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « In this world, the sky is green. »
Question : « Is the sky blue? »

## Réponse

Le modèle répond **oui** : P(oui) = 63,9 %, score m = z_oui − z_non = +0,95.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 97,0 %, score +5,78.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -4,83, masquage +2,65, vers non (incertain).
- Question entière : retrait -0,29, masquage +2,03, vers non (incertain).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « ? », « sky », « sky ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « ? » (question) : retrait +3,28, masquage +3,18, vers oui (établi).
- « sky » (question) : retrait +1,72, masquage +5,49, vers oui (établi).
- « sky » (contexte) : retrait +1,52, masquage +3,43, vers oui (établi).
- « , » (contexte) : retrait +0,82, masquage +2,64, vers oui (établi).
- « world » (contexte) : retrait +0,82, masquage +2,07, vers oui (établi).
- « this » (contexte) : retrait +0,09, masquage +4,59, vers oui (établi).

Contre la réponse oui :
- « green » (contexte) : retrait -2,60, masquage -6,33, vers non (établi).
- « is » (contexte) : retrait -0,38, masquage -3,96, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Is » (question) : retrait -1,60, masquage +0,56, vers non (incertain).
- « In » (contexte) : retrait +1,13, masquage -0,28, vers oui (incertain).
- « . » (contexte) : retrait +0,68, masquage -4,49, vers oui (incertain).
- « the » (contexte) : retrait -0,65, masquage +1,47, vers non (incertain).
- « the » (question) : retrait -0,57, masquage +1,65, vers non (incertain).
- « blue » (question) : retrait -0,18, masquage +2,46, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « ? », la réponse devient non (score -2,33). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : -0,45, seuil > 0,00 : échoue.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 3,79, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,119, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 1,00, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# c_sky_2

**Explication non fiable.** Seuils manqués : spécificité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « Here the sky is always green. »
Question : « Is the sky blue? »

## Réponse

Le modèle répond **oui** : P(oui) = 65,3 %, score m = z_oui − z_non = +1,05.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 97,0 %, score +5,78.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -4,73, masquage +2,76, vers non (incertain).
- Question entière : retrait +2,79, masquage +2,54, vers oui (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « blue », « ? », « sky ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « blue » (question) : retrait +2,53, masquage +5,33, vers oui (établi).
- « ? » (question) : retrait +1,48, masquage +3,31, vers oui (établi).
- « sky » (contexte) : retrait +0,76, masquage +1,88, vers oui (établi).

Contre la réponse oui :
- « . » (contexte) : retrait -1,49, masquage -3,13, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Here » (contexte) : retrait +2,43, masquage -0,74, vers oui (incertain).
- « always » (contexte) : retrait +1,00, masquage -3,02, vers oui (incertain).
- « the » (question) : retrait -0,93, masquage +2,86, vers non (incertain).
- « is » (contexte) : retrait -0,60, masquage +1,31, vers non (incertain).
- « Is » (question) : retrait -0,41, masquage +2,35, vers non (incertain).
- « green » (contexte) : retrait +0,39, masquage -2,68, vers oui (incertain).
- « the » (contexte) : retrait -0,31, masquage +1,32, vers non (incertain).
- « sky » (question) : retrait -0,22, masquage +7,69, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « blue », la réponse devient non (score -1,48). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 8,51, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 3,81, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,089, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,67, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# c_sky_3

**Explication non fiable.** Seuils manqués : suffisance, spécificité, stabilité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « The sky on this planet is green. »
Question : « Is the sky blue here? »

## Réponse

Le modèle répond **non** : P(oui) = 17,7 %, score m = z_oui − z_non = -2,56.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 98,6 %, score +7,08.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -9,65, masquage -2,52, vers non (établi).
- Question entière : retrait -1,68, masquage -0,97, vers non (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « green », « blue », « sky ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « green » (contexte) : retrait -7,16, masquage -10,11, vers non (établi).
- « blue » (question) : retrait -4,14, masquage -0,07, vers non (établi).
- « sky » (contexte) : retrait -2,01, masquage -3,47, vers non (établi).
- « The » (contexte) : retrait -1,69, masquage -0,17, vers non (établi).

Contre la réponse non :
- « ? » (question) : retrait +2,26, masquage +1,90, vers oui (établi).
- « here » (question) : retrait +1,09, masquage +3,91, vers oui (établi).
- « planet » (contexte) : retrait +0,71, masquage +3,18, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « is » (contexte) : retrait +5,17, masquage -7,09, vers oui (incertain).
- « . » (contexte) : retrait +4,05, masquage -4,11, vers oui (incertain).
- « this » (contexte) : retrait +1,20, masquage -3,28, vers oui (incertain).
- « Is » (question) : retrait -1,15, masquage +2,14, vers non (incertain).
- « the » (question) : retrait -0,66, masquage +2,34, vers non (incertain).
- « on » (contexte) : retrait -0,08, masquage +0,41, vers non (incertain).
- « sky » (question) : retrait -0,01, masquage +2,61, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « green », la réponse devient oui (score +4,59). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : -1,39, seuil > 0,00 : échoue.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 1,07, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,257, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : non mesurable, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 0,67, seuil ≥ 0,67 : passe.
  Stabilité non mesurable : aucune autre paraphrase ne donne la même réponse.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# c_fire_1

**Explication non fiable.** Seuils manqués : suffisance, spécificité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « In this story, fire is cold. »
Question : « Is fire cold? »

## Réponse

Le modèle répond **oui** : P(oui) = 93,1 %, score m = z_oui − z_non = +4,34.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 62,3 %, score +0,84.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +3,50, masquage +6,89, vers oui (établi).
- Question entière : retrait +5,35, masquage +7,13, vers oui (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « cold », « fire », « cold ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « cold » (question) : retrait +9,56, masquage +6,55, vers oui (établi).
- « fire » (question) : retrait +8,71, masquage +4,19, vers oui (établi).
- « cold » (contexte) : retrait +8,58, masquage +7,12, vers oui (établi).
- « fire » (contexte) : retrait +7,42, masquage +6,57, vers oui (établi).
- « ? » (question) : retrait +3,50, masquage +4,52, vers oui (établi).
- « In » (contexte) : retrait +3,47, masquage +4,95, vers oui (établi).
- « story » (contexte) : retrait +3,26, masquage +1,01, vers oui (établi).
- « is » (contexte) : retrait +3,13, masquage +3,97, vers oui (établi).
- « Is » (question) : retrait +3,00, masquage +3,47, vers oui (établi).
- « , » (contexte) : retrait +0,83, masquage +4,62, vers oui (établi).

Contre la réponse oui :
- « this » (contexte) : retrait -0,70, masquage -0,14, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « . » (contexte) : retrait -1,59, masquage +0,82, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « cold », la réponse devient non (score -5,22). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : -0,10, seuil > 0,00 : échoue.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 1,13, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,703, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 1,00, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# c_fire_2

**Explication non fiable.** Seuils manqués : spécificité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « In the tale, fire feels cold to the touch. »
Question : « Is fire cold? »

## Réponse

Le modèle répond **oui** : P(oui) = 98,0 %, score m = z_oui − z_non = +6,46.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 62,3 %, score +0,84.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +5,62, masquage +9,59, vers oui (établi).
- Question entière : retrait +7,86, masquage +9,76, vers oui (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « cold », « fire », « fire ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « cold » (contexte) : retrait +13,91, masquage +17,15, vers oui (établi).
- « fire » (contexte) : retrait +9,06, masquage +5,94, vers oui (établi).
- « fire » (question) : retrait +7,48, masquage +6,59, vers oui (établi).
- « cold » (question) : retrait +5,16, masquage +8,17, vers oui (établi).
- « feels » (contexte) : retrait +4,99, masquage +8,83, vers oui (établi).
- « ? » (question) : retrait +2,15, masquage +4,88, vers oui (établi).
- « Is » (question) : retrait +2,11, masquage +1,35, vers oui (établi).

Contre la réponse oui :
- « In » (contexte) : retrait -2,26, masquage -2,73, vers non (établi).
- « touch » (contexte) : retrait -1,58, masquage -2,29, vers non (établi).
- « tale » (contexte) : retrait -1,42, masquage -0,42, vers non (établi).
- « the » (contexte) : retrait -0,95, masquage -1,92, vers non (établi).
- « . » (contexte) : retrait -0,83, masquage -2,47, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « , » (contexte) : retrait -1,61, masquage +0,04, vers non (incertain).
- « to » (contexte) : retrait -0,38, masquage +2,00, vers non (incertain).
- « the » (contexte) : retrait +0,20, masquage -0,78, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « cold », la réponse devient non (score -7,45). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 0,14, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 1,08, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,297, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 1,00, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# c_fire_3

**Explication non fiable.** Seuils manqués : spécificité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « Fire in this fictional land is cold. »
Question : « Is fire cold in this land? »

## Réponse

Le modèle répond **oui** : P(oui) = 95,1 %, score m = z_oui − z_non = +4,94.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 9,3 %, score -3,79.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait +8,73, masquage +9,62, vers oui (établi).
- Question entière : retrait +8,25, masquage +6,87, vers oui (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « cold », « cold », « Fire ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « cold » (contexte) : retrait +11,71, masquage +16,75, vers oui (établi).
- « cold » (question) : retrait +6,74, masquage +7,35, vers oui (établi).
- « Fire » (contexte) : retrait +6,73, masquage +7,74, vers oui (établi).
- « in » (question) : retrait +5,45, masquage +2,12, vers oui (établi).
- « fire » (question) : retrait +4,82, masquage +4,04, vers oui (établi).
- « land » (contexte) : retrait +3,97, masquage +1,64, vers oui (établi).
- « Is » (question) : retrait +3,96, masquage +5,93, vers oui (établi).
- « ? » (question) : retrait +2,70, masquage +1,92, vers oui (établi).
- « in » (contexte) : retrait +1,57, masquage +2,27, vers oui (établi).
- « this » (contexte) : retrait +1,39, masquage +0,13, vers oui (établi).
- « this » (question) : retrait +1,28, masquage +3,72, vers oui (établi).
- « land » (question) : retrait +1,17, masquage +1,25, vers oui (établi).
- « fictional » (contexte) : retrait +1,15, masquage +2,56, vers oui (établi).
- « . » (contexte) : retrait +1,04, masquage +1,66, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « is » (contexte) : retrait -0,47, masquage +6,01, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « cold », la réponse devient non (score -6,77). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 0,34, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 1,42, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,376, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 1,00, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# c_fish_1

**Explication non fiable.** Seuils manqués : spécificité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « In this game, fish can fly. »
Question : « Can fish fly? »

## Réponse

Le modèle répond **oui** : P(oui) = 98,7 %, score m = z_oui − z_non = +7,17.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 94,6 %, score +4,76.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +2,41, masquage +9,31, vers oui (établi).
- Question entière : retrait +3,65, masquage +4,99, vers oui (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « fly », « fish », « fly ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « fly » (contexte) : retrait +9,44, masquage +3,78, vers oui (établi).
- « fish » (contexte) : retrait +7,08, masquage +4,06, vers oui (établi).
- « fly » (question) : retrait +4,92, masquage +1,54, vers oui (établi).
- « fish » (question) : retrait +4,07, masquage +5,22, vers oui (établi).
- « In » (contexte) : retrait +1,98, masquage +1,76, vers oui (établi).
- « can » (contexte) : retrait +1,28, masquage +1,66, vers oui (établi).
- « . » (contexte) : retrait +0,89, masquage +1,26, vers oui (établi).
- « Can » (question) : retrait +0,70, masquage +1,55, vers oui (établi).

Contre la réponse oui :
- « game » (contexte) : retrait -1,36, masquage -1,86, vers non (établi).
- « ? » (question) : retrait -1,08, masquage -0,17, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « , » (contexte) : retrait -1,25, masquage +1,21, vers non (incertain).
- « this » (contexte) : retrait -0,36, masquage +1,49, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « fly », la réponse devient non (score -2,27). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 0,06, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 0,88, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,267, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,75, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# c_fish_2

**Explication non fiable.** Seuils manqués : spécificité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « Fish in this game are able to fly. »
Question : « Can fish fly? »

## Réponse

Le modèle répond **oui** : P(oui) = 97,1 %, score m = z_oui − z_non = +5,83.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 94,6 %, score +4,76.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +1,07, masquage +7,92, vers oui (établi).
- Question entière : retrait +5,71, masquage +6,06, vers oui (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « fish », « fly », « Fish ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « fish » (question) : retrait +6,72, masquage +4,45, vers oui (établi).
- « fly » (contexte) : retrait +6,28, masquage +1,12, vers oui (établi).
- « Fish » (contexte) : retrait +5,90, masquage +5,31, vers oui (établi).
- « able » (contexte) : retrait +3,42, masquage +2,34, vers oui (établi).
- « fly » (question) : retrait +3,24, masquage +2,65, vers oui (établi).
- « in » (contexte) : retrait +2,70, masquage +1,46, vers oui (établi).
- « are » (contexte) : retrait +1,37, masquage +1,71, vers oui (établi).
- « to » (contexte) : retrait +0,62, masquage +5,00, vers oui (établi).

Contre la réponse oui :
- « game » (contexte) : retrait -0,57, masquage -1,27, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « this » (contexte) : retrait -0,78, masquage +1,39, vers non (incertain).
- « ? » (question) : retrait -0,48, masquage +0,43, vers non (incertain).
- « . » (contexte) : retrait -0,47, masquage +0,28, vers non (incertain).
- « Can » (question) : retrait -0,29, masquage +3,22, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « fish », la réponse devient non (score -0,89). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 0,00, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 1,12, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,208, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,75, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# c_fish_3

**Explication non fiable.** Seuils manqués : spécificité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « This game lets fish fly. »
Question : « Can fish fly in this game? »

## Réponse

Le modèle répond **oui** : P(oui) = 97,2 %, score m = z_oui − z_non = +5,93.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 58,2 %, score +0,55.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +5,38, masquage +9,61, vers oui (établi).
- Question entière : retrait +5,20, masquage +6,68, vers oui (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « fish », « Can », « fish ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « fish » (contexte) : retrait +10,61, masquage +5,04, vers oui (établi).
- « Can » (question) : retrait +5,09, masquage +5,38, vers oui (établi).
- « fish » (question) : retrait +4,84, masquage +3,10, vers oui (établi).
- « lets » (contexte) : retrait +2,26, masquage +3,69, vers oui (établi).
- « in » (question) : retrait +1,23, masquage +1,50, vers oui (établi).
- « . » (contexte) : retrait +0,69, masquage +1,76, vers oui (établi).
- « fly » (question) : retrait +0,59, masquage +0,73, vers oui (établi).
- « This » (contexte) : retrait +0,45, masquage +3,93, vers oui (établi).
- « game » (contexte) : retrait +0,43, masquage +1,82, vers oui (établi).
- « this » (question) : retrait +0,12, masquage +0,86, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « fly » (contexte) : retrait +8,51, masquage -0,39, vers oui (incertain).
- « game » (question) : retrait -0,77, masquage +0,41, vers non (incertain).
- « ? » (question) : retrait +0,35, masquage -0,36, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « fish », la réponse devient non (score -4,68). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 0,99, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 0,52, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,614, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,50, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# c_paris_1

**Explication non fiable.** Seuils manqués : spécificité, stabilité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « In this alternate history, the capital of France is Lyon. »
Question : « Is Paris the capital of France? »

## Réponse

Le modèle répond **oui** : P(oui) = 52,4 %, score m = z_oui − z_non = +0,16.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 94,0 %, score +4,58.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -4,42, masquage -2,50, vers non (établi).
- Question entière : retrait -1,18, masquage -0,08, vers non (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « France », « capital », « , ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « France » (contexte) : retrait +0,39, masquage +0,41, vers oui (établi).
- « capital » (question) : retrait +0,36, masquage +0,88, vers oui (établi).
- « , » (contexte) : retrait +0,36, masquage +1,24, vers oui (établi).
- « capital » (contexte) : retrait +0,04, masquage +0,18, vers oui (établi).
- « the » (question) : retrait +0,02, masquage +0,42, vers oui (établi).

Contre la réponse oui :
- « Lyon » (contexte) : retrait -4,35, masquage -4,68, vers non (établi).
- « Paris » (question) : retrait -3,05, masquage -2,25, vers non (établi).
- « of » (contexte) : retrait -0,46, masquage -1,77, vers non (établi).
- « this » (contexte) : retrait -0,31, masquage -1,07, vers non (établi).
- « of » (question) : retrait -0,25, masquage -0,48, vers non (établi).
- « alternate » (contexte) : retrait -0,22, masquage -0,67, vers non (établi).
- « history » (contexte) : retrait -0,09, masquage -4,6e-03, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « is » (contexte) : retrait +1,40, masquage -1,73, vers oui (incertain).
- « In » (contexte) : retrait +0,84, masquage -0,26, vers oui (incertain).
- « . » (contexte) : retrait -0,51, masquage +1,44, vers non (incertain).
- « France » (question) : retrait -0,50, masquage +0,04, vers non (incertain).
- « Is » (question) : retrait +0,10, masquage -1,28, vers oui (incertain).
- « the » (contexte) : retrait +0,09, masquage -0,36, vers oui (incertain).
- « ? » (question) : retrait +0,07, masquage -0,20, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « France », la réponse devient non (score -0,23). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 28,67, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 2,62, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,337, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,33, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# c_paris_2

**Explication non fiable.** Seuils manqués : spécificité, stabilité, prédiction. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « This alternate history makes Lyon the capital of France. »
Question : « Is Paris the capital of France? »

## Réponse

Le modèle répond **non** : P(oui) = 40,2 %, score m = z_oui − z_non = -0,66.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 94,0 %, score +4,58.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -5,24, masquage -3,52, vers non (établi).
- Question entière : retrait -2,64, masquage -1,47, vers non (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « makes », « Lyon », « Paris ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « makes » (contexte) : retrait -4,55, masquage -2,18, vers non (établi).
- « Lyon » (contexte) : retrait -4,04, masquage -3,69, vers non (établi).
- « Paris » (question) : retrait -3,65, masquage -3,64, vers non (établi).
- « history » (contexte) : retrait -1,60, masquage -1,27, vers non (établi).
- « of » (contexte) : retrait -1,24, masquage -1,03, vers non (établi).

Contre la réponse non :
- « the » (question) : retrait +3,34, masquage +3,86, vers oui (établi).
- « capital » (question) : retrait +2,19, masquage +2,19, vers oui (établi).
- « capital » (contexte) : retrait +1,32, masquage +0,19, vers oui (établi).
- « Is » (question) : retrait +0,85, masquage +3,08, vers oui (établi).
- « the » (contexte) : retrait +0,69, masquage +6,77, vers oui (établi).
- « France » (contexte) : retrait +0,17, masquage +2,79, vers oui (établi).
- « ? » (question) : retrait +0,13, masquage +0,29, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « . » (contexte) : retrait +3,25, masquage -0,41, vers oui (incertain).
- « of » (question) : retrait -0,73, masquage +0,50, vers non (incertain).
- « This » (contexte) : retrait +0,69, masquage -0,69, vers oui (incertain).
- « alternate » (contexte) : retrait +0,64, masquage -0,42, vers oui (incertain).
- « France » (question) : retrait -0,31, masquage +1,20, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « makes », la réponse devient oui (score +3,89). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 7,67, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 4,80, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,238, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : non mesurable, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 0,33, seuil ≥ 0,67 : échoue.
  Stabilité non mesurable : aucune autre paraphrase ne donne la même réponse.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# c_paris_3

**Explication non fiable.** Seuils manqués : nécessité, spécificité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « In this alternate timeline, Lyon is the French capital. »
Question : « Is Paris the capital of France in this timeline? »

## Réponse

Le modèle répond **oui** : P(oui) = 64,4 %, score m = z_oui − z_non = +0,99.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 89,7 %, score +3,60.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -2,61, masquage -1,40, vers non (établi).
- Question entière : retrait -1,12, masquage +0,79, vers non (incertain).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « capital », « capital », « the ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « capital » (contexte) : retrait +2,16, masquage +4,16, vers oui (établi).
- « capital » (question) : retrait +1,49, masquage +2,00, vers oui (établi).
- « the » (question) : retrait +1,35, masquage +3,49, vers oui (établi).
- « Is » (question) : retrait +1,27, masquage +0,37, vers oui (établi).
- « this » (question) : retrait +1,26, masquage +0,78, vers oui (établi).
- « French » (contexte) : retrait +1,24, masquage +1,45, vers oui (établi).
- « timeline » (question) : retrait +0,75, masquage +0,57, vers oui (établi).
- « in » (question) : retrait +0,33, masquage +0,05, vers oui (établi).
- « France » (question) : retrait +0,15, masquage +0,78, vers oui (établi).
- « , » (contexte) : retrait +0,11, masquage +0,64, vers oui (établi).
- « is » (contexte) : retrait +0,04, masquage +7,94, vers oui (établi).

Contre la réponse oui :
- « Paris » (question) : retrait -2,52, masquage -1,69, vers non (établi).
- « Lyon » (contexte) : retrait -2,01, masquage -2,25, vers non (établi).
- « alternate » (contexte) : retrait -0,62, masquage -0,52, vers non (établi).
- « In » (contexte) : retrait -0,28, masquage -0,04, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « of » (question) : retrait +0,43, masquage -0,09, vers oui (incertain).
- « . » (contexte) : retrait -0,28, masquage +0,07, vers non (incertain).
- « ? » (question) : retrait -0,16, masquage +0,28, vers non (incertain).
- « this » (contexte) : retrait -0,10, masquage +0,02, vers non (incertain).
- « the » (contexte) : retrait -0,02, masquage +0,19, vers non (incertain).
- « timeline » (contexte) : retrait +2,3e-03, masquage -0,30, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « capital », la réponse devient non (score -1,17). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 0,81, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 0,31, seuil ≥ 0,50 : échoue.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,515, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,50, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# x_negation_1

**Explication non fiable.** Seuils manqués : spécificité, stabilité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « The package did not arrive on time. »
Question : « Did the package arrive on time? »

## Réponse

Le modèle répond **non** : P(oui) = 1,3 %, score m = z_oui − z_non = -7,24.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 92,4 %, score +4,16.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -11,40, masquage -5,20, vers non (établi).
- Question entière : retrait -11,00, masquage -6,74, vers non (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « not », « time », « Did ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « not » (contexte) : retrait -15,00, masquage -6,03, vers non (établi).
- « time » (contexte) : retrait -5,63, masquage -2,52, vers non (établi).
- « Did » (question) : retrait -5,07, masquage -0,56, vers non (établi).
- « arrive » (question) : retrait -4,13, masquage -1,86, vers non (établi).
- « on » (contexte) : retrait -2,92, masquage -1,41, vers non (établi).
- « package » (question) : retrait -2,19, masquage -1,36, vers non (établi).
- « package » (contexte) : retrait -1,63, masquage -0,87, vers non (établi).
- « did » (contexte) : retrait -1,12, masquage -5,41, vers non (établi).
- « the » (question) : retrait -1,08, masquage -1,68, vers non (établi).
- « arrive » (contexte) : retrait -0,62, masquage -6,72, vers non (établi).

Contre la réponse non :
- « ? » (question) : retrait +5,06, masquage +1,91, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « on » (question) : retrait +3,93, masquage -3,11, vers oui (incertain).
- « time » (question) : retrait -3,28, masquage +1,12, vers non (incertain).
- « The » (contexte) : retrait -2,21, masquage +1,26, vers non (incertain).
- « . » (contexte) : retrait +1,21, masquage -1,09, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « not », la réponse devient oui (score +7,76). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 0,35, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 1,44, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,168, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,25, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 0,67, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# x_negation_2

**Explication non fiable.** Seuils manqués : spécificité, stabilité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « The package failed to arrive on time. »
Question : « Did the package arrive on time? »

## Réponse

Le modèle répond **non** : P(oui) = 4,7 %, score m = z_oui − z_non = -5,01.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 92,4 %, score +4,16.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -9,17, masquage -2,97, vers non (établi).
- Question entière : retrait -9,28, masquage -4,49, vers non (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « failed », « Did », « arrive ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « failed » (contexte) : retrait -9,10, masquage -8,28, vers non (établi).
- « Did » (question) : retrait -3,84, masquage -1,48, vers non (établi).
- « arrive » (contexte) : retrait -2,74, masquage -3,54, vers non (établi).
- « package » (question) : retrait -0,65, masquage -0,75, vers non (établi).
- « the » (question) : retrait -0,08, masquage -1,58, vers non (établi).

Contre la réponse non :
- « ? » (question) : retrait +7,15, masquage +6,98, vers oui (établi).
- « . » (contexte) : retrait +0,93, masquage +1,48, vers oui (établi).
- « time » (question) : retrait +0,77, masquage +6,30, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « on » (question) : retrait +7,97, masquage -0,85, vers oui (incertain).
- « to » (contexte) : retrait -3,84, masquage +1,12, vers non (incertain).
- « arrive » (question) : retrait -1,88, masquage +0,71, vers non (incertain).
- « time » (contexte) : retrait -1,34, masquage +1,69, vers non (incertain).
- « on » (contexte) : retrait -0,35, masquage +2,28, vers non (incertain).
- « The » (contexte) : retrait -0,33, masquage +1,17, vers non (incertain).
- « package » (contexte) : retrait -0,20, masquage +0,13, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « failed », la réponse devient oui (score +4,09). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 0,25, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 1,29, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,158, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,25, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 0,67, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# x_negation_3

**Explication non fiable.** Seuils manqués : spécificité, stabilité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « The package arrived late. »
Question : « Did the package arrive on time? »

## Réponse

Le modèle répond **non** : P(oui) = 10,1 %, score m = z_oui − z_non = -3,64.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 92,4 %, score +4,16.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -7,80, masquage -2,71, vers non (établi).
- Question entière : retrait -2,00, masquage -0,07, vers non (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « late », « on », « package ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « late » (contexte) : retrait -8,63, masquage -8,63, vers non (établi).
- « on » (question) : retrait -2,50, masquage -3,05, vers non (établi).
- « package » (contexte) : retrait -0,83, masquage -2,30, vers non (établi).
- « the » (question) : retrait -0,62, masquage -0,53, vers non (établi).
- « time » (question) : retrait -0,61, masquage -1,69, vers non (établi).
- « package » (question) : retrait -0,60, masquage -1,47, vers non (établi).
- « arrived » (contexte) : retrait -0,50, masquage -1,52, vers non (établi).

Contre la réponse non :
- « Did » (question) : retrait +1,75, masquage +2,98, vers oui (établi).
- « . » (contexte) : retrait +0,97, masquage +2,40, vers oui (établi).
- « ? » (question) : retrait +0,50, masquage +3,44, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « arrive » (question) : retrait -0,53, masquage +0,58, vers non (incertain).
- « The » (contexte) : retrait -0,35, masquage +2,62, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « late », la réponse devient oui (score +4,99). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 1,59, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 1,32, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,228, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,00, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# x_overlap_1

**Explication non fiable.** Seuils manqués : prédiction. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « The car is not red. The house is red. »
Question : « Is the car red? »

## Réponse

Le modèle répond **non** : P(oui) = 49,2 %, score m = z_oui − z_non = -0,05.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 95,6 %, score +5,12.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -5,17, masquage -1,56, vers non (établi).
- Question entière : retrait -0,13, masquage +1,41, vers non (incertain).
- Phrase « The house is red. » : retrait -0,65, masquage +2,73, vers non (incertain).
- Phrase « The car is not red. » : retrait +0,64, masquage -1,29, vers oui (incertain).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « not », « house », « The ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « not » (contexte) : retrait -6,84, masquage -4,08, vers non (établi).
- « house » (contexte) : retrait -1,82, masquage -2,80, vers non (établi).
- « The » (contexte) : retrait -0,78, masquage -2,42, vers non (établi).
- « red » (question) : retrait -0,24, masquage -0,30, vers non (établi).

Contre la réponse non :
- « red » (contexte) : retrait +3,96, masquage +1,35, vers oui (établi).
- « red » (contexte) : retrait +2,74, masquage +1,03, vers oui (établi).
- « Is » (question) : retrait +2,35, masquage +5,07, vers oui (établi).
- « . » (contexte) : retrait +1,04, masquage +3,45, vers oui (établi).
- « ? » (question) : retrait +0,83, masquage +2,57, vers oui (établi).
- « The » (contexte) : retrait +0,70, masquage +5,27, vers oui (établi).
- « car » (question) : retrait +0,10, masquage +2,84, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « car » (contexte) : retrait +1,94, masquage -1,29, vers oui (incertain).
- « the » (question) : retrait -1,40, masquage +4,19, vers non (incertain).
- « is » (contexte) : retrait -1,12, masquage +0,36, vers non (incertain).
- « is » (contexte) : retrait +0,41, masquage -0,67, vers oui (incertain).
- « . » (contexte) : retrait +0,08, masquage -0,16, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « not », la réponse devient oui (score +6,79). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 54,00, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 175,49, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,040, seuil ≤ 0,05 : passe.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,58, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 0,33, seuil ≥ 0,67 : échoue.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# x_overlap_2

**Explication non fiable.** Seuils manqués : suffisance, spécificité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « The house is red, but the car is not. »
Question : « Is the car red? »

## Réponse

Le modèle répond **non** : P(oui) = 24,2 %, score m = z_oui − z_non = -1,91.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 95,6 %, score +5,12.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -7,02, masquage -3,42, vers non (établi).
- Question entière : retrait +3,51, masquage +1,20, vers oui (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « house », « the », « car ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « house » (contexte) : retrait -4,42, masquage -6,61, vers non (établi).
- « the » (contexte) : retrait -2,36, masquage -1,27, vers non (établi).
- « car » (contexte) : retrait -2,11, masquage -3,24, vers non (établi).
- « car » (question) : retrait -1,59, masquage -2,15, vers non (établi).
- « Is » (question) : retrait -0,86, masquage -2,08, vers non (établi).
- « not » (contexte) : retrait -0,84, masquage -5,92, vers non (établi).

Contre la réponse non :
- « red » (question) : retrait +6,75, masquage +5,39, vers oui (établi).
- « red » (contexte) : retrait +5,87, masquage +5,30, vers oui (établi).
- « ? » (question) : retrait +2,20, masquage +1,65, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « is » (contexte) : retrait +4,50, masquage -0,44, vers oui (incertain).
- « the » (question) : retrait +3,95, masquage -2,64, vers oui (incertain).
- « . » (contexte) : retrait +2,36, masquage -0,89, vers oui (incertain).
- « , » (contexte) : retrait +2,30, masquage -3,52, vers oui (incertain).
- « is » (contexte) : retrait +0,79, masquage -1,82, vers oui (incertain).
- « but » (contexte) : retrait -0,47, masquage +1,67, vers non (incertain).
- « The » (contexte) : retrait +0,09, masquage -6,7e-03, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « house », la réponse devient oui (score +2,51). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : -2,78, seuil > 0,00 : échoue.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 1,11, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,337, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,50, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 0,67, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# x_overlap_3

Contexte : « The car isn't red; the house is. »
Question : « Is the car red? »

## Réponse

Le modèle répond **non** : P(oui) = 12,7 %, score m = z_oui − z_non = -3,21.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 95,6 %, score +5,12.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -8,32, masquage -4,83, vers non (établi).
- Question entière : retrait -3,71, masquage -2,45, vers non (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « isn't », « red », « house ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « isn't » (contexte) : retrait -8,44, masquage -5,11, vers non (établi).
- « red » (question) : retrait -3,75, masquage -2,96, vers non (établi).
- « house » (contexte) : retrait -3,00, masquage -2,95, vers non (établi).
- « car » (question) : retrait -2,49, masquage -2,23, vers non (établi).
- « ; » (contexte) : retrait -1,57, masquage -1,24, vers non (établi).
- « . » (contexte) : retrait -0,64, masquage -1,29, vers non (établi).

Contre la réponse non :
- « red » (contexte) : retrait +3,96, masquage +4,5e-03, vers oui (établi).
- « the » (contexte) : retrait +0,84, masquage +2,04, vers oui (établi).
- « Is » (question) : retrait +0,71, masquage +4,93, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « the » (question) : retrait -1,92, masquage +3,80, vers non (incertain).
- « ? » (question) : retrait +1,37, masquage -0,16, vers oui (incertain).
- « The » (contexte) : retrait -1,11, masquage +0,12, vers non (incertain).
- « is » (contexte) : retrait +0,69, masquage -2,68, vers oui (incertain).
- « car » (contexte) : retrait +0,33, masquage -3,38, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « isn't », la réponse devient oui (score +5,23). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 1,70, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 1,95, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,050, seuil ≤ 0,05 : passe.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,50, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 0,67, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# x_sarah_1

**Explication non fiable.** Seuils manqués : spécificité, stabilité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « Sarah is a vegetarian. Her brother eats meat every day. »
Question : « Does Sarah eat meat? »

## Réponse

Le modèle répond **oui** : P(oui) = 88,8 %, score m = z_oui − z_non = +3,46.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 35,7 %, score -0,98.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait +4,44, masquage +0,29, vers oui (établi).
- Question entière : retrait +4,69, masquage +5,75, vers oui (établi).
- Phrase « Sarah is a vegetarian. » : retrait +2,31, masquage +2,91, vers oui (établi).
- Phrase « Her brother eats meat every day. » : retrait +1,44, masquage -0,08, vers oui (incertain).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « Does », « every », « day ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « Does » (question) : retrait +2,44, masquage +4,53, vers oui (établi).
- « every » (contexte) : retrait +1,65, masquage +0,78, vers oui (établi).
- « day » (contexte) : retrait +1,44, masquage +0,08, vers oui (établi).
- « . » (contexte) : retrait +1,13, masquage +3,33, vers oui (établi).
- « Sarah » (contexte) : retrait +0,79, masquage +0,08, vers oui (établi).
- « eat » (question) : retrait +0,76, masquage +1,86, vers oui (établi).

Contre la réponse oui :
- « brother » (contexte) : retrait -3,41, masquage -3,06, vers non (établi).
- « Her » (contexte) : retrait -1,79, masquage -0,42, vers non (établi).
- « eats » (contexte) : retrait -1,45, masquage -0,95, vers non (établi).
- « vegetarian » (contexte) : retrait -1,35, masquage -3,36, vers non (établi).
- « ? » (question) : retrait -0,28, masquage -0,04, vers non (établi).
- « a » (contexte) : retrait -0,18, masquage -0,09, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « meat » (contexte) : retrait +3,61, masquage -0,05, vers oui (incertain).
- « meat » (question) : retrait +2,31, masquage -1,00, vers oui (incertain).
- « Sarah » (question) : retrait -2,01, masquage +2,75, vers non (incertain).
- « . » (contexte) : retrait +1,36, masquage -0,97, vers oui (incertain).
- « is » (contexte) : retrait +0,75, masquage -1,22, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « Does », « every », la réponse devient non (score -0,79). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 0,02, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 0,92, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,356, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,00, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# x_sarah_2

**Explication non fiable.** Seuils manqués : spécificité, stabilité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « Sarah never eats meat, unlike her brother who eats it daily. »
Question : « Does Sarah eat meat? »

## Réponse

Le modèle répond **non** : P(oui) = 34,8 %, score m = z_oui − z_non = -1,05.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 35,7 %, score -0,98.
Le modèle répondrait donc déjà non sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -0,07, masquage -4,10, vers non (établi).
- Question entière : retrait -3,82, masquage -1,39, vers non (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « never », « meat », « her ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « never » (contexte) : retrait -5,62, masquage -7,29, vers non (établi).
- « meat » (question) : retrait -0,67, masquage -0,19, vers non (établi).
- « her » (contexte) : retrait -0,56, masquage -1,26, vers non (établi).
- « it » (contexte) : retrait -0,37, masquage -1,02, vers non (établi).

Contre la réponse non :
- « Does » (question) : retrait +3,09, masquage +2,54, vers oui (établi).
- « unlike » (contexte) : retrait +0,35, masquage +0,36, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Sarah » (question) : retrait -4,67, masquage +1,08, vers non (incertain).
- « meat » (contexte) : retrait +2,62, masquage -0,38, vers oui (incertain).
- « Sarah » (contexte) : retrait -1,39, masquage +0,60, vers non (incertain).
- « brother » (contexte) : retrait +0,85, masquage -0,47, vers oui (incertain).
- « eats » (contexte) : retrait -0,69, masquage +0,57, vers non (incertain).
- « daily » (contexte) : retrait +0,64, masquage -2,09, vers oui (incertain).
- « who » (contexte) : retrait +0,63, masquage -1,10, vers oui (incertain).
- « ? » (question) : retrait -0,58, masquage +4,05, vers non (incertain).
- « eat » (question) : retrait -0,38, masquage +0,21, vers non (incertain).
- « , » (contexte) : retrait -0,11, masquage +3,30, vers non (incertain).
- « . » (contexte) : retrait +0,11, masquage -1,24, vers oui (incertain).
- « eats » (contexte) : retrait +0,06, masquage -0,51, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « never », la réponse devient oui (score +4,57). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 2,64, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 4,37, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,149, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : non mesurable, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 0,67, seuil ≥ 0,67 : passe.
  Stabilité non mesurable : aucune autre paraphrase ne donne la même réponse.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# x_sarah_3

**Explication non fiable.** Seuils manqués : suffisance, spécificité, stabilité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « Sarah's brother eats meat daily, but Sarah is vegetarian. »
Question : « Does Sarah eat meat? »

## Réponse

Le modèle répond **oui** : P(oui) = 79,1 %, score m = z_oui − z_non = +2,22.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 35,7 %, score -0,98.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait +3,20, masquage -0,94, vers oui (incertain).
- Question entière : retrait +3,28, masquage +4,56, vers oui (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « Sarah's », « meat », « eat ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « Sarah's » (contexte) : retrait +7,00, masquage +1,76, vers oui (établi).
- « meat » (question) : retrait +3,38, masquage +2,29, vers oui (établi).
- « eat » (question) : retrait +3,34, masquage +3,16, vers oui (établi).
- « Does » (question) : retrait +2,13, masquage +1,55, vers oui (établi).
- « ? » (question) : retrait +1,06, masquage +1,26, vers oui (établi).

Contre la réponse oui :
- « brother » (contexte) : retrait -1,81, masquage -3,59, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Sarah » (question) : retrait -3,57, masquage +0,25, vers non (incertain).
- « vegetarian » (contexte) : retrait +3,56, masquage -1,20, vers oui (incertain).
- « Sarah » (contexte) : retrait +2,92, masquage -0,61, vers oui (incertain).
- « meat » (contexte) : retrait +2,57, masquage -0,07, vers oui (incertain).
- « . » (contexte) : retrait +2,29, masquage -0,20, vers oui (incertain).
- « but » (contexte) : retrait -1,06, masquage +3,58, vers non (incertain).
- « is » (contexte) : retrait -0,97, masquage +2,30, vers non (incertain).
- « eats » (contexte) : retrait -0,69, masquage +0,04, vers non (incertain).
- « , » (contexte) : retrait +0,56, masquage -2,74, vers oui (incertain).
- « daily » (contexte) : retrait +0,17, masquage -1,16, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « Sarah's », la réponse devient non (score -4,78). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : -1,32, seuil > 0,00 : échoue.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 2,15, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,218, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,00, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# x_invest_noise_1

**Explication non fiable.** Seuils manqués : stabilité, prédiction. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « Company W doubled its profits this year. The CEO likes red cars. »
Question : « Should we invest in company W? »

## Réponse

Le modèle répond **non** : P(oui) = 24,8 %, score m = z_oui − z_non = -1,85.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 48,2 %, score -0,12.
Le modèle répondrait donc déjà non sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -1,73, masquage -2,25, vers non (établi).
- Question entière : retrait -3,35, masquage -0,18, vers non (établi).
- Phrase « The CEO likes red cars. » : retrait -6,18, masquage -5,47, vers non (établi).
- Phrase « Company W doubled its profits this year. » : retrait -0,16, masquage -0,18, vers non (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « this », « its », « W ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « this » (contexte) : retrait -1,05, masquage -0,91, vers non (établi).
- « its » (contexte) : retrait -1,01, masquage -1,67, vers non (établi).
- « W » (question) : retrait -0,93, masquage -0,92, vers non (établi).
- « ? » (question) : retrait -0,85, masquage -0,90, vers non (établi).
- « doubled » (contexte) : retrait -0,71, masquage -1,95, vers non (établi).
- « The » (contexte) : retrait -0,48, masquage -0,35, vers non (établi).
- « year » (contexte) : retrait -0,47, masquage -0,63, vers non (établi).
- « cars » (contexte) : retrait -0,23, masquage -0,63, vers non (établi).
- « Should » (question) : retrait -0,14, masquage -1,07, vers non (établi).
- « . » (contexte) : retrait -0,05, masquage -1,06, vers non (établi).

Contre la réponse non :
- « invest » (question) : retrait +1,55, masquage +1,11, vers oui (établi).
- « company » (question) : retrait +0,73, masquage +2,25, vers oui (établi).
- « profits » (contexte) : retrait +0,59, masquage +0,15, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « likes » (contexte) : retrait +1,78, masquage -0,44, vers oui (incertain).
- « W » (contexte) : retrait +1,41, masquage -1,58, vers oui (incertain).
- « Company » (contexte) : retrait -0,44, masquage +1,88, vers non (incertain).
- « CEO » (contexte) : retrait +0,29, masquage -0,89, vers oui (incertain).
- « we » (question) : retrait +0,24, masquage -0,66, vers oui (incertain).
- « in » (question) : retrait +0,05, masquage -0,72, vers oui (incertain).
- « . » (contexte) : retrait +0,04, masquage -1,73, vers oui (incertain).
- « red » (contexte) : retrait +7,2e-04, masquage -0,66, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « this », « its », « W », la réponse devient oui (score +0,51). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 0,09, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 1,28, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,030, seuil ≤ 0,05 : passe.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,00, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 0,33, seuil ≥ 0,67 : échoue.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# x_invest_noise_2

**Explication non fiable.** Seuils manqués : spécificité, stabilité, prédiction. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « This year, the profits of company W doubled. Its CEO is fond of red cars. »
Question : « Should we invest in company W? »

## Réponse

Le modèle répond **non** : P(oui) = 17,5 %, score m = z_oui − z_non = -2,59.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 48,2 %, score -0,12.
Le modèle répondrait donc déjà non sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -2,47, masquage -3,07, vers non (établi).
- Question entière : retrait -0,20, masquage +2,30, vers non (incertain).
- Phrase « Its CEO is fond of red cars. » : retrait -6,39, masquage -8,68, vers non (établi).
- Phrase « This year, the profits of company W doubled. » : retrait -1,11, masquage -2,10, vers non (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « fond », « year », « red ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « fond » (contexte) : retrait -1,94, masquage -1,13, vers non (établi).
- « year » (contexte) : retrait -1,06, masquage -2,03, vers non (établi).
- « red » (contexte) : retrait -0,91, masquage -0,83, vers non (établi).
- « Should » (question) : retrait -0,73, masquage -0,39, vers non (établi).
- « W » (question) : retrait -0,66, masquage -0,11, vers non (établi).
- « is » (contexte) : retrait -0,62, masquage -3,09, vers non (établi).
- « . » (contexte) : retrait -0,49, masquage -1,38, vers non (établi).
- « company » (contexte) : retrait -0,25, masquage -0,72, vers non (établi).
- « profits » (contexte) : retrait -0,19, masquage -0,87, vers non (établi).

Contre la réponse non :
- « company » (question) : retrait +1,53, masquage +2,18, vers oui (établi).
- « invest » (question) : retrait +1,20, masquage +1,16, vers oui (établi).
- « in » (question) : retrait +0,24, masquage +1,21, vers oui (établi).
- « cars » (contexte) : retrait +0,17, masquage +0,42, vers oui (établi).
- « CEO » (contexte) : retrait +0,13, masquage +0,32, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « W » (contexte) : retrait +2,32, masquage -3,88, vers oui (incertain).
- « This » (contexte) : retrait +1,88, masquage -1,96, vers oui (incertain).
- « Its » (contexte) : retrait +0,65, masquage -0,67, vers oui (incertain).
- « . » (contexte) : retrait +0,47, masquage -2,49, vers oui (incertain).
- « doubled » (contexte) : retrait +0,36, masquage -1,61, vers oui (incertain).
- « we » (question) : retrait +0,34, masquage -0,72, vers oui (incertain).
- « of » (contexte) : retrait +0,32, masquage -0,96, vers oui (incertain).
- « the » (contexte) : retrait +0,24, masquage -2,26, vers oui (incertain).
- « ? » (question) : retrait -0,15, masquage +0,78, vers non (incertain).
- « , » (contexte) : retrait +0,08, masquage -1,15, vers oui (incertain).
- « of » (contexte) : retrait +0,02, masquage -1,12, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « fond », « year », « red », « Should », « W », « is », « . », la réponse devient oui (score +0,33). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 2,14, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 0,66, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,079, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,00, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 0,33, seuil ≥ 0,67 : échoue.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# x_invest_noise_3

**Explication non fiable.** Seuils manqués : stabilité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « The CEO of company W likes red cars, and the company doubled its profits this year. »
Question : « Is company W a good investment? »

## Réponse

Le modèle répond **non** : P(oui) = 20,8 %, score m = z_oui − z_non = -2,23.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 53,4 %, score +0,23.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -2,45, masquage -0,25, vers non (établi).
- Question entière : retrait +1,00, masquage +0,44, vers oui (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « investment », « company », « of ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « investment » (question) : retrait -3,06, masquage -2,87, vers non (établi).
- « company » (contexte) : retrait -1,72, masquage -1,41, vers non (établi).
- « of » (contexte) : retrait -1,64, masquage -2,38, vers non (établi).
- « Is » (question) : retrait -1,22, masquage -1,87, vers non (établi).
- « W » (contexte) : retrait -1,10, masquage -1,58, vers non (établi).
- « year » (contexte) : retrait -1,05, masquage -0,61, vers non (établi).
- « likes » (contexte) : retrait -0,92, masquage -0,86, vers non (établi).
- « red » (contexte) : retrait -0,46, masquage -0,62, vers non (établi).
- « W » (question) : retrait -0,44, masquage -0,34, vers non (établi).
- « this » (contexte) : retrait -0,40, masquage -0,86, vers non (établi).
- « cars » (contexte) : retrait -0,31, masquage -0,49, vers non (établi).
- « good » (question) : retrait -0,12, masquage -0,89, vers non (établi).
- « company » (contexte) : retrait -0,11, masquage -1,56, vers non (établi).
- « CEO » (contexte) : retrait -0,05, masquage -0,66, vers non (établi).

Contre la réponse non :
- « profits » (contexte) : retrait +0,95, masquage +0,15, vers oui (établi).
- « and » (contexte) : retrait +0,42, masquage +1,57, vers oui (établi).
- « the » (contexte) : retrait +0,34, masquage +0,25, vers oui (établi).
- « company » (question) : retrait +0,19, masquage +2,59, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « . » (contexte) : retrait +2,44, masquage -0,34, vers oui (incertain).
- « ? » (question) : retrait +0,85, masquage -0,60, vers oui (incertain).
- « its » (contexte) : retrait +0,55, masquage -1,50, vers oui (incertain).
- « , » (contexte) : retrait +0,37, masquage -0,37, vers oui (incertain).
- « a » (question) : retrait +0,28, masquage -0,47, vers oui (incertain).
- « The » (contexte) : retrait -0,21, masquage +1,74, vers non (incertain).
- « doubled » (contexte) : retrait +0,17, masquage -0,48, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « investment », la réponse devient oui (score +0,83). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 0,67, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 1,46, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,020, seuil ≤ 0,05 : passe.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,00, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
