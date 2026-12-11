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
