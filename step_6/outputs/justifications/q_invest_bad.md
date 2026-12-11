# q_invest_bad

Contexte : « Company Y has lost money for five years. Its CEO resigned last week. »
Question : « Should we invest in company Y? »

## Réponse

Le modèle répond **non** : P(oui) = 39,5 %, score m = z_oui − z_non = -0,71.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 67,1 %, score +1,19.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -1,90, masquage -0,63, vers non (établi).
- Question entière : retrait +1,65, masquage +2,40, vers oui (établi).
- Phrase « Its CEO resigned last week. » : retrait -5,46, masquage -1,46, vers non (établi).
- Phrase « Company Y has lost money for five years. » : retrait -5,21, masquage -4,26, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « we » (question) : retrait -0,94, masquage -1,42, vers non (établi).
- « ? » (question) : retrait -0,93, masquage -1,37, vers non (établi).
- « Company » (contexte) : retrait -0,85, masquage -3,89, vers non (établi).
- « CEO » (contexte) : retrait -0,73, masquage -1,10, vers non (établi).
- « . » (contexte) : retrait -0,55, masquage -0,04, vers non (établi).
- « resigned » (contexte) : retrait -0,54, masquage -0,86, vers non (établi).
- « week » (contexte) : retrait -0,46, masquage -1,23, vers non (établi).
- « last » (contexte) : retrait -0,13, masquage -0,03, vers non (établi).

Contre la réponse non :
- « invest » (question) : retrait +3,35, masquage +0,64, vers oui (établi).
- « Y » (question) : retrait +1,17, masquage +2,37, vers oui (établi).
- « in » (question) : retrait +1,06, masquage +1,74, vers oui (établi).
- « company » (question) : retrait +0,75, masquage +2,13, vers oui (établi).
- « for » (contexte) : retrait +0,44, masquage +1,18, vers oui (établi).
- « Its » (contexte) : retrait +0,30, masquage +0,64, vers oui (établi).
- « has » (contexte) : retrait +0,30, masquage +0,06, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Should » (question) : retrait -1,01, masquage +0,05, vers non (incertain).
- « money » (contexte) : retrait +0,92, masquage -0,64, vers oui (incertain).
- « years » (contexte) : retrait +0,40, masquage -1,39, vers oui (incertain).
- « five » (contexte) : retrait -0,31, masquage +0,12, vers non (incertain).
- « Y » (contexte) : retrait +0,29, masquage -3,36, vers oui (incertain).
- « lost » (contexte) : retrait +0,21, masquage -0,45, vers oui (incertain).
- « . » (contexte) : retrait +0,09, masquage -0,93, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « we », la réponse devient oui (score +0,23). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« we », « ? », « Company ») fait reculer le score de +2,59 vers l'autre réponse ; la somme de leurs poids seuls vaut +2,72.
Sur 100 retraits de 3 mots tirés au hasard, 4 font reculer le score au moins autant : p = 0,050.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
