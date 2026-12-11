# baby_a

Contexte : « The baby is asleep. »
Question : « Is the baby asleep? »

## Réponse

Le modèle répond **oui** : P(oui) = 99,4 %, score m = z_oui − z_non = +8,50.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 51,4 %, score +0,09.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +8,40, masquage +11,54, vers oui (établi).
- Question entière : retrait +2,31, masquage +4,84, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « asleep » (contexte) : retrait +11,16, masquage +10,18, vers oui (établi).
- « asleep » (question) : retrait +5,59, masquage +4,65, vers oui (établi).
- « baby » (contexte) : retrait +4,36, masquage +3,83, vers oui (établi).
- « is » (contexte) : retrait +2,79, masquage +2,00, vers oui (établi).
- « Is » (question) : retrait +1,39, masquage +1,54, vers oui (établi).
- « baby » (question) : retrait +1,03, masquage +2,21, vers oui (établi).
- « The » (contexte) : retrait +0,63, masquage +0,25, vers oui (établi).
- « the » (question) : retrait +0,47, masquage +0,30, vers oui (établi).

Contre la réponse oui :
- « . » (contexte) : retrait -0,69, masquage -1,22, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « ? » (question) : retrait -0,43, masquage +1,37, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « asleep », la réponse devient non (score -2,66). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« asleep », « asleep », « baby ») fait reculer le score de +9,96 vers l'autre réponse ; la somme de leurs poids seuls vaut +21,11.
Sur 100 retraits de 3 mots tirés au hasard, 15 font reculer le score au moins autant : p = 0,158.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
