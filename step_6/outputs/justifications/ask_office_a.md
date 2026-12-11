# ask_office_a

Contexte : « {"employee": "E-55", "office": "Berlin"} »
Question : « Is the office in Berlin? »

## Réponse

Le modèle répond **oui** : P(oui) = 89,9 %, score m = z_oui − z_non = +3,63.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 49,0 %, score -0,06.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait +3,70, masquage +4,14, vers oui (établi).
- Question entière : retrait +8,01, masquage +5,70, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « Berlin » (contexte) : retrait +7,71, masquage +5,77, vers oui (établi).
- « Is » (question) : retrait +4,06, masquage +2,30, vers oui (établi).
- « employee » (contexte) : retrait +2,34, masquage +0,89, vers oui (établi).
- « Berlin » (question) : retrait +2,31, masquage +2,94, vers oui (établi).
- « office » (contexte) : retrait +2,01, masquage +1,46, vers oui (établi).
- « office » (question) : retrait +1,90, masquage +0,64, vers oui (établi).
- « ": » (contexte) : retrait +1,87, masquage +0,99, vers oui (établi).
- « ? » (question) : retrait +1,55, masquage +6,92, vers oui (établi).
- « E » (contexte) : retrait +1,44, masquage +0,23, vers oui (établi).
- « } » (contexte) : retrait +1,14, masquage +2,20, vers oui (établi).
- « the » (question) : retrait +0,38, masquage +0,07, vers oui (établi).
- « 55 » (contexte) : retrait +0,22, masquage +0,55, vers oui (établi).

Contre la réponse oui :
- « {" » (contexte) : retrait -1,21, masquage -0,24, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « " » (contexte) : retrait -1,44, masquage +5,40, vers non (incertain).
- « - » (contexte) : retrait -0,83, masquage +0,93, vers non (incertain).
- « ", » (contexte) : retrait -0,82, masquage +1,21, vers non (incertain).
- « ": » (contexte) : retrait +0,68, masquage -0,98, vers oui (incertain).
- « " » (contexte) : retrait -0,25, masquage +0,21, vers non (incertain).
- « " » (contexte) : retrait -0,20, masquage +7,50, vers non (incertain).
- « " » (contexte) : retrait +0,07, masquage -0,20, vers oui (incertain).
- « in » (question) : retrait -0,06, masquage +3,74, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « Berlin », la réponse devient non (score -4,08). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« Berlin », « Is », « employee ») fait reculer le score de +8,94 vers l'autre réponse ; la somme de leurs poids seuls vaut +14,11.
Sur 100 retraits de 3 mots tirés au hasard, 2 font reculer le score au moins autant : p = 0,030.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
