# ask_drink_b

Contexte : « Anna ordered tea. »
Question : « Did Anna order coffee? »

## Réponse

Le modèle répond **non** : P(oui) = 38,5 %, score m = z_oui − z_non = -0,78.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 96,0 %, score +5,29.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -6,07, masquage -6,20, vers non (établi).
- Question entière : retrait -9,09, masquage -7,99, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « coffee » (question) : retrait -7,93, masquage -4,76, vers non (établi).
- « tea » (contexte) : retrait -4,75, masquage -4,13, vers non (établi).
- « Did » (question) : retrait -3,01, masquage -2,16, vers non (établi).
- « ? » (question) : retrait -2,19, masquage -2,22, vers non (établi).
- « Anna » (contexte) : retrait -2,11, masquage -1,20, vers non (établi).

Contre la réponse non :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Anna » (question) : retrait -3,14, masquage +2,81, vers non (incertain).
- « . » (contexte) : retrait -0,64, masquage +1,72, vers non (incertain).
- « order » (question) : retrait -0,42, masquage +1,32, vers non (incertain).
- « ordered » (contexte) : retrait -0,31, masquage +0,43, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « coffee », la réponse devient oui (score +7,14). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« coffee », « tea », « Did ») fait reculer le score de +7,70 vers l'autre réponse ; la somme de leurs poids seuls vaut +15,69.
Sur 100 retraits de 3 mots tirés au hasard, 10 font reculer le score au moins autant : p = 0,109.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
