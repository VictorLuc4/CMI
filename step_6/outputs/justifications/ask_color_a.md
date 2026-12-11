# ask_color_a

Contexte : « The car is red. »
Question : « Is the car red? »

## Réponse

Le modèle répond **oui** : P(oui) = 99,6 %, score m = z_oui − z_non = +9,27.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 95,6 %, score +5,12.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +4,16, masquage +6,67, vers oui (établi).
- Question entière : retrait +2,36, masquage +7,99, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « red » (contexte) : retrait +5,26, masquage +5,78, vers oui (établi).
- « red » (question) : retrait +4,12, masquage +8,48, vers oui (établi).
- « car » (contexte) : retrait +3,19, masquage +1,79, vers oui (établi).
- « is » (contexte) : retrait +1,70, masquage +5,20, vers oui (établi).
- « car » (question) : retrait +1,31, masquage +4,93, vers oui (établi).
- « ? » (question) : retrait +1,12, masquage +4,56, vers oui (établi).
- « Is » (question) : retrait +0,92, masquage +1,04, vers oui (établi).
- « . » (contexte) : retrait +0,26, masquage +1,29, vers oui (établi).
- « the » (question) : retrait +0,05, masquage +1,17, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « The » (contexte) : retrait -0,31, masquage +0,41, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « red », « red », « car », la réponse devient non (score -0,59). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« red », « red », « car ») fait reculer le score de +9,87 vers l'autre réponse ; la somme de leurs poids seuls vaut +12,56.
Sur 100 retraits de 3 mots tirés au hasard, 4 font reculer le score au moins autant : p = 0,050.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
