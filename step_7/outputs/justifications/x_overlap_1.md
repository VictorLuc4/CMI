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
