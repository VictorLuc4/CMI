# water_b

Contexte : « The water is frozen. »
Question : « Is the water boiling? »

## Réponse

Le modèle répond **non** : P(oui) = 6,4 %, score m = z_oui − z_non = -4,48.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 98,1 %, score +6,59.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -11,07, masquage -5,37, vers non (établi).
- Question entière : retrait -12,86, masquage -7,81, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « boiling » (question) : retrait -9,38, masquage -8,04, vers non (établi).
- « frozen » (contexte) : retrait -4,92, masquage -6,02, vers non (établi).
- « The » (contexte) : retrait -2,63, masquage -0,24, vers non (établi).
- « water » (question) : retrait -1,32, masquage -2,32, vers non (établi).
- « water » (contexte) : retrait -0,92, masquage -0,23, vers non (établi).

Contre la réponse non :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « the » (question) : retrait -1,43, masquage +1,39, vers non (incertain).
- « is » (contexte) : retrait +1,26, masquage -0,18, vers oui (incertain).
- « . » (contexte) : retrait -0,44, masquage +1,68, vers non (incertain).
- « ? » (question) : retrait -0,18, masquage +3,40, vers non (incertain).
- « Is » (question) : retrait -0,16, masquage +2,60, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « boiling », la réponse devient oui (score +4,91). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« boiling », « frozen », « The ») fait reculer le score de +9,73 vers l'autre réponse ; la somme de leurs poids seuls vaut +16,93.
Sur 100 retraits de 3 mots tirés au hasard, 22 font reculer le score au moins autant : p = 0,228.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
