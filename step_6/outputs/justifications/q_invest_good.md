# q_invest_good

Contexte : « Company X doubled its revenue this year. Its main competitor went bankrupt. »
Question : « Should we invest in company X? »

## Réponse

Le modèle répond **non** : P(oui) = 10,4 %, score m = z_oui − z_non = -3,58.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 80,2 %, score +2,33.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -5,92, masquage -3,95, vers non (établi).
- Question entière : retrait +4,11, masquage +1,66, vers oui (établi).
- Phrase « Its main competitor went bankrupt. » : retrait -7,38, masquage -8,00, vers non (établi).
- Phrase « Company X doubled its revenue this year. » : retrait -3,83, masquage -3,64, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « its » (contexte) : retrait -2,92, masquage -3,50, vers non (établi).
- « doubled » (contexte) : retrait -2,88, masquage -3,51, vers non (établi).
- « competitor » (contexte) : retrait -2,58, masquage -4,77, vers non (établi).
- « Should » (question) : retrait -2,52, masquage -1,02, vers non (établi).
- « bankrupt » (contexte) : retrait -2,49, masquage -3,06, vers non (établi).
- « main » (contexte) : retrait -2,21, masquage -3,36, vers non (établi).
- « revenue » (contexte) : retrait -2,01, masquage -1,07, vers non (établi).
- « this » (contexte) : retrait -1,48, masquage -2,69, vers non (établi).
- « . » (contexte) : retrait -0,98, masquage -4,41, vers non (établi).
- « year » (contexte) : retrait -0,91, masquage -1,42, vers non (établi).
- « went » (contexte) : retrait -0,52, masquage -2,57, vers non (établi).

Contre la réponse non :
- « invest » (question) : retrait +3,64, masquage +3,97, vers oui (établi).
- « we » (question) : retrait +1,97, masquage +2,62, vers oui (établi).
- « X » (question) : retrait +0,43, masquage +1,33, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « ? » (question) : retrait -2,53, masquage +0,99, vers non (incertain).
- « X » (contexte) : retrait +2,14, masquage -0,98, vers oui (incertain).
- « Company » (contexte) : retrait -0,70, masquage +3,34, vers non (incertain).
- « company » (question) : retrait -0,59, masquage +4,31, vers non (incertain).
- « in » (question) : retrait -0,44, masquage +2,19, vers non (incertain).
- « Its » (contexte) : retrait -0,34, masquage +0,19, vers non (incertain).
- « . » (contexte) : retrait -0,21, masquage +0,65, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « its », « doubled », la réponse devient oui (score +0,60). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« its », « doubled », « competitor ») fait reculer le score de +5,15 vers l'autre réponse ; la somme de leurs poids seuls vaut +8,38.
Sur 100 retraits de 3 mots tirés au hasard, 9 font reculer le score au moins autant : p = 0,099.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
