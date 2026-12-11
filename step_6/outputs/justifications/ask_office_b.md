# ask_office_b

Contexte : « {"employee": "E-55", "office": "Berlin"} »
Question : « Is the office in Madrid? »

## Réponse

Le modèle répond **non** : P(oui) = 33,2 %, score m = z_oui − z_non = -1,17.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 59,9 %, score +0,67.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -1,83, masquage +0,05, vers non (incertain).
- Question entière : retrait +3,21, masquage +0,90, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « Madrid » (question) : retrait -2,49, masquage -1,86, vers non (établi).
- « office » (contexte) : retrait -1,05, masquage -0,74, vers non (établi).
- « ": » (contexte) : retrait -0,94, masquage -1,58, vers non (établi).
- « ", » (contexte) : retrait -0,57, masquage -0,78, vers non (établi).

Contre la réponse non :
- « Berlin » (contexte) : retrait +2,83, masquage +1,66, vers oui (établi).
- « " » (contexte) : retrait +2,11, masquage +6,00, vers oui (établi).
- « 55 » (contexte) : retrait +0,61, masquage +0,10, vers oui (établi).
- « Is » (question) : retrait +0,61, masquage +3,20, vers oui (établi).
- « E » (contexte) : retrait +0,54, masquage +1,28, vers oui (établi).
- « office » (question) : retrait +0,39, masquage +2,03, vers oui (établi).
- « {" » (contexte) : retrait +0,15, masquage +3,20, vers oui (établi).
- « ": » (contexte) : retrait +0,08, masquage +0,63, vers oui (établi).
- « " » (contexte) : retrait +0,04, masquage +6,24, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « in » (question) : retrait +9,23, masquage -0,12, vers oui (incertain).
- « - » (contexte) : retrait -1,58, masquage +1,66, vers non (incertain).
- « ? » (question) : retrait -1,45, masquage +3,13, vers non (incertain).
- « the » (question) : retrait -1,18, masquage +2,83, vers non (incertain).
- « } » (contexte) : retrait -1,01, masquage +0,80, vers non (incertain).
- « " » (contexte) : retrait +0,71, masquage -1,3e-03, vers oui (incertain).
- « " » (contexte) : retrait +0,38, masquage -0,97, vers oui (incertain).
- « employee » (contexte) : retrait +0,06, masquage -0,67, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « Madrid », la réponse devient oui (score +1,32). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« Madrid », « office », « ": ») fait reculer le score de +1,04 vers l'autre réponse ; la somme de leurs poids seuls vaut +4,48.
Sur 100 retraits de 3 mots tirés au hasard, 30 font reculer le score au moins autant : p = 0,307.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
