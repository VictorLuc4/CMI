# pet_a

Contexte : « Tom has a dog. »
Question : « Does Tom have a dog? »

## Réponse

Le modèle répond **oui** : P(oui) = 98,3 %, score m = z_oui − z_non = +6,81.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 95,0 %, score +4,92.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +1,89, masquage +1,99, vers oui (établi).
- Question entière : retrait +2,21, masquage +5,89, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « dog » (contexte) : retrait +2,31, masquage +3,38, vers oui (établi).
- « dog » (question) : retrait +2,05, masquage +2,82, vers oui (établi).
- « has » (contexte) : retrait +1,97, masquage +4,40, vers oui (établi).
- « Tom » (contexte) : retrait +1,33, masquage +4,32, vers oui (établi).
- « a » (contexte) : retrait +1,28, masquage +1,59, vers oui (établi).
- « a » (question) : retrait +0,58, masquage +0,42, vers oui (établi).
- « Tom » (question) : retrait +0,42, masquage +5,55, vers oui (établi).
- « have » (question) : retrait +0,07, masquage +5,02, vers oui (établi).

Contre la réponse oui :
- « . » (contexte) : retrait -0,76, masquage -1,31, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Does » (question) : retrait -0,72, masquage +10,26, vers non (incertain).
- « ? » (question) : retrait -0,36, masquage +1,44, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « dog », « dog », « has », la réponse devient non (score -0,75). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« dog », « dog », « has ») fait reculer le score de +7,56 vers l'autre réponse ; la somme de leurs poids seuls vaut +6,33.
Sur 100 retraits de 3 mots tirés au hasard, 3 font reculer le score au moins autant : p = 0,040.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
