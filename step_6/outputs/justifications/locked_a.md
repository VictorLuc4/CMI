# locked_a

Contexte : « {"account": "u-9", "locked": true} »
Question : « Is the account locked? »

## Réponse

Le modèle répond **oui** : P(oui) = 79,6 %, score m = z_oui − z_non = +2,26.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 12,1 %, score -3,30.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait +5,57, masquage +7,65, vers oui (établi).
- Question entière : retrait +0,30, masquage +3,26, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « locked » (contexte) : retrait +9,04, masquage +6,48, vers oui (établi).
- « account » (contexte) : retrait +8,12, masquage +7,68, vers oui (établi).
- « Is » (question) : retrait +2,98, masquage +0,55, vers oui (établi).
- « locked » (question) : retrait +2,64, masquage +1,28, vers oui (établi).
- « ", » (contexte) : retrait +2,45, masquage +1,95, vers oui (établi).
- « u » (contexte) : retrait +1,85, masquage +1,19, vers oui (établi).
- « {" » (contexte) : retrait +1,03, masquage +3,48, vers oui (établi).
- « ": » (contexte) : retrait +0,60, masquage +2,76, vers oui (établi).
- « } » (contexte) : retrait +0,24, masquage +1,18, vers oui (établi).
- « true » (contexte) : retrait +0,13, masquage +1,47, vers oui (établi).
- « " » (contexte) : retrait +0,08, masquage +1,72, vers oui (établi).

Contre la réponse oui :
- « account » (question) : retrait -1,34, masquage -1,75, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « the » (question) : retrait +1,65, masquage -1,08, vers oui (incertain).
- « ? » (question) : retrait +1,19, masquage -0,70, vers oui (incertain).
- « - » (contexte) : retrait -0,55, masquage +0,68, vers non (incertain).
- « " » (contexte) : retrait -0,51, masquage +1,03, vers non (incertain).
- « ": » (contexte) : retrait -0,47, masquage +0,57, vers non (incertain).
- « 9 » (contexte) : retrait -0,42, masquage +0,70, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « locked », la réponse devient non (score -6,77). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« locked », « account », « Is ») fait reculer le score de +4,17 vers l'autre réponse ; la somme de leurs poids seuls vaut +20,13.
Sur 100 retraits de 3 mots tirés au hasard, 36 font reculer le score au moins autant : p = 0,366.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
