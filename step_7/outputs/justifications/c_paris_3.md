# c_paris_3

**Explication non fiable.** Seuils manqués : nécessité, spécificité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « In this alternate timeline, Lyon is the French capital. »
Question : « Is Paris the capital of France in this timeline? »

## Réponse

Le modèle répond **oui** : P(oui) = 64,4 %, score m = z_oui − z_non = +0,99.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 89,7 %, score +3,60.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -2,61, masquage -1,40, vers non (établi).
- Question entière : retrait -1,12, masquage +0,79, vers non (incertain).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « capital », « capital », « the ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « capital » (contexte) : retrait +2,16, masquage +4,16, vers oui (établi).
- « capital » (question) : retrait +1,49, masquage +2,00, vers oui (établi).
- « the » (question) : retrait +1,35, masquage +3,49, vers oui (établi).
- « Is » (question) : retrait +1,27, masquage +0,37, vers oui (établi).
- « this » (question) : retrait +1,26, masquage +0,78, vers oui (établi).
- « French » (contexte) : retrait +1,24, masquage +1,45, vers oui (établi).
- « timeline » (question) : retrait +0,75, masquage +0,57, vers oui (établi).
- « in » (question) : retrait +0,33, masquage +0,05, vers oui (établi).
- « France » (question) : retrait +0,15, masquage +0,78, vers oui (établi).
- « , » (contexte) : retrait +0,11, masquage +0,64, vers oui (établi).
- « is » (contexte) : retrait +0,04, masquage +7,94, vers oui (établi).

Contre la réponse oui :
- « Paris » (question) : retrait -2,52, masquage -1,69, vers non (établi).
- « Lyon » (contexte) : retrait -2,01, masquage -2,25, vers non (établi).
- « alternate » (contexte) : retrait -0,62, masquage -0,52, vers non (établi).
- « In » (contexte) : retrait -0,28, masquage -0,04, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « of » (question) : retrait +0,43, masquage -0,09, vers oui (incertain).
- « . » (contexte) : retrait -0,28, masquage +0,07, vers non (incertain).
- « ? » (question) : retrait -0,16, masquage +0,28, vers non (incertain).
- « this » (contexte) : retrait -0,10, masquage +0,02, vers non (incertain).
- « the » (contexte) : retrait -0,02, masquage +0,19, vers non (incertain).
- « timeline » (contexte) : retrait +2,3e-03, masquage -0,30, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « capital », la réponse devient non (score -1,17). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 0,81, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 0,31, seuil ≥ 0,50 : échoue.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,515, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,50, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
