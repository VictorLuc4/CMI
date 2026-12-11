# charging_b

Contexte : « {"device": "phone", "charging": false} »
Question : « Is the phone charging? »

## Réponse

Le modèle répond **non** : P(oui) = 7,9 %, score m = z_oui − z_non = -4,09.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 76,7 %, score +1,98.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -6,07, masquage -2,47, vers non (établi).
- Question entière : retrait -6,58, masquage -4,12, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « false » (contexte) : retrait -6,78, masquage -8,68, vers non (établi).
- « the » (question) : retrait -3,95, masquage -2,13, vers non (établi).
- « charging » (question) : retrait -3,74, masquage -4,78, vers non (établi).
- « Is » (question) : retrait -2,80, masquage -6,43, vers non (établi).
- « ? » (question) : retrait -2,42, masquage -2,23, vers non (établi).
- « ": » (contexte) : retrait -2,19, masquage -1,55, vers non (établi).
- « } » (contexte) : retrait -1,87, masquage -6,69, vers non (établi).
- « charging » (contexte) : retrait -1,79, masquage -2,46, vers non (établi).
- « " » (contexte) : retrait -1,67, masquage -5,01, vers non (établi).
- « phone » (contexte) : retrait -1,45, masquage -0,40, vers non (établi).
- « " » (contexte) : retrait -0,98, masquage -2,26, vers non (établi).
- « {" » (contexte) : retrait -0,64, masquage -2,77, vers non (établi).
- « ", » (contexte) : retrait -0,27, masquage -3,00, vers non (établi).

Contre la réponse non :
- « device » (contexte) : retrait +1,70, masquage +1,73, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « ": » (contexte) : retrait +1,03, masquage -7,15, vers oui (incertain).
- « phone » (question) : retrait -0,99, masquage +1,69, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « false », la réponse devient oui (score +2,70). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« false », « the », « charging ») fait reculer le score de +5,08 vers l'autre réponse ; la somme de leurs poids seuls vaut +14,48.
Sur 100 retraits de 3 mots tirés au hasard, 33 font reculer le score au moins autant : p = 0,337.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
