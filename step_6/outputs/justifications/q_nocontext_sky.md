# q_nocontext_sky

Contexte : aucun.
Question : « Is the sky blue? »

## Réponse

Le modèle répond **oui** : P(oui) = 97,0 %, score m = z_oui − z_non = +5,78.

## Rôle du contexte

Il n'y a pas de contexte : la réponse ne repose que sur la question et sur ce que le modèle a appris.
- Question entière : retrait +7,09, masquage +5,93, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « sky » (question) : retrait +9,15, masquage +6,54, vers oui (établi).
- « blue » (question) : retrait +7,47, masquage +5,17, vers oui (établi).
- « the » (question) : retrait +6,63, masquage +4,69, vers oui (établi).
- « ? » (question) : retrait +1,55, masquage +3,83, vers oui (établi).
- « Is » (question) : retrait +0,60, masquage +9,77, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Aucun : pour chaque mot, les deux références s'accordent ou l'effet est nul.

## Bascule

En retirant, du plus lourd au plus léger, « sky », la réponse devient non (score -3,37). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« sky », « blue », « the ») fait reculer le score de +6,10 vers l'autre réponse ; la somme de leurs poids seuls vaut +23,25.
Sur 100 retraits de 3 mots tirés au hasard, 46 font reculer le score au moins autant : p = 0,465.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
