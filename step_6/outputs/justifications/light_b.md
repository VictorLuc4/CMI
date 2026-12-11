# light_b

Contexte : « The kitchen light is off. »
Question : « Is the kitchen light on? »

## Réponse

Le modèle répond **non** : P(oui) = 19,8 %, score m = z_oui − z_non = -2,33.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 98,5 %, score +7,02.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -9,34, masquage -7,06, vers non (établi).
- Question entière : retrait -13,41, masquage -8,72, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « off » (contexte) : retrait -10,75, masquage -11,55, vers non (établi).
- « on » (question) : retrait -10,10, masquage -7,27, vers non (établi).
- « Is » (question) : retrait -3,68, masquage -6,66, vers non (établi).
- « ? » (question) : retrait -2,33, masquage -3,99, vers non (établi).
- « light » (contexte) : retrait -2,32, masquage -4,40, vers non (établi).
- « kitchen » (contexte) : retrait -2,30, masquage -5,87, vers non (établi).
- « . » (contexte) : retrait -1,96, masquage -5,10, vers non (établi).
- « the » (question) : retrait -1,42, masquage -3,31, vers non (établi).
- « The » (contexte) : retrait -0,63, masquage -5,02, vers non (établi).
- « is » (contexte) : retrait -0,34, masquage -9,80, vers non (établi).

Contre la réponse non :
- « light » (question) : retrait +2,25, masquage +2,62, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « kitchen » (question) : retrait +1,24, masquage -0,69, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « off », la réponse devient oui (score +8,43). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« off », « on », « Is ») fait reculer le score de +9,48 vers l'autre réponse ; la somme de leurs poids seuls vaut +24,54.
Sur 100 retraits de 3 mots tirés au hasard, 21 font reculer le score au moins autant : p = 0,218.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
