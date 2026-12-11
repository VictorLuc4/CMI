# flight_a

Contexte : « {"flight": "LH-400", "status": "delayed"} »
Question : « Is the flight delayed? »

## Réponse

Le modèle répond **oui** : P(oui) = 99,9 %, score m = z_oui − z_non = +11,36.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 74,1 %, score +1,75.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +9,61, masquage +12,35, vers oui (établi).
- Question entière : retrait +9,44, masquage +11,03, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « delayed » (contexte) : retrait +13,32, masquage +12,69, vers oui (établi).
- « status » (contexte) : retrait +10,30, masquage +4,34, vers oui (établi).
- « delayed » (question) : retrait +7,89, masquage +10,14, vers oui (établi).
- « flight » (contexte) : retrait +2,91, masquage +1,10, vers oui (établi).
- « flight » (question) : retrait +2,69, masquage +1,94, vers oui (établi).
- « Is » (question) : retrait +2,63, masquage +4,89, vers oui (établi).
- « ? » (question) : retrait +1,84, masquage +4,77, vers oui (établi).
- « LH » (contexte) : retrait +1,37, masquage +0,93, vers oui (établi).
- « " » (contexte) : retrait +0,52, masquage +2,70, vers oui (établi).
- « ": » (contexte) : retrait +0,30, masquage +2,21, vers oui (établi).
- « {" » (contexte) : retrait +0,21, masquage +1,75, vers oui (établi).
- « } » (contexte) : retrait +0,18, masquage +3,85, vers oui (établi).
- « 400 » (contexte) : retrait +0,18, masquage +1,14, vers oui (établi).
- « " » (contexte) : retrait +0,12, masquage +0,68, vers oui (établi).
- « " » (contexte) : retrait +0,03, masquage +3,25, vers oui (établi).
- « - » (contexte) : retrait +0,01, masquage +2,16, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « the » (question) : retrait -1,10, masquage +1,49, vers non (incertain).
- « ": » (contexte) : retrait -0,89, masquage +5,13, vers non (incertain).
- « ", » (contexte) : retrait -0,78, masquage +1,97, vers non (incertain).
- « " » (contexte) : retrait -0,33, masquage +3,13, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « delayed », la réponse devient non (score -1,96). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« delayed », « status », « delayed ») fait reculer le score de +12,57 vers l'autre réponse ; la somme de leurs poids seuls vaut +31,51.
Sur 100 retraits de 3 mots tirés au hasard, 14 font reculer le score au moins autant : p = 0,149.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
