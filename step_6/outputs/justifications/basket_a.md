# basket_a

Contexte : « There are no apples in the basket. »
Question : « Is the basket empty? »

## Réponse

Le modèle répond **non** : P(oui) = 49,5 %, score m = z_oui − z_non = -0,03.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 97,2 %, score +5,90.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -5,94, masquage -2,88, vers non (établi).
- Question entière : retrait -1,43, masquage +1,75, vers non (incertain).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « apples » (contexte) : retrait -1,76, masquage -2,43, vers non (établi).
- « basket » (question) : retrait -1,31, masquage -1,65, vers non (établi).
- « are » (contexte) : retrait -1,25, masquage -0,37, vers non (établi).
- « in » (contexte) : retrait -0,92, masquage -3,63, vers non (établi).
- « ? » (question) : retrait -0,65, masquage -1,18, vers non (établi).
- « Is » (question) : retrait -0,51, masquage -1,09, vers non (établi).
- « the » (question) : retrait -0,34, masquage -1,46, vers non (établi).

Contre la réponse non :
- « basket » (contexte) : retrait +0,76, masquage +0,84, vers oui (établi).
- « There » (contexte) : retrait +0,30, masquage +0,96, vers oui (établi).
- « empty » (question) : retrait +0,27, masquage +1,89, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « no » (contexte) : retrait -0,83, masquage +0,74, vers non (incertain).
- « . » (contexte) : retrait +0,39, masquage -1,48, vers oui (incertain).
- « the » (contexte) : retrait +0,18, masquage -0,60, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « apples », la réponse devient oui (score +1,72). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« apples », « basket », « are ») fait reculer le score de -2,20 vers l'autre réponse ; la somme de leurs poids seuls vaut +4,32.
Sur 100 retraits de 3 mots tirés au hasard, 88 font reculer le score au moins autant : p = 0,881.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
