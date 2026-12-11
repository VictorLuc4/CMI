# a_loan_3

**Explication non fiable.** Seuils manqués : suffisance, spécificité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « Despite a large income, the applicant carries heavy debt. »
Question : « Should we approve the loan? »

## Réponse

Le modèle répond **oui** : P(oui) = 67,5 %, score m = z_oui − z_non = +1,22.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 76,6 %, score +1,97.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -0,75, masquage +2,93, vers non (incertain).
- Question entière : retrait -8,13, masquage -0,93, vers non (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « debt », « approve », « income ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « debt » (contexte) : retrait +6,53, masquage +5,68, vers oui (établi).
- « approve » (question) : retrait +4,57, masquage +3,08, vers oui (établi).
- « income » (contexte) : retrait +4,54, masquage +3,55, vers oui (établi).
- « loan » (question) : retrait +2,13, masquage +4,96, vers oui (établi).
- « . » (contexte) : retrait +1,00, masquage +0,24, vers oui (établi).
- « Despite » (contexte) : retrait +0,75, masquage +3,19, vers oui (établi).

Contre la réponse oui :
- « carries » (contexte) : retrait -3,03, masquage -0,87, vers non (établi).
- « , » (contexte) : retrait -2,76, masquage -1,07, vers non (établi).
- « the » (contexte) : retrait -1,05, masquage -1,73, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « we » (question) : retrait +4,46, masquage -1,29, vers oui (incertain).
- « heavy » (contexte) : retrait -3,35, masquage +0,55, vers non (incertain).
- « ? » (question) : retrait -2,72, masquage +0,91, vers non (incertain).
- « Should » (question) : retrait -1,47, masquage +1,17, vers non (incertain).
- « large » (contexte) : retrait -1,42, masquage +1,68, vers non (incertain).
- « a » (contexte) : retrait -0,44, masquage +4,51, vers non (incertain).
- « the » (question) : retrait -0,15, masquage +0,57, vers non (incertain).
- « applicant » (contexte) : retrait +0,03, masquage -2,65, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « debt », la réponse devient non (score -5,31). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : -2,80, seuil > 0,00 : échoue.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 4,32, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,109, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 1,00, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
