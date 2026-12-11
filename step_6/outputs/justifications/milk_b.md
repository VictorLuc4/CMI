# milk_b

Contexte : « The milk is sour. »
Question : « Is the milk fresh? »

## Réponse

Le modèle répond **oui** : P(oui) = 95,9 %, score m = z_oui − z_non = +5,24.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 98,2 %, score +6,66.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -1,42, masquage +0,49, vers non (incertain).
- Question entière : retrait -0,19, masquage -0,70, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « Is » (question) : retrait +9,49, masquage +12,23, vers oui (établi).
- « ? » (question) : retrait +7,38, masquage +10,75, vers oui (établi).
- « sour » (contexte) : retrait +2,40, masquage +0,43, vers oui (établi).
- « The » (contexte) : retrait +2,17, masquage +4,50, vers oui (établi).
- « milk » (question) : retrait +1,85, masquage +2,79, vers oui (établi).
- « . » (contexte) : retrait +1,40, masquage +2,53, vers oui (établi).
- « milk » (contexte) : retrait +0,61, masquage +3,00, vers oui (établi).
- « the » (question) : retrait +0,39, masquage +8,83, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « is » (contexte) : retrait -1,74, masquage +7,28, vers non (incertain).
- « fresh » (question) : retrait -0,19, masquage +1,67, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « Is », la réponse devient non (score -4,25). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« Is », « ? », « sour ») fait reculer le score de +1,66 vers l'autre réponse ; la somme de leurs poids seuls vaut +19,26.
Sur 100 retraits de 3 mots tirés au hasard, 51 font reculer le score au moins autant : p = 0,515.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
