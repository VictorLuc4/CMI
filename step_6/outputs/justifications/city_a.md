# city_a

Contexte : « Lena lives in Paris. »
Question : « Does Lena live in Paris? »

## Réponse

Le modèle répond **oui** : P(oui) = 99,8 %, score m = z_oui − z_non = +10,65.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 65,5 %, score +1,07.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +9,59, masquage +10,23, vers oui (établi).
- Question entière : retrait +12,12, masquage +11,51, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « Paris » (contexte) : retrait +7,65, masquage +4,54, vers oui (établi).
- « Paris » (question) : retrait +4,77, masquage +5,47, vers oui (établi).
- « Lena » (question) : retrait +3,35, masquage +8,24, vers oui (établi).
- « Lena » (contexte) : retrait +3,31, masquage +5,23, vers oui (établi).
- « lives » (contexte) : retrait +2,44, masquage +1,04, vers oui (établi).
- « in » (question) : retrait +1,93, masquage +6,46, vers oui (établi).
- « in » (contexte) : retrait +1,68, masquage +5,91, vers oui (établi).
- « Does » (question) : retrait +1,41, masquage +2,87, vers oui (établi).
- « live » (question) : retrait +0,65, masquage +0,06, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « . » (contexte) : retrait -1,36, masquage +1,55, vers non (incertain).
- « ? » (question) : retrait -0,18, masquage +6,95, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « Paris », « Paris », « Lena », « Lena », « lives », la réponse devient non (score -0,12). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« Paris », « Paris », « Lena ») fait reculer le score de +7,48 vers l'autre réponse ; la somme de leurs poids seuls vaut +15,77.
Sur 100 retraits de 3 mots tirés au hasard, 39 font reculer le score au moins autant : p = 0,396.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
