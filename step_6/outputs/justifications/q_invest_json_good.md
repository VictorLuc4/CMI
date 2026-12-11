# q_invest_json_good

Contexte : « {"company": "Acme", "revenue_growth_pct": 35, "debt": "low"} »
Question : « Is Acme a good investment? »

## Réponse

Le modèle répond **oui** : P(oui) = 57,8 %, score m = z_oui − z_non = +0,53.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 51,6 %, score +0,11.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +0,42, masquage +0,41, vers oui (établi).
- Question entière : retrait -0,13, masquage +2,67, vers non (incertain).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « debt » (contexte) : retrait +2,53, masquage +3,59, vers oui (établi).
- « low » (contexte) : retrait +1,74, masquage +1,30, vers oui (établi).
- « Acme » (contexte) : retrait +0,67, masquage +0,10, vers oui (établi).
- « " » (contexte) : retrait +0,66, masquage +1,78, vers oui (établi).
- « good » (question) : retrait +0,53, masquage +2,69, vers oui (établi).
- « Is » (question) : retrait +0,18, masquage +0,71, vers oui (établi).
- « " » (contexte) : retrait +0,01, masquage +2,31, vers oui (établi).

Contre la réponse oui :
- « investment » (question) : retrait -1,45, masquage -1,26, vers non (établi).
- « a » (question) : retrait -1,01, masquage -0,31, vers non (établi).
- « Acme » (question) : retrait -0,98, masquage -0,05, vers non (établi).
- « revenue_growth_pct » (contexte) : retrait -0,95, masquage -1,20, vers non (établi).
- « {" » (contexte) : retrait -0,92, masquage -1,52, vers non (établi).
- « 35 » (contexte) : retrait -0,90, masquage -0,84, vers non (établi).
- « ": » (contexte) : retrait -0,83, masquage -1,32, vers non (établi).
- « " » (contexte) : retrait -0,83, masquage -2,73, vers non (établi).
- « ? » (question) : retrait -0,65, masquage -5,4e-03, vers non (établi).
- « ": » (contexte) : retrait -0,59, masquage -0,09, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « company » (contexte) : retrait -1,64, masquage +0,50, vers non (incertain).
- « " » (contexte) : retrait +0,37, masquage -0,03, vers oui (incertain).
- « , » (contexte) : retrait +0,33, masquage -0,58, vers oui (incertain).
- « ": » (contexte) : retrait +0,31, masquage -0,05, vers oui (incertain).
- « ", » (contexte) : retrait +0,21, masquage -0,26, vers oui (incertain).
- « } » (contexte) : retrait -0,09, masquage +0,27, vers non (incertain).
- « " » (contexte) : retrait +0,06, masquage -0,32, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « debt », la réponse devient non (score -2,00). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« debt », « low », « Acme ») fait reculer le score de +2,16 vers l'autre réponse ; la somme de leurs poids seuls vaut +4,94.
Sur 100 retraits de 3 mots tirés au hasard, 15 font reculer le score au moins autant : p = 0,158.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
