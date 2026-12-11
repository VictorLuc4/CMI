# refund_a

Contexte : « The ticket can be refunded. »
Question : « Can the ticket be refunded? »

## Réponse

Le modèle répond **oui** : P(oui) = 97,7 %, score m = z_oui − z_non = +6,25.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 34,0 %, score -1,10.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait +7,36, masquage +9,80, vers oui (établi).
- Question entière : retrait +6,53, masquage +8,83, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « ticket » (contexte) : retrait +5,68, masquage +3,33, vers oui (établi).
- « refunded » (contexte) : retrait +5,41, masquage +6,85, vers oui (établi).
- « can » (contexte) : retrait +2,35, masquage +2,96, vers oui (établi).
- « Can » (question) : retrait +2,17, masquage +3,32, vers oui (établi).
- « ticket » (question) : retrait +1,99, masquage +3,66, vers oui (établi).
- « refunded » (question) : retrait +1,69, masquage +6,07, vers oui (établi).
- « be » (question) : retrait +1,27, masquage +1,38, vers oui (établi).
- « the » (question) : retrait +0,78, masquage +0,73, vers oui (établi).

Contre la réponse oui :
- « . » (contexte) : retrait -0,84, masquage -0,34, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « be » (contexte) : retrait -2,33, masquage +0,28, vers non (incertain).
- « The » (contexte) : retrait -0,27, masquage +4,03, vers non (incertain).
- « ? » (question) : retrait -6,4e-03, masquage +1,24, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « ticket », « refunded », la réponse devient non (score -3,53). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« ticket », « refunded », « can ») fait reculer le score de +12,27 vers l'autre réponse ; la somme de leurs poids seuls vaut +13,44.
Sur 100 retraits de 3 mots tirés au hasard, 2 font reculer le score au moins autant : p = 0,030.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
