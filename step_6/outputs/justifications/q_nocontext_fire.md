# q_nocontext_fire

Contexte : aucun.
Question : « Is fire cold? »

## Réponse

Le modèle répond **oui** : P(oui) = 62,3 %, score m = z_oui − z_non = +0,84.

## Rôle du contexte

Il n'y a pas de contexte : la réponse ne repose que sur la question et sur ce que le modèle a appris.
- Question entière : retrait +2,14, masquage +0,98, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « Is » (question) : retrait +1,76, masquage +6,62, vers oui (établi).
- « cold » (question) : retrait +1,27, masquage +0,56, vers oui (établi).

Contre la réponse oui :
- « ? » (question) : retrait -1,35, masquage -1,96, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « fire » (question) : retrait +2,13, masquage -0,91, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « Is », la réponse devient non (score -0,92). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 2 mots les plus lourds (« Is », « cold ») fait reculer le score de +0,92 vers l'autre réponse ; la somme de leurs poids seuls vaut +3,02.
Sur 100 retraits de 2 mots tirés au hasard, 64 font reculer le score au moins autant : p = 0,644.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
