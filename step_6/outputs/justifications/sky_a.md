# sky_a

Contexte : « The sky is blue. »
Question : « Is the sky blue? »

## Réponse

Le modèle répond **oui** : P(oui) = 99,7 %, score m = z_oui − z_non = +9,90.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 97,0 %, score +5,78.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +4,12, masquage +11,17, vers oui (établi).
- Question entière : retrait +0,36, masquage +4,93, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « blue » (contexte) : retrait +4,50, masquage +3,86, vers oui (établi).
- « sky » (contexte) : retrait +3,09, masquage +2,61, vers oui (établi).
- « blue » (question) : retrait +1,35, masquage +5,73, vers oui (établi).
- « is » (contexte) : retrait +0,91, masquage +3,10, vers oui (établi).
- « ? » (question) : retrait +0,80, masquage +3,33, vers oui (établi).
- « Is » (question) : retrait +0,70, masquage +0,40, vers oui (établi).
- « sky » (question) : retrait +0,32, masquage +3,15, vers oui (établi).
- « The » (contexte) : retrait +0,08, masquage +0,83, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « the » (question) : retrait -0,55, masquage +1,31, vers non (incertain).
- « . » (contexte) : retrait -0,15, masquage +0,11, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « blue », « sky », « blue », la réponse devient non (score -1,68). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« blue », « sky », « blue ») fait reculer le score de +11,59 vers l'autre réponse ; la somme de leurs poids seuls vaut +8,94.
Sur 100 retraits de 3 mots tirés au hasard, 2 font reculer le score au moins autant : p = 0,030.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
