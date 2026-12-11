# age_b

Contexte : « Paul is younger than Marie. »
Question : « Is Paul older than Marie? »

## Réponse

Le modèle répond **oui** : P(oui) = 84,8 %, score m = z_oui − z_non = +2,87.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 85,5 %, score +2,95.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -0,08, masquage -0,61, vers non (établi).
- Question entière : retrait -0,53, masquage +2,78, vers non (incertain).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « Marie » (contexte) : retrait +2,09, masquage +0,05, vers oui (établi).
- « younger » (contexte) : retrait +2,08, masquage +0,45, vers oui (établi).
- « than » (contexte) : retrait +1,60, masquage +1,04, vers oui (établi).
- « Paul » (question) : retrait +1,40, masquage +1,86, vers oui (établi).
- « ? » (question) : retrait +1,33, masquage +2,37, vers oui (établi).
- « Is » (question) : retrait +1,05, masquage +1,58, vers oui (établi).
- « Marie » (question) : retrait +0,54, masquage +0,43, vers oui (établi).
- « older » (question) : retrait +0,16, masquage +1,58, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « . » (contexte) : retrait -1,00, masquage +1,83, vers non (incertain).
- « than » (question) : retrait +0,80, masquage -0,29, vers oui (incertain).
- « Paul » (contexte) : retrait +0,69, masquage -0,83, vers oui (incertain).
- « is » (contexte) : retrait +0,10, masquage -0,22, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « Marie », « younger », « than », « Paul », « ? », la réponse devient non (score -0,44). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« Marie », « younger », « than ») fait reculer le score de +1,68 vers l'autre réponse ; la somme de leurs poids seuls vaut +5,78.
Sur 100 retraits de 3 mots tirés au hasard, 56 font reculer le score au moins autant : p = 0,564.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
