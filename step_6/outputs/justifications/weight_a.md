# weight_a

Contexte : « The box weighs 30 kg. »
Question : « Does the box weigh more than 10 kg? »

## Réponse

Le modèle répond **non** : P(oui) = 47,7 %, score m = z_oui − z_non = -0,15.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 88,8 %, score +3,45.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -3,60, masquage -3,06, vers non (établi).
- Question entière : retrait -5,73, masquage -0,93, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « 10 » (question) : retrait -0,97, masquage -2,58, vers non (établi).
- « than » (question) : retrait -0,80, masquage -1,18, vers non (établi).
- « . » (contexte) : retrait -0,75, masquage -1,68, vers non (établi).
- « Does » (question) : retrait -0,46, masquage -0,55, vers non (établi).
- « kg » (question) : retrait -0,42, masquage -0,73, vers non (établi).
- « the » (question) : retrait -0,41, masquage -1,29, vers non (établi).
- « weighs » (contexte) : retrait -0,35, masquage -0,94, vers non (établi).
- « weigh » (question) : retrait -0,33, masquage -0,65, vers non (établi).
- « kg » (contexte) : retrait -0,27, masquage -0,62, vers non (établi).
- « ? » (question) : retrait -0,10, masquage -0,64, vers non (établi).
- « box » (contexte) : retrait -0,10, masquage -0,91, vers non (établi).
- « The » (contexte) : retrait -0,03, masquage -0,02, vers non (établi).

Contre la réponse non :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « 30 » (contexte) : retrait +0,38, masquage -2,23, vers oui (incertain).
- « box » (question) : retrait +0,17, masquage -1,21, vers oui (incertain).
- « more » (question) : retrait +0,04, masquage -1,49, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « 10 », la réponse devient oui (score +0,82). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« 10 », « than », « . ») fait reculer le score de +1,40 vers l'autre réponse ; la somme de leurs poids seuls vaut +2,53.
Sur 100 retraits de 3 mots tirés au hasard, 20 font reculer le score au moins autant : p = 0,208.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
