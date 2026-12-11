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
