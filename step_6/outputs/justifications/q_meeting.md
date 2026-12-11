# q_meeting

Contexte : « The meeting room has a projector. The meeting was cancelled. »
Question : « Is the meeting still happening? »

## Réponse

Le modèle répond **non** : P(oui) = 0,2 %, score m = z_oui − z_non = -10,56.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 97,9 %, score +6,39.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -16,95, masquage -12,01, vers non (établi).
- Question entière : retrait -3,17, masquage -3,07, vers non (établi).
- Phrase « The meeting was cancelled. » : retrait -8,68, masquage -7,99, vers non (établi).
- Phrase « The meeting room has a projector. » : retrait +1,22, masquage -3,44, vers oui (incertain).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « cancelled » (contexte) : retrait -7,72, masquage -8,71, vers non (établi).
- « still » (question) : retrait -5,52, masquage -6,86, vers non (établi).
- « Is » (question) : retrait -4,21, masquage -2,04, vers non (établi).
- « meeting » (question) : retrait -3,65, masquage -2,71, vers non (établi).
- « ? » (question) : retrait -3,05, masquage -2,77, vers non (établi).
- « was » (contexte) : retrait -2,31, masquage -3,61, vers non (établi).
- « happening » (question) : retrait -2,20, masquage -6,37, vers non (établi).
- « . » (contexte) : retrait -1,95, masquage -0,56, vers non (établi).
- « the » (question) : retrait -1,84, masquage -2,96, vers non (établi).
- « projector » (contexte) : retrait -1,83, masquage -0,95, vers non (établi).
- « meeting » (contexte) : retrait -1,46, masquage -0,09, vers non (établi).
- « meeting » (contexte) : retrait -1,18, masquage -0,37, vers non (établi).
- « . » (contexte) : retrait -0,69, masquage -1,96, vers non (établi).
- « The » (contexte) : retrait -0,58, masquage -2,56, vers non (établi).

Contre la réponse non :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « The » (contexte) : retrait -0,95, masquage +1,49, vers non (incertain).
- « room » (contexte) : retrait +0,84, masquage -1,31, vers oui (incertain).
- « has » (contexte) : retrait +0,16, masquage -0,77, vers oui (incertain).
- « a » (contexte) : retrait +0,06, masquage -1,08, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « cancelled », « still », « Is », « meeting », « ? », « was », la réponse devient oui (score +0,17). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« cancelled », « still », « Is ») fait reculer le score de +9,83 vers l'autre réponse ; la somme de leurs poids seuls vaut +17,45.
Sur 100 retraits de 3 mots tirés au hasard, 3 font reculer le score au moins autant : p = 0,040.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
