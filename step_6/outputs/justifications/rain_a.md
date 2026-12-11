# rain_a

Contexte : « It is raining in Oslo. »
Question : « Is it raining in Oslo? »

## Réponse

Le modèle répond **oui** : P(oui) = 99,3 %, score m = z_oui − z_non = +8,20.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 91,9 %, score +4,06.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +4,14, masquage +6,48, vers oui (établi).
- Question entière : retrait +1,42, masquage +6,38, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « raining » (contexte) : retrait +9,55, masquage +9,72, vers oui (établi).
- « in » (question) : retrait +4,34, masquage +3,28, vers oui (établi).
- « raining » (question) : retrait +2,00, masquage +2,42, vers oui (établi).
- « Oslo » (contexte) : retrait +1,91, masquage +2,13, vers oui (établi).
- « It » (contexte) : retrait +1,88, masquage +0,82, vers oui (établi).
- « Oslo » (question) : retrait +1,11, masquage +4,14, vers oui (établi).
- « is » (contexte) : retrait +0,11, masquage +2,81, vers oui (établi).
- « Is » (question) : retrait +0,06, masquage +0,29, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « it » (question) : retrait -0,91, masquage +1,10, vers non (incertain).
- « . » (contexte) : retrait -0,76, masquage +2,17, vers non (incertain).
- « ? » (question) : retrait -0,25, masquage +2,80, vers non (incertain).
- « in » (contexte) : retrait -0,01, masquage +1,61, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « raining », la réponse devient non (score -1,35). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« raining », « in », « raining ») fait reculer le score de +2,56 vers l'autre réponse ; la somme de leurs poids seuls vaut +15,89.
Sur 100 retraits de 3 mots tirés au hasard, 57 font reculer le score au moins autant : p = 0,574.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
