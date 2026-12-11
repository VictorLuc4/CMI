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
