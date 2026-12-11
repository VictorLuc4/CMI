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
