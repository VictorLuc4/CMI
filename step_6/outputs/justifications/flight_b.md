# flight_b

Contexte : « {"flight": "LH-400", "status": "boarding"} »
Question : « Is the flight delayed? »

## Réponse

Le modèle répond **non** : P(oui) = 32,4 %, score m = z_oui − z_non = -1,23.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 74,1 %, score +1,75.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -2,98, masquage -0,24, vers non (établi).
- Question entière : retrait -3,19, masquage -1,72, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « delayed » (question) : retrait -7,17, masquage -1,82, vers non (établi).
- « flight » (question) : retrait -4,12, masquage -3,09, vers non (établi).
- « " » (contexte) : retrait -2,35, masquage -1,44, vers non (établi).
- « ", » (contexte) : retrait -1,71, masquage -1,03, vers non (établi).
- « 400 » (contexte) : retrait -1,01, masquage -0,50, vers non (établi).
- « ? » (question) : retrait -0,79, masquage -0,68, vers non (établi).
- « {" » (contexte) : retrait -0,77, masquage -1,42, vers non (établi).
- « " » (contexte) : retrait -0,34, masquage -0,15, vers non (établi).
- « ": » (contexte) : retrait -0,17, masquage -0,90, vers non (établi).
- « } » (contexte) : retrait -0,03, masquage -0,94, vers non (établi).

Contre la réponse non :
- « Is » (question) : retrait +2,64, masquage +0,97, vers oui (établi).
- « " » (contexte) : retrait +2,13, masquage +0,14, vers oui (établi).
- « status » (contexte) : retrait +2,10, masquage +3,09, vers oui (établi).
- « boarding » (contexte) : retrait +0,74, masquage +0,11, vers oui (établi).
- « LH » (contexte) : retrait +0,39, masquage +0,04, vers oui (établi).
- « the » (question) : retrait +0,30, masquage +0,74, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « " » (contexte) : retrait +0,79, masquage -0,17, vers oui (incertain).
- « - » (contexte) : retrait -0,71, masquage +0,38, vers non (incertain).
- « ": » (contexte) : retrait -0,55, masquage +0,48, vers non (incertain).
- « flight » (contexte) : retrait -0,24, masquage +0,46, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « delayed », la réponse devient oui (score +5,95). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« delayed », « flight », « " ») fait reculer le score de +5,27 vers l'autre réponse ; la somme de leurs poids seuls vaut +13,64.
Sur 100 retraits de 3 mots tirés au hasard, 3 font reculer le score au moins autant : p = 0,040.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
