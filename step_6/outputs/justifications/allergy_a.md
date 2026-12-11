# allergy_a

Contexte : « Mia is allergic to eggs. »
Question : « Is Mia allergic to eggs? »

## Réponse

Le modèle répond **oui** : P(oui) = 99,6 %, score m = z_oui − z_non = +9,21.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 69,5 %, score +1,37.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +7,84, masquage +8,40, vers oui (établi).
- Question entière : retrait +7,67, masquage +4,58, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « eggs » (contexte) : retrait +7,12, masquage +3,87, vers oui (établi).
- « eggs » (question) : retrait +6,68, masquage +6,39, vers oui (établi).
- « allergic » (contexte) : retrait +4,77, masquage +0,83, vers oui (établi).
- « Is » (question) : retrait +3,26, masquage +3,70, vers oui (établi).
- « Mia » (contexte) : retrait +2,96, masquage +3,65, vers oui (établi).
- « allergic » (question) : retrait +2,85, masquage +0,38, vers oui (établi).
- « is » (contexte) : retrait +2,56, masquage +1,22, vers oui (établi).
- « to » (contexte) : retrait +1,64, masquage +2,95, vers oui (établi).
- « to » (question) : retrait +1,14, masquage +3,39, vers oui (établi).
- « . » (contexte) : retrait +0,98, masquage +2,47, vers oui (établi).
- « ? » (question) : retrait +0,91, masquage +5,55, vers oui (établi).
- « Mia » (question) : retrait +0,26, masquage +2,23, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Aucun : pour chaque mot, les deux références s'accordent ou l'effet est nul.

## Bascule

En retirant, du plus lourd au plus léger, « eggs », « eggs », « allergic », la réponse devient non (score -2,82). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« eggs », « eggs », « allergic ») fait reculer le score de +12,03 vers l'autre réponse ; la somme de leurs poids seuls vaut +18,57.
Sur 100 retraits de 3 mots tirés au hasard, 3 font reculer le score au moins autant : p = 0,040.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
