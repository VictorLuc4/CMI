# test_result_b

Contexte : « The test result is negative. »
Question : « Is the test result positive? »

## Réponse

Le modèle répond **non** : P(oui) = 0,4 %, score m = z_oui − z_non = -9,02.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 76,2 %, score +1,94.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -10,96, masquage -8,51, vers non (établi).
- Question entière : retrait -8,90, masquage -8,48, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « negative » (contexte) : retrait -10,51, masquage -8,19, vers non (établi).
- « positive » (question) : retrait -9,20, masquage -6,56, vers non (établi).
- « test » (question) : retrait -8,09, masquage -4,21, vers non (établi).
- « test » (contexte) : retrait -6,54, masquage -7,43, vers non (établi).
- « ? » (question) : retrait -5,95, masquage -5,74, vers non (établi).
- « Is » (question) : retrait -5,54, masquage -1,55, vers non (établi).
- « is » (contexte) : retrait -4,86, masquage -9,26, vers non (établi).
- « . » (contexte) : retrait -4,73, masquage -4,76, vers non (établi).
- « result » (question) : retrait -4,26, masquage -6,72, vers non (établi).
- « The » (contexte) : retrait -3,80, masquage -6,31, vers non (établi).
- « the » (question) : retrait -1,79, masquage -2,07, vers non (établi).
- « result » (contexte) : retrait -1,56, masquage -4,10, vers non (établi).

Contre la réponse non :
- aucun mot.

## Éléments incertains

Aucun : pour chaque mot, les deux références s'accordent ou l'effet est nul.

## Bascule

En retirant, du plus lourd au plus léger, « negative », la réponse devient oui (score +1,50). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« negative », « positive », « test ») fait reculer le score de +7,84 vers l'autre réponse ; la somme de leurs poids seuls vaut +27,81.
Sur 100 retraits de 3 mots tirés au hasard, 77 font reculer le score au moins autant : p = 0,772.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
