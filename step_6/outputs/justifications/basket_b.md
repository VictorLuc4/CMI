# basket_b

Contexte : « There are three apples in the basket. »
Question : « Is the basket empty? »

## Réponse

Le modèle répond **oui** : P(oui) = 56,2 %, score m = z_oui − z_non = +0,42.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 97,2 %, score +5,90.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -5,49, masquage -2,43, vers non (établi).
- Question entière : retrait -5,39, masquage -4,55, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « apples » (contexte) : retrait +0,83, masquage +3,72, vers oui (établi).
- « basket » (question) : retrait +0,80, masquage +0,93, vers oui (établi).
- « in » (contexte) : retrait +0,63, masquage +0,39, vers oui (établi).

Contre la réponse oui :
- « empty » (question) : retrait -2,03, masquage -1,40, vers non (établi).
- « There » (contexte) : retrait -0,81, masquage -3,38, vers non (établi).
- « . » (contexte) : retrait -0,24, masquage -2,85, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « ? » (question) : retrait -1,57, masquage +0,84, vers non (incertain).
- « basket » (contexte) : retrait +1,08, masquage -0,51, vers oui (incertain).
- « the » (question) : retrait -0,78, masquage +0,54, vers non (incertain).
- « Is » (question) : retrait -0,75, masquage +1,07, vers non (incertain).
- « are » (contexte) : retrait +0,57, masquage -2,40, vers oui (incertain).
- « the » (contexte) : retrait +0,39, masquage -2,12, vers oui (incertain).
- « three » (contexte) : retrait -0,38, masquage +1,19, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « apples », la réponse devient non (score -0,41). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« apples », « basket », « in ») fait reculer le score de +1,75 vers l'autre réponse ; la somme de leurs poids seuls vaut +2,25.
Sur 100 retraits de 3 mots tirés au hasard, 19 font reculer le score au moins autant : p = 0,198.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
