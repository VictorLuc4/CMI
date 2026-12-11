# refund_b

Contexte : « The ticket cannot be refunded. »
Question : « Can the ticket be refunded? »

## Réponse

Le modèle répond **non** : P(oui) = 5,0 %, score m = z_oui − z_non = -4,91.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 34,0 %, score -1,10.
Le modèle répondrait donc déjà non sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -3,81, masquage -1,36, vers non (établi).
- Question entière : retrait -8,29, masquage -4,60, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « cannot » (contexte) : retrait -8,81, masquage -8,20, vers non (établi).
- « refunded » (question) : retrait -4,72, masquage -6,35, vers non (établi).
- « be » (question) : retrait -4,72, masquage -3,98, vers non (établi).
- « Can » (question) : retrait -4,63, masquage -3,74, vers non (établi).
- « be » (contexte) : retrait -2,41, masquage -4,20, vers non (établi).
- « refunded » (contexte) : retrait -1,04, masquage -1,59, vers non (établi).

Contre la réponse non :
- « ticket » (contexte) : retrait +0,06, masquage +0,43, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « The » (contexte) : retrait -2,94, masquage +0,99, vers non (incertain).
- « the » (question) : retrait +1,32, masquage -0,96, vers oui (incertain).
- « ? » (question) : retrait +0,76, masquage -1,51, vers oui (incertain).
- « . » (contexte) : retrait -0,30, masquage +1,18, vers non (incertain).
- « ticket » (question) : retrait +0,16, masquage -1,84, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « cannot », la réponse devient oui (score +3,90). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« cannot », « refunded », « be ») fait reculer le score de +5,89 vers l'autre réponse ; la somme de leurs poids seuls vaut +18,26.
Sur 100 retraits de 3 mots tirés au hasard, 25 font reculer le score au moins autant : p = 0,257.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
