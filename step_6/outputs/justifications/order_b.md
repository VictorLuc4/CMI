# order_b

Contexte : « {"order": "A-17", "status": "returned"} »
Question : « Has the order been shipped? »

## Réponse

Le modèle répond **non** : P(oui) = 7,0 %, score m = z_oui − z_non = -4,30.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 91,1 %, score +3,88.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -8,18, masquage -4,51, vers non (établi).
- Question entière : retrait -5,15, masquage -3,63, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « returned » (contexte) : retrait -5,35, masquage -5,98, vers non (établi).
- « shipped » (question) : retrait -0,63, masquage -1,32, vers non (établi).
- « " » (contexte) : retrait -7,8e-03, masquage -2,20, vers non (établi).

Contre la réponse non :
- « Has » (question) : retrait +5,34, masquage +1,19, vers oui (établi).
- « ", » (contexte) : retrait +4,22, masquage +3,48, vers oui (établi).
- « {" » (contexte) : retrait +4,01, masquage +1,86, vers oui (établi).
- « order » (contexte) : retrait +3,89, masquage +2,68, vers oui (établi).
- « 17 » (contexte) : retrait +2,63, masquage +1,59, vers oui (établi).
- « status » (contexte) : retrait +2,37, masquage +4,07, vers oui (établi).
- « ": » (contexte) : retrait +2,22, masquage +0,05, vers oui (établi).
- « order » (question) : retrait +2,02, masquage +8,62, vers oui (établi).
- « the » (question) : retrait +1,72, masquage +0,68, vers oui (établi).
- « - » (contexte) : retrait +0,96, masquage +1,62, vers oui (établi).
- « " » (contexte) : retrait +0,90, masquage +3,34, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « ": » (contexte) : retrait +6,64, masquage -3,38, vers oui (incertain).
- « ? » (question) : retrait +2,26, masquage -0,54, vers oui (incertain).
- « been » (question) : retrait +2,02, masquage -0,12, vers oui (incertain).
- « " » (contexte) : retrait +1,78, masquage -3,76, vers oui (incertain).
- « A » (contexte) : retrait +0,73, masquage -0,99, vers oui (incertain).
- « " » (contexte) : retrait +0,52, masquage -3,24, vers oui (incertain).
- « } » (contexte) : retrait +0,14, masquage -2,76, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « returned », la réponse devient oui (score +1,05). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« returned », « shipped », « " ») fait reculer le score de +5,75 vers l'autre réponse ; la somme de leurs poids seuls vaut +5,98.
Sur 100 retraits de 3 mots tirés au hasard, 2 font reculer le score au moins autant : p = 0,030.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
