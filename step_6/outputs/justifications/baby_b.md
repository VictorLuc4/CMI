# baby_b

Contexte : « The baby is awake. »
Question : « Is the baby asleep? »

## Réponse

Le modèle répond **non** : P(oui) = 27,3 %, score m = z_oui − z_non = -1,64.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 51,4 %, score +0,09.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -1,73, masquage +1,41, vers non (incertain).
- Question entière : retrait -12,12, masquage -11,92, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « asleep » (question) : retrait -10,19, masquage -9,27, vers non (établi).
- « Is » (question) : retrait -9,60, masquage -3,32, vers non (établi).
- « baby » (question) : retrait -9,42, masquage -8,10, vers non (établi).
- « ? » (question) : retrait -8,71, masquage -1,20, vers non (établi).
- « The » (contexte) : retrait -5,73, masquage -5,48, vers non (établi).
- « is » (contexte) : retrait -4,85, masquage -4,26, vers non (établi).
- « . » (contexte) : retrait -1,63, masquage -0,66, vers non (établi).
- « baby » (contexte) : retrait -0,33, masquage -0,76, vers non (établi).

Contre la réponse non :
- « awake » (contexte) : retrait +1,03, masquage +0,04, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « the » (question) : retrait -6,95, masquage +3,01, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « asleep », la réponse devient oui (score +8,56). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« asleep », « Is », « baby ») fait reculer le score de +10,10 vers l'autre réponse ; la somme de leurs poids seuls vaut +29,21.
Sur 100 retraits de 3 mots tirés au hasard, 9 font reculer le score au moins autant : p = 0,099.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
