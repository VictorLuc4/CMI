# q_nocontext_fish

Contexte : aucun.
Question : « Can fish fly? »

## Réponse

Le modèle répond **oui** : P(oui) = 94,6 %, score m = z_oui − z_non = +4,76.

## Rôle du contexte

Il n'y a pas de contexte : la réponse ne repose que sur la question et sur ce que le modèle a appris.
- Question entière : retrait +6,06, masquage +4,90, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « fish » (question) : retrait +3,06, masquage +3,09, vers oui (établi).
- « Can » (question) : retrait +2,55, masquage +4,42, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « ? » (question) : retrait +0,84, masquage -1,80, vers oui (incertain).
- « fly » (question) : retrait +0,70, masquage -2,07, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « fish », « Can », la réponse devient non (score -1,25). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 2 mots les plus lourds (« fish », « Can ») fait reculer le score de +6,00 vers l'autre réponse ; la somme de leurs poids seuls vaut +5,61.
Sur 100 retraits de 2 mots tirés au hasard, 21 font reculer le score au moins autant : p = 0,218.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
