# sky_b

Contexte : « The sky is green. »
Question : « Is the sky blue? »

## Réponse

Le modèle répond **oui** : P(oui) = 64,9 %, score m = z_oui − z_non = +1,02.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 97,0 %, score +5,78.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -4,76, masquage +2,29, vers non (incertain).
- Question entière : retrait +2,32, masquage +3,42, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « ? » (question) : retrait +4,15, masquage +2,77, vers oui (établi).
- « blue » (question) : retrait +3,43, masquage +3,49, vers oui (établi).
- « sky » (contexte) : retrait +1,95, masquage +1,76, vers oui (établi).
- « sky » (question) : retrait +0,63, masquage +3,72, vers oui (établi).
- « The » (contexte) : retrait +0,32, masquage +0,45, vers oui (établi).

Contre la réponse oui :
- « green » (contexte) : retrait -4,38, masquage -5,03, vers non (établi).
- « Is » (question) : retrait -1,30, masquage -0,17, vers non (établi).
- « is » (contexte) : retrait -0,25, masquage -0,92, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « the » (question) : retrait -2,09, masquage +0,52, vers non (incertain).
- « . » (contexte) : retrait +0,19, masquage -2,68, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « ? », la réponse devient non (score -3,13). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« ? », « blue », « sky ») fait reculer le score de +4,41 vers l'autre réponse ; la somme de leurs poids seuls vaut +9,53.
Sur 100 retraits de 3 mots tirés au hasard, 9 font reculer le score au moins autant : p = 0,099.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
