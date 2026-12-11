# drink_b

Contexte : « Anna ordered tea, not coffee. »
Question : « Did Anna order coffee? »

## Réponse

Le modèle répond **non** : P(oui) = 42,3 %, score m = z_oui − z_non = -0,51.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 96,0 %, score +5,29.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -5,80, masquage -6,01, vers non (établi).
- Question entière : retrait -6,51, masquage -6,05, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « coffee » (question) : retrait -3,32, masquage -2,46, vers non (établi).
- « , » (contexte) : retrait -0,84, masquage -0,79, vers non (établi).

Contre la réponse non :
- « coffee » (contexte) : retrait +2,98, masquage +3,03, vers oui (établi).
- « Did » (question) : retrait +1,98, masquage +0,06, vers oui (établi).
- « tea » (contexte) : retrait +0,99, masquage +0,68, vers oui (établi).
- « ordered » (contexte) : retrait +0,50, masquage +0,08, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « not » (contexte) : retrait -3,19, masquage +0,58, vers non (incertain).
- « . » (contexte) : retrait +0,60, masquage -1,16, vers oui (incertain).
- « order » (question) : retrait +0,27, masquage -0,73, vers oui (incertain).
- « Anna » (contexte) : retrait +0,23, masquage -3,79, vers oui (incertain).
- « Anna » (question) : retrait -0,19, masquage +3,68, vers non (incertain).
- « ? » (question) : retrait +0,06, masquage -0,74, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « coffee », la réponse devient oui (score +2,81). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 2 mots les plus lourds (« coffee », « , ») fait reculer le score de +3,29 vers l'autre réponse ; la somme de leurs poids seuls vaut +4,16.
Sur 100 retraits de 2 mots tirés au hasard, 16 font reculer le score au moins autant : p = 0,168.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
