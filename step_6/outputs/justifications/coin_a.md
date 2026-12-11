# coin_a

Contexte : « The coin landed on heads. »
Question : « Did the coin land on heads? »

## Réponse

Le modèle répond **oui** : P(oui) = 98,7 %, score m = z_oui − z_non = +7,27.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 90,4 %, score +3,74.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +3,53, masquage +6,90, vers oui (établi).
- Question entière : retrait +1,30, masquage +5,85, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « heads » (contexte) : retrait +5,32, masquage +5,80, vers oui (établi).
- « heads » (question) : retrait +4,35, masquage +14,56, vers oui (établi).
- « coin » (contexte) : retrait +2,59, masquage +1,55, vers oui (établi).
- « landed » (contexte) : retrait +2,47, masquage +0,78, vers oui (établi).
- « Did » (question) : retrait +2,44, masquage +2,02, vers oui (établi).
- « on » (question) : retrait +1,78, masquage +10,80, vers oui (établi).
- « land » (question) : retrait +1,77, masquage +2,01, vers oui (établi).
- « on » (contexte) : retrait +1,30, masquage +10,22, vers oui (établi).
- « coin » (question) : retrait +0,77, masquage +3,28, vers oui (établi).
- « the » (question) : retrait +0,62, masquage +5,49, vers oui (établi).
- « The » (contexte) : retrait +0,31, masquage +0,31, vers oui (établi).
- « ? » (question) : retrait +0,27, masquage +5,93, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « . » (contexte) : retrait -0,36, masquage +7,95, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « heads », « heads », « coin », la réponse devient non (score -0,28). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« heads », « heads », « coin ») fait reculer le score de +7,55 vers l'autre réponse ; la somme de leurs poids seuls vaut +12,26.
Sur 100 retraits de 3 mots tirés au hasard, 9 font reculer le score au moins autant : p = 0,099.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
