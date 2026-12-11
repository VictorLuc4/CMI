# q_invest_json_bad

Contexte : « {"company": "Borex", "revenue_growth_pct": -20, "debt": "high"} »
Question : « Is Borex a good investment? »

## Réponse

Le modèle répond **non** : P(oui) = 5,7 %, score m = z_oui − z_non = -4,67.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 39,3 %, score -0,73.
Le modèle répondrait donc déjà non sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -3,95, masquage -4,73, vers non (établi).
- Question entière : retrait -0,34, masquage -1,73, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « - » (contexte) : retrait -3,48, masquage -4,48, vers non (établi).
- « 20 » (contexte) : retrait -2,42, masquage -5,72, vers non (établi).
- « Borex » (question) : retrait -2,36, masquage -8,9e-03, vers non (établi).
- « {" » (contexte) : retrait -2,34, masquage -1,46, vers non (établi).
- « good » (question) : retrait -1,89, masquage -2,46, vers non (établi).
- « Is » (question) : retrait -1,63, masquage -2,72, vers non (établi).
- « a » (question) : retrait -1,51, masquage -0,83, vers non (établi).
- « revenue_growth_pct » (contexte) : retrait -1,15, masquage -2,42, vers non (établi).
- « , » (contexte) : retrait -0,96, masquage -2,79, vers non (établi).
- « " » (contexte) : retrait -0,70, masquage -2,30, vers non (établi).
- « ": » (contexte) : retrait -0,31, masquage -3,92, vers non (établi).

Contre la réponse non :
- « ? » (question) : retrait +0,75, masquage +0,57, vers oui (établi).
- « ", » (contexte) : retrait +0,71, masquage +0,16, vers oui (établi).
- « investment » (question) : retrait +0,04, masquage +0,18, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « debt » (contexte) : retrait +1,13, masquage -1,50, vers oui (incertain).
- « company » (contexte) : retrait -0,52, masquage +2,00, vers non (incertain).
- « high » (contexte) : retrait +0,51, masquage -1,15, vers oui (incertain).
- « " » (contexte) : retrait +0,43, masquage -0,04, vers oui (incertain).
- « " » (contexte) : retrait +0,42, masquage -0,96, vers oui (incertain).
- « " » (contexte) : retrait +0,42, masquage -0,05, vers oui (incertain).
- « Borex » (contexte) : retrait +0,37, masquage -0,59, vers oui (incertain).
- « " » (contexte) : retrait +0,33, masquage -0,17, vers oui (incertain).
- « ": » (contexte) : retrait -0,15, masquage +0,48, vers non (incertain).
- « } » (contexte) : retrait -0,11, masquage +0,30, vers non (incertain).
- « ": » (contexte) : retrait +0,03, masquage -0,49, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « - », « 20 », « Borex », la réponse devient oui (score +0,53). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« - », « 20 », « Borex ») fait reculer le score de +5,20 vers l'autre réponse ; la somme de leurs poids seuls vaut +8,26.
Sur 100 retraits de 3 mots tirés au hasard, 1 font reculer le score au moins autant : p = 0,020.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
