# order_a

Contexte : « {"order": "A-17", "status": "shipped"} »
Question : « Has the order been shipped? »

## Réponse

Le modèle répond **oui** : P(oui) = 99,7 %, score m = z_oui − z_non = +9,65.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 91,1 %, score +3,88.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +5,77, masquage +9,44, vers oui (établi).
- Question entière : retrait +6,44, masquage +8,60, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « status » (contexte) : retrait +10,02, masquage +1,35, vers oui (établi).
- « shipped » (contexte) : retrait +8,60, masquage +7,96, vers oui (établi).
- « Has » (question) : retrait +7,54, masquage +7,13, vers oui (établi).
- « ? » (question) : retrait +4,79, masquage +3,30, vers oui (établi).
- « ": » (contexte) : retrait +2,08, masquage +4,97, vers oui (établi).
- « " » (contexte) : retrait +1,68, masquage +5,78, vers oui (établi).
- « order » (question) : retrait +1,67, masquage +2,83, vers oui (établi).
- « } » (contexte) : retrait +1,42, masquage +3,69, vers oui (établi).
- « shipped » (question) : retrait +1,33, masquage +3,83, vers oui (établi).
- « the » (question) : retrait +1,32, masquage +2,87, vers oui (établi).
- « been » (question) : retrait +1,26, masquage +4,86, vers oui (établi).
- « A » (contexte) : retrait +0,92, masquage +1,61, vers oui (établi).
- « ", » (contexte) : retrait +0,35, masquage +2,45, vers oui (établi).
- « order » (contexte) : retrait +0,25, masquage +4,99, vers oui (établi).
- « ": » (contexte) : retrait +0,18, masquage +5,71, vers oui (établi).
- « " » (contexte) : retrait +0,03, masquage +1,81, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « {" » (contexte) : retrait -4,24, masquage +4,41, vers non (incertain).
- « " » (contexte) : retrait -0,85, masquage +1,81, vers non (incertain).
- « " » (contexte) : retrait +0,41, masquage -0,54, vers oui (incertain).
- « 17 » (contexte) : retrait -0,35, masquage +2,73, vers non (incertain).
- « - » (contexte) : retrait -0,31, masquage +1,73, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « status », la réponse devient non (score -0,37). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« status », « shipped », « Has ») fait reculer le score de +10,47 vers l'autre réponse ; la somme de leurs poids seuls vaut +26,16.
Sur 100 retraits de 3 mots tirés au hasard, 9 font reculer le score au moins autant : p = 0,099.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
