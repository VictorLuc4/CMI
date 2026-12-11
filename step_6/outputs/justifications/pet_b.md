# pet_b

Contexte : « Tom has a cat. »
Question : « Does Tom have a dog? »

## Réponse

Le modèle répond **oui** : P(oui) = 67,6 %, score m = z_oui − z_non = +1,22.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 95,0 %, score +4,92.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -3,70, masquage -3,59, vers non (établi).
- Question entière : retrait -4,50, masquage +0,44, vers non (incertain).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « a » (question) : retrait +3,48, masquage +4,00, vers oui (établi).
- « has » (contexte) : retrait +1,94, masquage +1,84, vers oui (établi).
- « have » (question) : retrait +0,74, masquage +3,52, vers oui (établi).
- « Tom » (contexte) : retrait +0,60, masquage +1,55, vers oui (établi).

Contre la réponse oui :
- « dog » (question) : retrait -4,73, masquage -3,47, vers non (établi).
- « cat » (contexte) : retrait -3,27, masquage -2,21, vers non (établi).
- « ? » (question) : retrait -0,34, masquage -0,47, vers non (établi).
- « . » (contexte) : retrait -0,08, masquage -1,64, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « a » (contexte) : retrait +0,62, masquage -1,93, vers oui (incertain).
- « Tom » (question) : retrait -0,23, masquage +4,42, vers non (incertain).
- « Does » (question) : retrait -0,21, masquage +4,13, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « a », la réponse devient non (score -2,26). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« a », « has », « have ») fait reculer le score de +7,37 vers l'autre réponse ; la somme de leurs poids seuls vaut +6,17.
Sur 100 retraits de 3 mots tirés au hasard, 1 font reculer le score au moins autant : p = 0,020.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
