# fridge_a

Contexte : « The fridge is full. »
Question : « Is there food in the fridge? »

## Réponse

Le modèle répond **oui** : P(oui) = 94,8 %, score m = z_oui − z_non = +4,85.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 99,3 %, score +8,15.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -3,30, masquage -2,07, vers non (établi).
- Question entière : retrait -0,98, masquage +2,60, vers non (incertain).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « in » (question) : retrait +3,12, masquage +0,11, vers oui (établi).
- « fridge » (question) : retrait +2,51, masquage +2,31, vers oui (établi).
- « fridge » (contexte) : retrait +2,27, masquage +3,31, vers oui (établi).
- « there » (question) : retrait +2,08, masquage +3,26, vers oui (établi).
- « food » (question) : retrait +1,04, masquage +4,91, vers oui (établi).

Contre la réponse oui :
- « full » (contexte) : retrait -1,87, masquage -1,28, vers non (établi).
- « The » (contexte) : retrait -1,56, masquage -1,30, vers non (établi).
- « ? » (question) : retrait -0,46, masquage -0,91, vers non (établi).
- « Is » (question) : retrait -0,32, masquage -0,02, vers non (établi).
- « is » (contexte) : retrait -0,28, masquage -1,56, vers non (établi).
- « . » (contexte) : retrait -0,02, masquage -3,04, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « the » (question) : retrait +1,40, masquage -0,72, vers oui (incertain).

## Bascule

Retirer les 5 mots qui soutiennent la réponse (« in », « fridge », « fridge », « there », « food ») ne la fait pas changer (score final +1,67).

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« in », « fridge », « fridge ») fait reculer le score de +4,57 vers l'autre réponse ; la somme de leurs poids seuls vaut +7,90.
Sur 100 retraits de 3 mots tirés au hasard, 6 font reculer le score au moins autant : p = 0,069.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
