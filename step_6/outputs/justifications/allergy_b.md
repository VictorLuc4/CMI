# allergy_b

Contexte : « Mia is allergic to milk. »
Question : « Is Mia allergic to eggs? »

## Réponse

Le modèle répond **non** : P(oui) = 7,5 %, score m = z_oui − z_non = -4,19.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 69,5 %, score +1,37.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -5,56, masquage -5,00, vers non (établi).
- Question entière : retrait -7,99, masquage -9,28, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « eggs » (question) : retrait -9,45, masquage -8,34, vers non (établi).
- « milk » (contexte) : retrait -6,28, masquage -9,53, vers non (établi).
- « to » (contexte) : retrait -3,64, masquage -3,73, vers non (établi).
- « allergic » (contexte) : retrait -3,48, masquage -3,12, vers non (établi).
- « allergic » (question) : retrait -2,85, masquage -2,79, vers non (établi).
- « is » (contexte) : retrait -1,44, masquage -2,29, vers non (établi).
- « to » (question) : retrait -0,68, masquage -1,69, vers non (établi).
- « ? » (question) : retrait -0,19, masquage -0,87, vers non (établi).

Contre la réponse non :
- « Is » (question) : retrait +1,88, masquage +0,84, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Mia » (question) : retrait -1,96, masquage +0,45, vers non (incertain).
- « Mia » (contexte) : retrait +1,77, masquage -1,85, vers oui (incertain).
- « . » (contexte) : retrait +0,37, masquage -1,77, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « eggs », la réponse devient oui (score +5,26). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« eggs », « milk », « to ») fait reculer le score de +5,30 vers l'autre réponse ; la somme de leurs poids seuls vaut +19,37.
Sur 100 retraits de 3 mots tirés au hasard, 25 font reculer le score au moins autant : p = 0,257.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
