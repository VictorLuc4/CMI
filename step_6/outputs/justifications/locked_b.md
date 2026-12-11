# locked_b

Contexte : « {"account": "u-9", "locked": false} »
Question : « Is the account locked? »

## Réponse

Le modèle répond **non** : P(oui) = 34,0 %, score m = z_oui − z_non = -1,10.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 12,1 %, score -3,30.
Le modèle répondrait donc déjà non sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +2,20, masquage +4,29, vers oui (établi).
- Question entière : retrait +1,77, masquage +0,47, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « false » (contexte) : retrait -3,23, masquage -1,90, vers non (établi).
- « Is » (question) : retrait -2,25, masquage -1,54, vers non (établi).
- « account » (question) : retrait -1,78, masquage -2,65, vers non (établi).
- « ? » (question) : retrait -1,22, masquage -2,05, vers non (établi).
- « ": » (contexte) : retrait -1,10, masquage -3,93, vers non (établi).
- « 9 » (contexte) : retrait -0,71, masquage -0,53, vers non (établi).

Contre la réponse non :
- « account » (contexte) : retrait +7,37, masquage +8,75, vers oui (établi).
- « locked » (contexte) : retrait +6,28, masquage +2,58, vers oui (établi).
- « locked » (question) : retrait +3,54, masquage +0,40, vers oui (établi).
- « the » (question) : retrait +1,83, masquage +1,37, vers oui (établi).
- « u » (contexte) : retrait +1,31, masquage +0,12, vers oui (établi).
- « " » (contexte) : retrait +0,59, masquage +0,57, vers oui (établi).
- « {" » (contexte) : retrait +0,31, masquage +3,01, vers oui (établi).
- « ", » (contexte) : retrait +0,30, masquage +0,17, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « } » (contexte) : retrait +1,05, masquage -1,43, vers oui (incertain).
- « - » (contexte) : retrait -0,56, masquage +1,05, vers non (incertain).
- « ": » (contexte) : retrait -0,48, masquage +1,55, vers non (incertain).
- « " » (contexte) : retrait -0,13, masquage +0,73, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « false », la réponse devient oui (score +2,13). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« false », « Is », « account ») fait reculer le score de +1,47 vers l'autre réponse ; la somme de leurs poids seuls vaut +7,26.
Sur 100 retraits de 3 mots tirés au hasard, 22 font reculer le score au moins autant : p = 0,228.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
