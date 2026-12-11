# milk_a

Contexte : « The milk is fresh. »
Question : « Is the milk fresh? »

## Réponse

Le modèle répond **oui** : P(oui) = 99,5 %, score m = z_oui − z_non = +8,97.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 98,2 %, score +6,66.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +2,31, masquage +4,21, vers oui (établi).
- Question entière : retrait +0,51, masquage +2,64, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « fresh » (contexte) : retrait +6,13, masquage +4,15, vers oui (établi).
- « fresh » (question) : retrait +2,63, masquage +4,87, vers oui (établi).
- « Is » (question) : retrait +1,71, masquage +0,98, vers oui (établi).
- « milk » (contexte) : retrait +1,55, masquage +1,01, vers oui (établi).
- « is » (contexte) : retrait +1,39, masquage +2,81, vers oui (établi).
- « milk » (question) : retrait +1,34, masquage +2,21, vers oui (établi).
- « the » (question) : retrait +0,16, masquage +1,41, vers oui (établi).

Contre la réponse oui :
- « The » (contexte) : retrait -0,53, masquage -0,02, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « ? » (question) : retrait -0,49, masquage +1,27, vers non (incertain).
- « . » (contexte) : retrait +0,36, masquage -0,55, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « fresh », « fresh », « Is », « milk », la réponse devient non (score -1,62). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« fresh », « fresh », « Is ») fait reculer le score de +5,10 vers l'autre réponse ; la somme de leurs poids seuls vaut +10,46.
Sur 100 retraits de 3 mots tirés au hasard, 27 font reculer le score au moins autant : p = 0,277.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
