# weight_b

Contexte : « The box weighs 3 kg. »
Question : « Does the box weigh more than 10 kg? »

## Réponse

Le modèle répond **oui** : P(oui) = 71,8 %, score m = z_oui − z_non = +1,56.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 88,8 %, score +3,45.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -1,89, masquage -1,35, vers non (établi).
- Question entière : retrait -4,40, masquage -2,16, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « Does » (question) : retrait +3,14, masquage +2,58, vers oui (établi).
- « box » (contexte) : retrait +1,61, masquage +0,33, vers oui (établi).
- « kg » (contexte) : retrait +1,36, masquage +2,12, vers oui (établi).
- « . » (contexte) : retrait +1,30, masquage +2,52, vers oui (établi).
- « than » (question) : retrait +1,23, masquage +0,03, vers oui (établi).
- « weigh » (question) : retrait +1,22, masquage +1,84, vers oui (établi).
- « ? » (question) : retrait +1,19, masquage +1,97, vers oui (établi).
- « kg » (question) : retrait +1,01, masquage +1,80, vers oui (établi).
- « box » (question) : retrait +0,43, masquage +0,14, vers oui (établi).
- « the » (question) : retrait +0,09, masquage +2,02, vers oui (établi).

Contre la réponse oui :
- « more » (question) : retrait -1,12, masquage -2,27, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « 3 » (contexte) : retrait +2,10, masquage -0,52, vers oui (incertain).
- « The » (contexte) : retrait -0,95, masquage +0,04, vers non (incertain).
- « 10 » (question) : retrait +0,22, masquage -0,78, vers oui (incertain).
- « weighs » (contexte) : retrait -0,13, masquage +1,43, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « Does », la réponse devient non (score -1,58). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« Does », « box », « kg ») fait reculer le score de +5,16 vers l'autre réponse ; la somme de leurs poids seuls vaut +6,11.
Sur 100 retraits de 3 mots tirés au hasard, 2 font reculer le score au moins autant : p = 0,030.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
