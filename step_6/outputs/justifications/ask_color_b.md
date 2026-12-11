# ask_color_b

Contexte : « The car is red. »
Question : « Is the car blue? »

## Réponse

Le modèle répond **oui** : P(oui) = 66,3 %, score m = z_oui − z_non = +1,13.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 60,8 %, score +0,73.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +0,40, masquage +1,24, vers oui (établi).
- Question entière : retrait -5,79, masquage -0,16, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « car » (contexte) : retrait +2,95, masquage +0,23, vers oui (établi).
- « is » (contexte) : retrait +2,52, masquage +1,18, vers oui (établi).
- « red » (contexte) : retrait +1,59, masquage +3,53, vers oui (établi).
- « ? » (question) : retrait +1,44, masquage +1,03, vers oui (établi).
- « Is » (question) : retrait +1,25, masquage +4,41, vers oui (établi).
- « . » (contexte) : retrait +0,34, masquage +1,26, vers oui (établi).

Contre la réponse oui :
- « The » (contexte) : retrait -1,43, masquage -3,23, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « blue » (question) : retrait -4,03, masquage +0,33, vers non (incertain).
- « the » (question) : retrait -1,62, masquage +4,14, vers non (incertain).
- « car » (question) : retrait -0,37, masquage +2,75, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « car », la réponse devient non (score -1,83). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« car », « is », « red ») fait reculer le score de +2,13 vers l'autre réponse ; la somme de leurs poids seuls vaut +7,07.
Sur 100 retraits de 3 mots tirés au hasard, 22 font reculer le score au moins autant : p = 0,228.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
