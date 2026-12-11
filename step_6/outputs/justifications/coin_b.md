# coin_b

Contexte : « The coin landed on tails. »
Question : « Did the coin land on heads? »

## Réponse

Le modèle répond **oui** : P(oui) = 91,3 %, score m = z_oui − z_non = +3,92.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 90,4 %, score +3,74.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +0,18, masquage +3,55, vers oui (établi).
- Question entière : retrait -1,85, masquage +2,39, vers non (incertain).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « tails » (contexte) : retrait +1,97, masquage +2,46, vers oui (établi).
- « landed » (contexte) : retrait +1,11, masquage +0,56, vers oui (établi).
- « heads » (question) : retrait +0,65, masquage +10,21, vers oui (établi).
- « land » (question) : retrait +0,36, masquage +1,40, vers oui (établi).
- « on » (question) : retrait +0,26, masquage +8,49, vers oui (établi).
- « the » (question) : retrait +0,19, masquage +1,80, vers oui (établi).
- « coin » (contexte) : retrait +0,15, masquage +0,71, vers oui (établi).
- « ? » (question) : retrait +0,13, masquage +7,63, vers oui (établi).

Contre la réponse oui :
- « The » (contexte) : retrait -1,64, masquage -2,18, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « on » (contexte) : retrait -1,31, masquage +6,10, vers non (incertain).
- « . » (contexte) : retrait -0,43, masquage +1,98, vers non (incertain).
- « coin » (question) : retrait -0,32, masquage +0,40, vers non (incertain).
- « Did » (question) : retrait -0,01, masquage +0,27, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « tails », « landed », « heads », « land », « on », « the », « coin », la réponse devient non (score -1,30). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« tails », « landed », « heads ») fait reculer le score de +3,57 vers l'autre réponse ; la somme de leurs poids seuls vaut +3,73.
Sur 100 retraits de 3 mots tirés au hasard, 15 font reculer le score au moins autant : p = 0,158.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
