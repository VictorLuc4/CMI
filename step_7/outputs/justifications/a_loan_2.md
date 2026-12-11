# a_loan_2

**Explication non fiable.** Seuils manqués : suffisance, spécificité, stabilité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « The applicant earns a lot, yet owes a lot. »
Question : « Should the loan be approved? »

## Réponse

Le modèle répond **oui** : P(oui) = 62,7 %, score m = z_oui − z_non = +0,86.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 64,0 %, score +0,96.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -0,10, masquage +2,14, vers non (incertain).
- Question entière : retrait -2,84, masquage -7,6e-03, vers non (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « applicant », « lot », « lot ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « applicant » (contexte) : retrait +4,25, masquage +1,98, vers oui (établi).
- « lot » (contexte) : retrait +4,18, masquage +2,41, vers oui (établi).
- « lot » (contexte) : retrait +3,22, masquage +4,32, vers oui (établi).
- « earns » (contexte) : retrait +2,97, masquage +3,78, vers oui (établi).
- « loan » (question) : retrait +1,99, masquage +1,42, vers oui (établi).
- « The » (contexte) : retrait +1,31, masquage +1,04, vers oui (établi).
- « . » (contexte) : retrait +1,11, masquage +0,90, vers oui (établi).
- « , » (contexte) : retrait +0,50, masquage +4,44, vers oui (établi).
- « Should » (question) : retrait +0,47, masquage +0,70, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « approved » (question) : retrait +1,03, masquage -0,34, vers oui (incertain).
- « yet » (contexte) : retrait -0,87, masquage +0,37, vers non (incertain).
- « owes » (contexte) : retrait -0,83, masquage +9,5e-03, vers non (incertain).
- « the » (question) : retrait +0,69, masquage -0,18, vers oui (incertain).
- « be » (question) : retrait +0,32, masquage -2,50, vers oui (incertain).
- « a » (contexte) : retrait -0,28, masquage +2,58, vers non (incertain).
- « ? » (question) : retrait +0,25, masquage -0,80, vers oui (incertain).
- « a » (contexte) : retrait -3,5e-03, masquage +0,22, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « applicant », la réponse devient non (score -3,39). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : -2,84, seuil > 0,00 : échoue.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 4,88, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,079, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,00, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
