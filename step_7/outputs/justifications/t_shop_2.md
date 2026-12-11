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
