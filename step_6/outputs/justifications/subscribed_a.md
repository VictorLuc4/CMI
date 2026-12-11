# subscribed_a

Contexte : « {"user": "u-31", "subscribed": true} »
Question : « Is the user subscribed? »

## Réponse

Le modèle répond **oui** : P(oui) = 50,9 %, score m = z_oui − z_non = +0,06.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 25,5 %, score -1,79.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait +1,85, masquage +1,28, vers oui (établi).
- Question entière : retrait +4,60, masquage +1,28, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « user » (question) : retrait +6,47, masquage +0,06, vers oui (établi).
- « subscribed » (question) : retrait +5,39, masquage +3,32, vers oui (établi).
- « ? » (question) : retrait +5,29, masquage +1,33, vers oui (établi).
- « subscribed » (contexte) : retrait +1,65, masquage +0,71, vers oui (établi).

Contre la réponse oui :
- « ", » (contexte) : retrait -3,85, masquage -6,43, vers non (établi).
- « 31 » (contexte) : retrait -3,31, masquage -3,95, vers non (établi).
- « ": » (contexte) : retrait -2,63, masquage -3,95, vers non (établi).
- « - » (contexte) : retrait -2,50, masquage -3,33, vers non (établi).
- « the » (question) : retrait -1,57, masquage -4,76, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « true » (contexte) : retrait +6,59, masquage -1,62, vers oui (incertain).
- « " » (contexte) : retrait +5,02, masquage -4,03, vers oui (incertain).
- « {" » (contexte) : retrait -2,49, masquage +2,59, vers non (incertain).
- « " » (contexte) : retrait +1,91, masquage -1,26, vers oui (incertain).
- « } » (contexte) : retrait +1,27, masquage -2,60, vers oui (incertain).
- « u » (contexte) : retrait +0,50, masquage -2,59, vers oui (incertain).
- « Is » (question) : retrait -0,50, masquage +2,44, vers non (incertain).
- « user » (contexte) : retrait +0,46, masquage -1,18, vers oui (incertain).
- « ": » (contexte) : retrait +0,43, masquage -3,88, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « user », la réponse devient non (score -6,41). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« user », « subscribed », « ? ») fait reculer le score de +4,81 vers l'autre réponse ; la somme de leurs poids seuls vaut +17,15.
Sur 100 retraits de 3 mots tirés au hasard, 15 font reculer le score au moins autant : p = 0,158.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
