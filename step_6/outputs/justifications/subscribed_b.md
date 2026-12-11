# subscribed_b

Contexte : « {"user": "u-31", "subscribed": false} »
Question : « Is the user subscribed? »

## Réponse

Le modèle répond **non** : P(oui) = 6,4 %, score m = z_oui − z_non = -4,48.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 25,5 %, score -1,79.
Le modèle répondrait donc déjà non sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -2,70, masquage -3,26, vers non (établi).
- Question entière : retrait +4,31, masquage -3,10, vers oui (incertain).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « ", » (contexte) : retrait -4,10, masquage -2,08, vers non (établi).
- « 31 » (contexte) : retrait -3,00, masquage -3,05, vers non (établi).
- « ": » (contexte) : retrait -2,20, masquage -0,87, vers non (établi).
- « " » (contexte) : retrait -1,48, masquage -0,84, vers non (établi).
- « subscribed » (contexte) : retrait -1,44, masquage -1,65, vers non (établi).
- « - » (contexte) : retrait -0,77, masquage -2,08, vers non (établi).
- « " » (contexte) : retrait -0,68, masquage -0,89, vers non (établi).

Contre la réponse non :
- « subscribed » (question) : retrait +4,72, masquage +5,24, vers oui (établi).
- « ? » (question) : retrait +1,77, masquage +3,68, vers oui (établi).
- « user » (question) : retrait +1,54, masquage +2,26, vers oui (établi).
- « Is » (question) : retrait +1,36, masquage +2,72, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « user » (contexte) : retrait +2,87, masquage -0,08, vers oui (incertain).
- « false » (contexte) : retrait +2,05, masquage -6,16, vers oui (incertain).
- « } » (contexte) : retrait +1,74, masquage -5,14, vers oui (incertain).
- « ": » (contexte) : retrait +1,55, masquage -3,57, vers oui (incertain).
- « {" » (contexte) : retrait -1,41, masquage +1,36, vers non (incertain).
- « the » (question) : retrait -1,18, masquage +0,87, vers non (incertain).
- « u » (contexte) : retrait +0,11, masquage -1,13, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « ", », « 31 », « ": », la réponse devient oui (score +0,06). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« ", », « 31 », « ": ») fait reculer le score de +4,54 vers l'autre réponse ; la somme de leurs poids seuls vaut +9,29.
Sur 100 retraits de 3 mots tirés au hasard, 5 font reculer le score au moins autant : p = 0,059.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
