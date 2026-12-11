# rain_b

Contexte : « It is snowing in Oslo. »
Question : « Is it raining in Oslo? »

## Réponse

Le modèle répond **oui** : P(oui) = 98,1 %, score m = z_oui − z_non = +6,53.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 91,9 %, score +4,06.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +2,48, masquage +4,81, vers oui (établi).
- Question entière : retrait -1,71, masquage +5,41, vers non (incertain).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « snowing » (contexte) : retrait +7,89, masquage +8,05, vers oui (établi).
- « It » (contexte) : retrait +2,53, masquage +0,15, vers oui (établi).
- « Oslo » (question) : retrait +1,68, masquage +2,32, vers oui (établi).
- « in » (contexte) : retrait +0,11, masquage +1,15, vers oui (établi).

Contre la réponse oui :
- « raining » (question) : retrait -2,16, masquage -0,52, vers non (établi).
- « . » (contexte) : retrait -0,39, masquage -0,14, vers non (établi).
- « Is » (question) : retrait -0,26, masquage -1,10, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « in » (question) : retrait +1,55, masquage -0,25, vers oui (incertain).
- « it » (question) : retrait -1,14, masquage +1,32, vers non (incertain).
- « is » (contexte) : retrait -0,46, masquage +1,83, vers non (incertain).
- « Oslo » (contexte) : retrait +0,42, masquage -0,39, vers oui (incertain).
- « ? » (question) : retrait +0,32, masquage -0,13, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « snowing », la réponse devient non (score -1,35). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« snowing », « It », « Oslo ») fait reculer le score de +9,54 vers l'autre réponse ; la somme de leurs poids seuls vaut +12,10.
Sur 100 retraits de 3 mots tirés au hasard, 6 font reculer le score au moins autant : p = 0,069.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
