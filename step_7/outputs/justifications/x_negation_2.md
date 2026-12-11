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
