# q_store

Contexte : « The store opens at 9 am. The manager is called Luis. »
Question : « Is the store open at 8 am? »

## Réponse

Le modèle répond **non** : P(oui) = 47,8 %, score m = z_oui − z_non = -0,15.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 96,6 %, score +5,55.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -5,70, masquage +0,07, vers non (incertain).
- Question entière : retrait -3,18, masquage -1,39, vers non (établi).
- Phrase « The manager is called Luis. » : retrait -3,39, masquage -2,75, vers non (établi).
- Phrase « The store opens at 9 am. » : retrait +1,45, masquage +3,44, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « 8 » (question) : retrait -6,15, masquage -2,06, vers non (établi).
- « Luis » (contexte) : retrait -2,82, masquage -1,60, vers non (établi).
- « 9 » (contexte) : retrait -1,76, masquage -7,10, vers non (établi).
- « store » (contexte) : retrait -1,57, masquage -1,48, vers non (établi).
- « . » (contexte) : retrait -1,49, masquage -1,48, vers non (établi).
- « called » (contexte) : retrait -0,63, masquage -1,85, vers non (établi).
- « the » (question) : retrait -0,54, masquage -1,35, vers non (établi).

Contre la réponse non :
- « open » (question) : retrait +1,01, masquage +1,17, vers oui (établi).
- « Is » (question) : retrait +0,91, masquage +0,35, vers oui (établi).
- « manager » (contexte) : retrait +0,78, masquage +0,44, vers oui (établi).
- « ? » (question) : retrait +0,74, masquage +1,62, vers oui (établi).
- « store » (question) : retrait +0,19, masquage +0,06, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « am » (contexte) : retrait +4,01, masquage -1,36, vers oui (incertain).
- « is » (contexte) : retrait -3,21, masquage +0,03, vers non (incertain).
- « opens » (contexte) : retrait +1,41, masquage -3,51, vers oui (incertain).
- « at » (question) : retrait +0,85, masquage -1,26, vers oui (incertain).
- « The » (contexte) : retrait +0,84, masquage -3,05, vers oui (incertain).
- « . » (contexte) : retrait +0,59, masquage -1,08, vers oui (incertain).
- « at » (contexte) : retrait +0,55, masquage -0,84, vers oui (incertain).
- « am » (question) : retrait -0,43, masquage +5,16, vers non (incertain).
- « The » (contexte) : retrait -0,36, masquage +0,35, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « 8 », la réponse devient oui (score +6,00). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« 8 », « Luis », « 9 ») fait reculer le score de +7,09 vers l'autre réponse ; la somme de leurs poids seuls vaut +10,73.
Sur 100 retraits de 3 mots tirés au hasard, 4 font reculer le score au moins autant : p = 0,050.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
