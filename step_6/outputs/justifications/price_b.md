# price_b

Contexte : « The room costs 500 dollars. »
Question : « Does the room cost less than 100 dollars? »

## Réponse

Le modèle répond **non** : P(oui) = 49,6 %, score m = z_oui − z_non = -0,03.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 93,2 %, score +4,36.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -4,38, masquage -0,51, vers non (établi).
- Question entière : retrait -1,41, masquage -0,56, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « 500 » (contexte) : retrait -1,48, masquage -1,44, vers non (établi).
- « dollars » (contexte) : retrait -0,55, masquage -0,95, vers non (établi).
- « 100 » (question) : retrait -0,46, masquage -1,75, vers non (établi).
- « than » (question) : retrait -0,17, masquage -0,03, vers non (établi).

Contre la réponse non :
- « room » (contexte) : retrait +1,25, masquage +0,32, vers oui (établi).
- « . » (contexte) : retrait +0,83, masquage +0,83, vers oui (établi).
- « the » (question) : retrait +0,38, masquage +0,74, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Does » (question) : retrait +0,95, masquage -0,35, vers oui (incertain).
- « less » (question) : retrait -0,48, masquage +0,07, vers non (incertain).
- « ? » (question) : retrait -0,46, masquage +0,50, vers non (incertain).
- « cost » (question) : retrait +0,36, masquage -0,40, vers oui (incertain).
- « The » (contexte) : retrait -0,33, masquage +0,17, vers non (incertain).
- « costs » (contexte) : retrait +0,28, masquage -0,09, vers oui (incertain).
- « room » (question) : retrait +0,22, masquage -0,30, vers oui (incertain).
- « dollars » (question) : retrait +0,14, masquage -0,17, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « 500 », la réponse devient oui (score +1,45). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« 500 », « dollars », « 100 ») fait reculer le score de -0,91 vers l'autre réponse ; la somme de leurs poids seuls vaut +2,49.
Sur 100 retraits de 3 mots tirés au hasard, 71 font reculer le score au moins autant : p = 0,713.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
