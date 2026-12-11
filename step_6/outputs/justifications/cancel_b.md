# cancel_b

Contexte : « Please renew my subscription. »
Question : « Does the customer want to cancel? »

## Réponse

Le modèle répond **oui** : P(oui) = 55,2 %, score m = z_oui − z_non = +0,35.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 10,0 %, score -3,65.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait +4,00, masquage +7,53, vers oui (établi).
- Question entière : retrait -7,72, masquage -8,26, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « subscription » (contexte) : retrait +4,04, masquage +5,26, vers oui (établi).
- « want » (question) : retrait +3,56, masquage +12,10, vers oui (établi).
- « customer » (question) : retrait +3,00, masquage +3,91, vers oui (établi).
- « to » (question) : retrait +2,08, masquage +5,49, vers oui (établi).
- « . » (contexte) : retrait +0,19, masquage +2,61, vers oui (établi).
- « the » (question) : retrait +0,10, masquage +3,73, vers oui (établi).

Contre la réponse oui :
- « ? » (question) : retrait -8,28, masquage -6,33, vers non (établi).
- « cancel » (question) : retrait -7,98, masquage -5,95, vers non (établi).
- « Please » (contexte) : retrait -4,75, masquage -2,59, vers non (établi).
- « my » (contexte) : retrait -4,75, masquage -8,25, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Does » (question) : retrait -2,25, masquage +4,30, vers non (incertain).
- « renew » (contexte) : retrait +0,10, masquage -6,37, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « subscription », la réponse devient non (score -3,69). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« subscription », « want », « customer ») fait reculer le score de +0,84 vers l'autre réponse ; la somme de leurs poids seuls vaut +10,60.
Sur 100 retraits de 3 mots tirés au hasard, 26 font reculer le score au moins autant : p = 0,267.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
