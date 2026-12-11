# login_b

Contexte : « {"user": "k-7", "login": "error"} »
Question : « Did the login succeed? »

## Réponse

Le modèle répond **non** : P(oui) = 0,5 %, score m = z_oui − z_non = -8,71.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 82,2 %, score +2,55.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -11,26, masquage -11,04, vers non (établi).
- Question entière : retrait -3,75, masquage -7,46, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « error » (contexte) : retrait -9,85, masquage -8,64, vers non (établi).
- « login » (contexte) : retrait -5,84, masquage -4,92, vers non (établi).
- « succeed » (question) : retrait -4,48, masquage -6,41, vers non (établi).
- « login » (question) : retrait -4,22, masquage -4,18, vers non (établi).
- « Did » (question) : retrait -3,75, masquage -5,42, vers non (établi).
- « " » (contexte) : retrait -2,31, masquage -1,27, vers non (établi).
- « ": » (contexte) : retrait -2,27, masquage -11,76, vers non (établi).
- « " » (contexte) : retrait -1,91, masquage -3,69, vers non (établi).
- « } » (contexte) : retrait -1,65, masquage -0,42, vers non (établi).
- « ? » (question) : retrait -0,15, masquage -2,39, vers non (établi).

Contre la réponse non :
- « k » (contexte) : retrait +5,19, masquage +2,59, vers oui (établi).
- « ", » (contexte) : retrait +3,61, masquage +4,73, vers oui (établi).
- « user » (contexte) : retrait +1,87, masquage +1,31, vers oui (établi).
- « - » (contexte) : retrait +1,25, masquage +1,74, vers oui (établi).
- « " » (contexte) : retrait +0,22, masquage +2,21, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « {" » (contexte) : retrait +5,52, masquage -0,73, vers oui (incertain).
- « ": » (contexte) : retrait -1,05, masquage +2,41, vers non (incertain).
- « the » (question) : retrait +0,73, masquage -5,37, vers oui (incertain).
- « 7 » (contexte) : retrait +0,56, masquage -1,01, vers oui (incertain).
- « " » (contexte) : retrait +6,6e-03, masquage -1,89, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « error », la réponse devient oui (score +1,14). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« error », « login », « succeed ») fait reculer le score de +6,09 vers l'autre réponse ; la somme de leurs poids seuls vaut +20,17.
Sur 100 retraits de 3 mots tirés au hasard, 29 font reculer le score au moins autant : p = 0,297.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
