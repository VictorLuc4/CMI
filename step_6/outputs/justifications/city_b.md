# city_b

Contexte : « Lena lives in Rome. »
Question : « Does Lena live in Paris? »

## Réponse

Le modèle répond **oui** : P(oui) = 52,0 %, score m = z_oui − z_non = +0,13.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 65,5 %, score +1,07.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -0,94, masquage -0,29, vers non (établi).
- Question entière : retrait +4,18, masquage +2,55, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « lives » (contexte) : retrait +6,22, masquage +5,30, vers oui (établi).
- « Lena » (contexte) : retrait +3,13, masquage +4,70, vers oui (établi).
- « Lena » (question) : retrait +0,76, masquage +3,11, vers oui (établi).

Contre la réponse oui :
- « Paris » (question) : retrait -4,24, masquage -4,13, vers non (établi).
- « Rome » (contexte) : retrait -2,88, masquage -5,99, vers non (établi).
- « Does » (question) : retrait -1,08, masquage -0,21, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « in » (contexte) : retrait +5,91, masquage -2,64, vers oui (incertain).
- « . » (contexte) : retrait +3,31, masquage -0,72, vers oui (incertain).
- « in » (question) : retrait +2,12, masquage -0,71, vers oui (incertain).
- « ? » (question) : retrait -0,57, masquage +0,30, vers non (incertain).
- « live » (question) : retrait -0,21, masquage +5,06, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « lives », la réponse devient non (score -6,09). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« lives », « Lena », « Lena ») fait reculer le score de +0,91 vers l'autre réponse ; la somme de leurs poids seuls vaut +10,11.
Sur 100 retraits de 3 mots tirés au hasard, 54 font reculer le score au moins autant : p = 0,545.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
