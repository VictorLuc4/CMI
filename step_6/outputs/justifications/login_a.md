# login_a

Contexte : « {"user": "k-7", "login": "ok"} »
Question : « Did the login succeed? »

## Réponse

Le modèle répond **oui** : P(oui) = 93,2 %, score m = z_oui − z_non = +4,35.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 82,2 %, score +2,55.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +1,80, masquage +2,02, vers oui (établi).
- Question entière : retrait +9,09, masquage +5,42, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « login » (question) : retrait +5,07, masquage +3,52, vers oui (établi).
- « k » (contexte) : retrait +4,95, masquage +1,39, vers oui (établi).
- « ok » (contexte) : retrait +3,21, masquage +4,43, vers oui (établi).
- « - » (contexte) : retrait +2,53, masquage +3,41, vers oui (établi).
- « } » (contexte) : retrait +2,49, masquage +2,42, vers oui (établi).
- « the » (question) : retrait +1,77, masquage +1,05, vers oui (établi).
- « Did » (question) : retrait +1,68, masquage +0,83, vers oui (établi).
- « {" » (contexte) : retrait +1,21, masquage +2,57, vers oui (établi).
- « succeed » (question) : retrait +1,11, masquage +3,36, vers oui (établi).
- « " » (contexte) : retrait +1,06, masquage +0,76, vers oui (établi).
- « ? » (question) : retrait +0,58, masquage +0,50, vers oui (établi).
- « " » (contexte) : retrait +0,32, masquage +5,36, vers oui (établi).
- « " » (contexte) : retrait +0,22, masquage +1,29, vers oui (établi).

Contre la réponse oui :
- « ": » (contexte) : retrait -3,20, masquage -1,57, vers non (établi).
- « ", » (contexte) : retrait -0,66, masquage -0,60, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « " » (contexte) : retrait -4,05, masquage +2,39, vers non (incertain).
- « login » (contexte) : retrait +2,64, masquage -1,39, vers oui (incertain).
- « 7 » (contexte) : retrait -0,37, masquage +2,10, vers non (incertain).
- « user » (contexte) : retrait +0,23, masquage -0,50, vers oui (incertain).
- « ": » (contexte) : retrait +0,10, masquage -0,70, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « login », la réponse devient non (score -0,72). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« login », « k », « ok ») fait reculer le score de +13,60 vers l'autre réponse ; la somme de leurs poids seuls vaut +13,23.
Sur 100 retraits de 3 mots tirés au hasard, 0 font reculer le score au moins autant : p = 0,010.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
