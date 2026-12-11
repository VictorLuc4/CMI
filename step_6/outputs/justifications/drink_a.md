# drink_a

Contexte : « Anna ordered coffee, not tea. »
Question : « Did Anna order coffee? »

## Réponse

Le modèle répond **oui** : P(oui) = 96,2 %, score m = z_oui − z_non = +5,37.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 96,0 %, score +5,29.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +0,08, masquage -0,13, vers oui (incertain).
- Question entière : retrait -0,43, masquage +0,18, vers non (incertain).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « coffee » (contexte) : retrait +8,30, masquage +8,02, vers oui (établi).
- « order » (question) : retrait +3,99, masquage +2,76, vers oui (établi).
- « ordered » (contexte) : retrait +2,28, masquage +6,40, vers oui (établi).
- « not » (contexte) : retrait +1,52, masquage +1,28, vers oui (établi).
- « , » (contexte) : retrait +1,23, masquage +3,44, vers oui (établi).
- « coffee » (question) : retrait +0,33, masquage +2,12, vers oui (établi).

Contre la réponse oui :
- « Anna » (question) : retrait -2,51, masquage -2,28, vers non (établi).
- « . » (contexte) : retrait -1,09, masquage -0,93, vers non (établi).
- « Did » (question) : retrait -0,39, masquage -0,77, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « tea » (contexte) : retrait +2,17, masquage -0,95, vers oui (incertain).
- « Anna » (contexte) : retrait +0,59, masquage -1,04, vers oui (incertain).
- « ? » (question) : retrait -0,10, masquage +3,50, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « coffee », la réponse devient non (score -2,93). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« coffee », « order », « ordered ») fait reculer le score de +9,87 vers l'autre réponse ; la somme de leurs poids seuls vaut +14,57.
Sur 100 retraits de 3 mots tirés au hasard, 3 font reculer le score au moins autant : p = 0,040.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
