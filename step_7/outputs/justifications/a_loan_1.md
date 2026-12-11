# a_loan_1

**Explication non fiable.** Seuils manqués : spécificité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « The applicant has a high income but also a lot of debt. »
Question : « Should the loan be approved? »

## Réponse

Le modèle répond **oui** : P(oui) = 67,4 %, score m = z_oui − z_non = +1,21.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 64,0 %, score +0,96.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +0,25, masquage +2,49, vers oui (établi).
- Question entière : retrait -2,78, masquage +0,07, vers non (incertain).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « high », « debt », « income ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « high » (contexte) : retrait +2,83, masquage +2,59, vers oui (établi).
- « debt » (contexte) : retrait +2,13, masquage +2,79, vers oui (établi).
- « income » (contexte) : retrait +2,05, masquage +4,29, vers oui (établi).
- « approved » (question) : retrait +1,96, masquage +1,45, vers oui (établi).
- « Should » (question) : retrait +1,78, masquage +2,05, vers oui (établi).
- « but » (contexte) : retrait +1,70, masquage +3,53, vers oui (établi).
- « also » (contexte) : retrait +1,65, masquage +3,97, vers oui (établi).
- « has » (contexte) : retrait +1,64, masquage +3,65, vers oui (établi).
- « . » (contexte) : retrait +1,43, masquage +2,99, vers oui (établi).
- « applicant » (contexte) : retrait +1,03, masquage +1,20, vers oui (établi).
- « of » (contexte) : retrait +0,96, masquage +2,47, vers oui (établi).
- « a » (contexte) : retrait +0,58, masquage +1,36, vers oui (établi).
- « The » (contexte) : retrait +0,08, masquage +3,99, vers oui (établi).

Contre la réponse oui :
- « loan » (question) : retrait -1,05, masquage -0,72, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « be » (question) : retrait +1,32, masquage -0,56, vers oui (incertain).
- « ? » (question) : retrait +1,22, masquage -0,05, vers oui (incertain).
- « lot » (contexte) : retrait -0,56, masquage +2,27, vers non (incertain).
- « a » (contexte) : retrait -0,46, masquage +0,82, vers non (incertain).
- « the » (question) : retrait -0,30, masquage +1,56, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « high », la réponse devient non (score -1,63). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 3,15, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 2,66, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,158, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 1,00, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
