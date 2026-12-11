# payment_a

Contexte : « The payment was approved. »
Question : « Was the payment approved? »

## Réponse

Le modèle répond **oui** : P(oui) = 98,9 %, score m = z_oui − z_non = +7,56.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 85,7 %, score +2,99.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +4,57, masquage +10,23, vers oui (établi).
- Question entière : retrait +1,37, masquage +6,21, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « approved » (contexte) : retrait +5,68, masquage +4,19, vers oui (établi).
- « payment » (contexte) : retrait +4,68, masquage +6,09, vers oui (établi).
- « approved » (question) : retrait +3,32, masquage +4,56, vers oui (établi).
- « payment » (question) : retrait +3,09, masquage +2,53, vers oui (établi).
- « was » (contexte) : retrait +2,30, masquage +2,70, vers oui (établi).
- « the » (question) : retrait +1,87, masquage +1,64, vers oui (établi).
- « ? » (question) : retrait +0,08, masquage +1,22, vers oui (établi).
- « Was » (question) : retrait +0,08, masquage +0,91, vers oui (établi).

Contre la réponse oui :
- « . » (contexte) : retrait -1,15, masquage -1,10, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « The » (contexte) : retrait -0,39, masquage +1,74, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « approved », « payment », « approved », la réponse devient non (score -3,58). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« approved », « payment », « approved ») fait reculer le score de +11,14 vers l'autre réponse ; la somme de leurs poids seuls vaut +13,68.
Sur 100 retraits de 3 mots tirés au hasard, 2 font reculer le score au moins autant : p = 0,030.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
