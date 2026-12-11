# cancel_a

Contexte : « Please cancel my subscription. »
Question : « Does the customer want to cancel? »

## Réponse

Le modèle répond **oui** : P(oui) = 99,3 %, score m = z_oui − z_non = +8,26.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 10,0 %, score -3,65.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait +11,92, masquage +15,45, vers oui (établi).
- Question entière : retrait +0,34, masquage +4,36, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « cancel » (contexte) : retrait +8,02, masquage +1,55, vers oui (établi).
- « subscription » (contexte) : retrait +5,65, masquage +6,82, vers oui (établi).
- « Does » (question) : retrait +1,81, masquage +1,43, vers oui (établi).
- « Please » (contexte) : retrait +0,88, masquage +1,60, vers oui (établi).
- « cancel » (question) : retrait +0,83, masquage +10,82, vers oui (établi).

Contre la réponse oui :
- « . » (contexte) : retrait -1,20, masquage -1,42, vers non (établi).
- « want » (question) : retrait -1,01, masquage -2,78, vers non (établi).
- « to » (question) : retrait -0,93, masquage -0,10, vers non (établi).
- « customer » (question) : retrait -0,93, masquage -0,64, vers non (établi).
- « ? » (question) : retrait -0,04, masquage -1,7e-04, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « the » (question) : retrait +0,52, masquage -0,99, vers oui (incertain).
- « my » (contexte) : retrait -0,19, masquage +0,49, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « cancel », « subscription », la réponse devient non (score -0,43). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« cancel », « subscription », « Does ») fait reculer le score de +10,70 vers l'autre réponse ; la somme de leurs poids seuls vaut +15,47.
Sur 100 retraits de 3 mots tirés au hasard, 6 font reculer le score au moins autant : p = 0,069.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
