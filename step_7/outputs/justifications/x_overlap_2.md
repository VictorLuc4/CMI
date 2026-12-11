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
