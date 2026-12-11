# exam_b

Contexte : « The student failed the exam. »
Question : « Did the student pass the exam? »

## Réponse

Le modèle répond **non** : P(oui) = 2,4 %, score m = z_oui − z_non = -6,17.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 91,8 %, score +4,03.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -10,20, masquage -7,21, vers non (établi).
- Question entière : retrait -14,56, masquage -11,17, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « pass » (question) : retrait -10,88, masquage -7,61, vers non (établi).
- « Did » (question) : retrait -8,02, masquage -6,02, vers non (établi).
- « failed » (contexte) : retrait -6,81, masquage -7,44, vers non (établi).
- « exam » (contexte) : retrait -3,75, masquage -2,27, vers non (établi).
- « exam » (question) : retrait -3,38, masquage -2,03, vers non (établi).
- « The » (contexte) : retrait -2,27, masquage -4,31, vers non (établi).
- « student » (contexte) : retrait -2,18, masquage -2,62, vers non (établi).
- « student » (question) : retrait -1,08, masquage -1,80, vers non (établi).
- « ? » (question) : retrait -1,01, masquage -0,16, vers non (établi).
- « . » (contexte) : retrait -0,71, masquage -1,57, vers non (établi).

Contre la réponse non :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « the » (contexte) : retrait -4,34, masquage +2,12, vers non (incertain).
- « the » (question) : retrait -1,09, masquage +2,31, vers non (incertain).
- « the » (question) : retrait -0,13, masquage +0,66, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « pass », la réponse devient oui (score +4,71). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« pass », « Did », « failed ») fait reculer le score de +9,50 vers l'autre réponse ; la somme de leurs poids seuls vaut +25,70.
Sur 100 retraits de 3 mots tirés au hasard, 23 font reculer le score au moins autant : p = 0,238.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
