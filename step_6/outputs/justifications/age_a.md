# age_a

Contexte : « Paul is older than Marie. »
Question : « Is Paul older than Marie? »

## Réponse

Le modèle répond **oui** : P(oui) = 84,3 %, score m = z_oui − z_non = +2,80.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 85,5 %, score +2,95.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -0,15, masquage -0,68, vers non (établi).
- Question entière : retrait +0,02, masquage +2,92, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « Paul » (question) : retrait +3,85, masquage +1,40, vers oui (établi).
- « older » (contexte) : retrait +2,02, masquage +0,38, vers oui (établi).
- « Is » (question) : retrait +1,62, masquage +0,58, vers oui (établi).
- « older » (question) : retrait +1,03, masquage +1,12, vers oui (établi).
- « ? » (question) : retrait +0,53, masquage +1,83, vers oui (établi).
- « Marie » (question) : retrait +0,13, masquage +0,19, vers oui (établi).

Contre la réponse oui :
- « . » (contexte) : retrait -1,22, masquage -0,93, vers non (établi).
- « is » (contexte) : retrait -0,38, masquage -0,62, vers non (établi).
- « than » (contexte) : retrait -0,15, masquage -1,78, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Marie » (contexte) : retrait +1,48, masquage -0,43, vers oui (incertain).
- « than » (question) : retrait +1,03, masquage -1,22, vers oui (incertain).
- « Paul » (contexte) : retrait +0,52, masquage -0,26, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « Paul », la réponse devient non (score -1,05). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« Paul », « older », « Is ») fait reculer le score de +3,77 vers l'autre réponse ; la somme de leurs poids seuls vaut +7,48.
Sur 100 retraits de 3 mots tirés au hasard, 13 font reculer le score au moins autant : p = 0,139.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
