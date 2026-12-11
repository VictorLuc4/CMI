# fridge_b

Contexte : « The fridge is empty. »
Question : « Is there food in the fridge? »

## Réponse

Le modèle répond **oui** : P(oui) = 98,0 %, score m = z_oui − z_non = +6,45.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 99,3 %, score +8,15.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -1,70, masquage -0,47, vers non (établi).
- Question entière : retrait -1,15, masquage +0,11, vers non (incertain).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « in » (question) : retrait +5,37, masquage +5,04, vers oui (établi).
- « fridge » (contexte) : retrait +2,66, masquage +4,73, vers oui (établi).
- « fridge » (question) : retrait +2,59, masquage +3,16, vers oui (établi).
- « Is » (question) : retrait +2,45, masquage +1,82, vers oui (établi).
- « food » (question) : retrait +2,40, masquage +2,49, vers oui (établi).
- « there » (question) : retrait +1,50, masquage +3,16, vers oui (établi).
- « . » (contexte) : retrait +0,80, masquage +1,33, vers oui (établi).
- « is » (contexte) : retrait +0,76, masquage +0,81, vers oui (établi).
- « ? » (question) : retrait +0,63, masquage +1,34, vers oui (établi).
- « the » (question) : retrait +0,09, masquage +4,28, vers oui (établi).

Contre la réponse oui :
- « The » (contexte) : retrait -0,97, masquage -0,67, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « empty » (contexte) : retrait -0,27, masquage +0,32, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « in », « fridge », « fridge », « Is », la réponse devient non (score -1,23). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« in », « fridge », « fridge ») fait reculer le score de +4,49 vers l'autre réponse ; la somme de leurs poids seuls vaut +10,61.
Sur 100 retraits de 3 mots tirés au hasard, 14 font reculer le score au moins autant : p = 0,149.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
