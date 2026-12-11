# charging_a

Contexte : « {"device": "phone", "charging": true} »
Question : « Is the phone charging? »

## Réponse

Le modèle répond **oui** : P(oui) = 96,1 %, score m = z_oui − z_non = +5,33.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 76,7 %, score +1,98.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +3,34, masquage +6,94, vers oui (établi).
- Question entière : retrait +1,98, masquage +5,75, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « device » (contexte) : retrait +5,46, masquage +5,21, vers oui (établi).
- « charging » (contexte) : retrait +5,36, masquage +5,36, vers oui (établi).
- « charging » (question) : retrait +4,24, masquage +1,69, vers oui (établi).
- « phone » (question) : retrait +3,65, masquage +0,47, vers oui (établi).
- « true » (contexte) : retrait +2,63, masquage +0,73, vers oui (établi).
- « phone » (contexte) : retrait +2,14, masquage +1,09, vers oui (établi).
- « ": » (contexte) : retrait +1,24, masquage +2,54, vers oui (établi).
- « ", » (contexte) : retrait +1,15, masquage +1,44, vers oui (établi).
- « ": » (contexte) : retrait +0,09, masquage +0,33, vers oui (établi).
- « the » (question) : retrait +0,04, masquage +2,91, vers oui (établi).

Contre la réponse oui :
- « } » (contexte) : retrait -0,32, masquage -0,04, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Is » (question) : retrait +2,79, masquage -0,52, vers oui (incertain).
- « " » (contexte) : retrait -1,75, masquage +0,82, vers non (incertain).
- « {" » (contexte) : retrait -1,26, masquage +3,86, vers non (incertain).
- « " » (contexte) : retrait -0,73, masquage +3,20, vers non (incertain).
- « ? » (question) : retrait -0,45, masquage +0,62, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « device », la réponse devient non (score -0,13). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« device », « charging », « charging ») fait reculer le score de +6,70 vers l'autre réponse ; la somme de leurs poids seuls vaut +15,05.
Sur 100 retraits de 3 mots tirés au hasard, 19 font reculer le score au moins autant : p = 0,198.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
