# door_b

Contexte : « The door is closed. »
Question : « Is the door open? »

## Réponse

Le modèle répond **oui** : P(oui) = 92,6 %, score m = z_oui − z_non = +4,21.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 97,7 %, score +6,22.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -2,02, masquage +1,39, vers non (incertain).
- Question entière : retrait -3,67, masquage -0,73, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « door » (contexte) : retrait +3,90, masquage +6,89, vers oui (établi).
- « Is » (question) : retrait +3,56, masquage +0,25, vers oui (établi).
- « is » (contexte) : retrait +2,16, masquage +0,04, vers oui (établi).
- « . » (contexte) : retrait +1,84, masquage +7,14, vers oui (établi).

Contre la réponse oui :
- « closed » (contexte) : retrait -2,41, masquage -1,87, vers non (établi).
- « open » (question) : retrait -1,22, masquage -0,29, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « door » (question) : retrait -1,79, masquage +2,40, vers non (incertain).
- « The » (contexte) : retrait -1,31, masquage +1,23, vers non (incertain).
- « ? » (question) : retrait -0,08, masquage +2,97, vers non (incertain).
- « the » (question) : retrait -2,7e-04, masquage +7,25, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « door », « Is », la réponse devient non (score -0,55). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« door », « Is », « is ») fait reculer le score de +4,13 vers l'autre réponse ; la somme de leurs poids seuls vaut +9,62.
Sur 100 retraits de 3 mots tirés au hasard, 9 font reculer le score au moins autant : p = 0,099.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
