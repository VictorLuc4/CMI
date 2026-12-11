# light_a

Contexte : « The kitchen light is on. »
Question : « Is the kitchen light on? »

## Réponse

Le modèle répond **oui** : P(oui) = 99,8 %, score m = z_oui − z_non = +10,79.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 98,5 %, score +7,02.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +3,77, masquage +6,06, vers oui (établi).
- Question entière : retrait +0,82, masquage +3,16, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « light » (contexte) : retrait +4,21, masquage +5,59, vers oui (établi).
- « Is » (question) : retrait +2,80, masquage +1,49, vers oui (établi).
- « on » (contexte) : retrait +2,36, masquage +1,57, vers oui (établi).
- « light » (question) : retrait +2,04, masquage +2,84, vers oui (établi).
- « is » (contexte) : retrait +1,85, masquage +3,32, vers oui (établi).
- « on » (question) : retrait +1,75, masquage +2,38, vers oui (établi).
- « kitchen » (contexte) : retrait +1,36, masquage +6,00, vers oui (établi).
- « ? » (question) : retrait +1,18, masquage +1,26, vers oui (établi).
- « kitchen » (question) : retrait +0,19, masquage +5,08, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « The » (contexte) : retrait -0,93, masquage +2,70, vers non (incertain).
- « the » (question) : retrait -0,10, masquage +3,44, vers non (incertain).
- « . » (contexte) : retrait -4,7e-03, masquage +1,02, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « light », « Is », « on », « light », « is », « on », « kitchen », « ? », « kitchen », la réponse devient non (score -1,07). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« light », « Is », « on ») fait reculer le score de +7,01 vers l'autre réponse ; la somme de leurs poids seuls vaut +9,37.
Sur 100 retraits de 3 mots tirés au hasard, 11 font reculer le score au moins autant : p = 0,119.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
