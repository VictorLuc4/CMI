# test_result_a

Contexte : « The test result is positive. »
Question : « Is the test result positive? »

## Réponse

Le modèle répond **oui** : P(oui) = 98,6 %, score m = z_oui − z_non = +7,07.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 76,2 %, score +1,94.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +5,13, masquage +7,58, vers oui (établi).
- Question entière : retrait +3,66, masquage +6,19, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « positive » (contexte) : retrait +5,57, masquage +7,90, vers oui (établi).
- « positive » (question) : retrait +5,25, masquage +7,39, vers oui (établi).
- « is » (contexte) : retrait +2,52, masquage +5,30, vers oui (établi).
- « The » (contexte) : retrait +1,74, masquage +4,45, vers oui (établi).
- « test » (question) : retrait +0,32, masquage +0,15, vers oui (établi).
- « the » (question) : retrait +0,15, masquage +1,70, vers oui (établi).
- « result » (question) : retrait +0,06, masquage +2,46, vers oui (établi).

Contre la réponse oui :
- « . » (contexte) : retrait -0,51, masquage -0,73, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « result » (contexte) : retrait -1,39, masquage +3,45, vers non (incertain).
- « test » (contexte) : retrait -0,63, masquage +2,40, vers non (incertain).
- « Is » (question) : retrait -0,25, masquage +0,85, vers non (incertain).
- « ? » (question) : retrait -0,12, masquage +1,80, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « positive », « positive », « is », « The », « test », la réponse devient non (score -0,59). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« positive », « positive », « is ») fait reculer le score de +3,46 vers l'autre réponse ; la somme de leurs poids seuls vaut +13,34.
Sur 100 retraits de 3 mots tirés au hasard, 49 font reculer le score au moins autant : p = 0,495.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
