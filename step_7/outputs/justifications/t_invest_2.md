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
