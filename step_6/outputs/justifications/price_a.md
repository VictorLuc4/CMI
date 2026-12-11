# price_a

Contexte : « The room costs 50 dollars. »
Question : « Does the room cost less than 100 dollars? »

## Réponse

Le modèle répond **oui** : P(oui) = 60,4 %, score m = z_oui − z_non = +0,70.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 93,2 %, score +4,36.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -3,66, masquage +0,21, vers non (incertain).
- Question entière : retrait -1,57, masquage +1,45, vers non (incertain).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « Does » (question) : retrait +1,11, masquage +1,01, vers oui (établi).
- « dollars » (question) : retrait +0,54, masquage +1,23, vers oui (établi).
- « than » (question) : retrait +0,34, masquage +0,23, vers oui (établi).
- « room » (question) : retrait +0,24, masquage +0,39, vers oui (établi).
- « dollars » (contexte) : retrait +7,0e-03, masquage +0,28, vers oui (établi).

Contre la réponse oui :
- « costs » (contexte) : retrait -0,98, masquage -0,31, vers non (établi).
- « ? » (question) : retrait -0,94, masquage -0,64, vers non (établi).
- « 50 » (contexte) : retrait -0,75, masquage -0,71, vers non (établi).
- « The » (contexte) : retrait -0,34, masquage -0,61, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « less » (question) : retrait +1,22, masquage -0,66, vers oui (incertain).
- « the » (question) : retrait -0,80, masquage +1,73, vers non (incertain).
- « cost » (question) : retrait +0,62, masquage -0,72, vers oui (incertain).
- « room » (contexte) : retrait +0,53, masquage -0,82, vers oui (incertain).
- « 100 » (question) : retrait +0,45, masquage -1,41, vers oui (incertain).
- « . » (contexte) : retrait +0,23, masquage -0,10, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « Does », la réponse devient non (score -0,41). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« Does », « dollars », « than ») fait reculer le score de -0,06 vers l'autre réponse ; la somme de leurs poids seuls vaut +1,99.
Sur 100 retraits de 3 mots tirés au hasard, 69 font reculer le score au moins autant : p = 0,693.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
