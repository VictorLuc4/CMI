# q_nocontext_paris

Contexte : aucun.
Question : « Is Paris the capital of France? »

## Réponse

Le modèle répond **oui** : P(oui) = 94,0 %, score m = z_oui − z_non = +4,58.

## Rôle du contexte

Il n'y a pas de contexte : la réponse ne repose que sur la question et sur ce que le modèle a appris.
- Question entière : retrait +5,89, masquage +4,96, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « Paris » (question) : retrait +4,47, masquage +3,75, vers oui (établi).
- « capital » (question) : retrait +3,77, masquage +2,34, vers oui (établi).
- « the » (question) : retrait +2,27, masquage +3,38, vers oui (établi).
- « of » (question) : retrait +1,84, masquage +1,67, vers oui (établi).
- « France » (question) : retrait +1,81, masquage +2,75, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Is » (question) : retrait -1,04, masquage +4,16, vers non (incertain).
- « ? » (question) : retrait -0,61, masquage +1,82, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « Paris », « capital », « the », la réponse devient non (score -1,19). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« Paris », « capital », « the ») fait reculer le score de +5,77 vers l'autre réponse ; la somme de leurs poids seuls vaut +10,51.
Sur 100 retraits de 3 mots tirés au hasard, 10 font reculer le score au moins autant : p = 0,109.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
