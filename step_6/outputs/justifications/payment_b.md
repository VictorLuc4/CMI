# payment_b

Contexte : « The payment was rejected. »
Question : « Was the payment approved? »

## Réponse

Le modèle répond **non** : P(oui) = 0,8 %, score m = z_oui − z_non = -7,98.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 85,7 %, score +2,99.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -10,97, masquage -5,30, vers non (établi).
- Question entière : retrait -6,75, masquage -3,31, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « rejected » (contexte) : retrait -9,85, masquage -11,35, vers non (établi).
- « approved » (question) : retrait -6,51, masquage -6,92, vers non (établi).
- « payment » (question) : retrait -4,08, masquage -1,47, vers non (établi).
- « . » (contexte) : retrait -3,53, masquage -0,09, vers non (établi).

Contre la réponse non :
- « ? » (question) : retrait +0,06, masquage +2,40, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Was » (question) : retrait -4,16, masquage +2,49, vers non (incertain).
- « The » (contexte) : retrait -3,76, masquage +1,33, vers non (incertain).
- « was » (contexte) : retrait -1,88, masquage +0,61, vers non (incertain).
- « the » (question) : retrait -0,88, masquage +7,33, vers non (incertain).
- « payment » (contexte) : retrait -0,33, masquage +1,85, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « rejected », la réponse devient oui (score +1,87). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« rejected », « approved », « payment ») fait reculer le score de +7,86 vers l'autre réponse ; la somme de leurs poids seuls vaut +20,44.
Sur 100 retraits de 3 mots tirés au hasard, 18 font reculer le score au moins autant : p = 0,188.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
