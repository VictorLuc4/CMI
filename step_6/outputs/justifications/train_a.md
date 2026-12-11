# train_a

Contexte : « The train is late. »
Question : « Is the train late? »

## Réponse

Le modèle répond **oui** : P(oui) = 99,8 %, score m = z_oui − z_non = +10,11.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 50,7 %, score +0,05.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +10,06, masquage +15,59, vers oui (établi).
- Question entière : retrait +4,36, masquage +11,09, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « late » (contexte) : retrait +13,89, masquage +8,44, vers oui (établi).
- « late » (question) : retrait +9,70, masquage +10,57, vers oui (établi).
- « train » (contexte) : retrait +4,17, masquage +3,17, vers oui (établi).
- « train » (question) : retrait +3,68, masquage +1,86, vers oui (établi).
- « is » (contexte) : retrait +2,01, masquage +6,46, vers oui (établi).
- « Is » (question) : retrait +1,77, masquage +2,25, vers oui (établi).
- « The » (contexte) : retrait +1,74, masquage +2,47, vers oui (établi).
- « ? » (question) : retrait +0,96, masquage +4,15, vers oui (établi).
- « the » (question) : retrait +0,09, masquage +0,61, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « . » (contexte) : retrait -0,85, masquage +0,90, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « late », la réponse devient non (score -3,78). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« late », « late », « train ») fait reculer le score de +11,62 vers l'autre réponse ; la somme de leurs poids seuls vaut +27,76.
Sur 100 retraits de 3 mots tirés au hasard, 14 font reculer le score au moins autant : p = 0,149.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
