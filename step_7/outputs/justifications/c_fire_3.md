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
