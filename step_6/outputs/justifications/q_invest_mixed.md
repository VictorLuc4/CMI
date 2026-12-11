# q_invest_mixed

Contexte : « Company Z has strong sales. Company Z is under investigation for fraud. »
Question : « Should we invest in company Z? »

## Réponse

Le modèle répond **non** : P(oui) = 37,8 %, score m = z_oui − z_non = -0,83.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 12,5 %, score -3,25.
Le modèle répondrait donc déjà non sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +2,41, masquage +0,36, vers oui (établi).
- Question entière : retrait +2,83, masquage +3,32, vers oui (établi).
- Phrase « Company Z is under investigation for fraud. » : retrait -2,90, masquage -4,94, vers non (établi).
- Phrase « Company Z has strong sales. » : retrait +2,66, masquage +4,31, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « Z » (contexte) : retrait -0,98, masquage -2,96, vers non (établi).
- « . » (contexte) : retrait -0,81, masquage -0,68, vers non (établi).

Contre la réponse non :
- « fraud » (contexte) : retrait +6,67, masquage +1,68, vers oui (établi).
- « invest » (question) : retrait +6,32, masquage +3,79, vers oui (établi).
- « Z » (contexte) : retrait +4,62, masquage +4,02, vers oui (établi).
- « Company » (contexte) : retrait +2,75, masquage +4,75, vers oui (établi).
- « for » (contexte) : retrait +2,55, masquage +1,34, vers oui (établi).
- « we » (question) : retrait +2,39, masquage +8,6e-03, vers oui (établi).
- « strong » (contexte) : retrait +1,60, masquage +1,79, vers oui (établi).
- « company » (question) : retrait +1,59, masquage +1,05, vers oui (établi).
- « Z » (question) : retrait +1,24, masquage +0,71, vers oui (établi).
- « under » (contexte) : retrait +1,22, masquage +0,11, vers oui (établi).
- « investigation » (contexte) : retrait +1,13, masquage +1,44, vers oui (établi).
- « is » (contexte) : retrait +0,45, masquage +1,58, vers oui (établi).
- « sales » (contexte) : retrait +0,36, masquage +2,07, vers oui (établi).
- « in » (question) : retrait +0,26, masquage +1,05, vers oui (établi).
- « . » (contexte) : retrait +0,02, masquage +2,66, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Company » (contexte) : retrait -0,64, masquage +1,05, vers non (incertain).
- « Should » (question) : retrait -0,56, masquage +1,20, vers non (incertain).
- « has » (contexte) : retrait -0,49, masquage +2,46, vers non (incertain).
- « ? » (question) : retrait -0,09, masquage +2,00, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « Z », la réponse devient oui (score +0,15). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 2 mots les plus lourds (« Z », « . ») fait reculer le score de +1,40 vers l'autre réponse ; la somme de leurs poids seuls vaut +1,79.
Sur 100 retraits de 2 mots tirés au hasard, 2 font reculer le score au moins autant : p = 0,030.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
