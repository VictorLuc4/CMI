# ask_drink_a

Contexte : « Anna ordered tea. »
Question : « Did Anna order tea? »

## Réponse

Le modèle répond **oui** : P(oui) = 99,0 %, score m = z_oui − z_non = +7,67.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 94,4 %, score +4,70.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +2,97, masquage +1,58, vers oui (établi).
- Question entière : retrait -0,64, masquage +0,47, vers non (incertain).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « order » (question) : retrait +4,16, masquage +5,78, vers oui (établi).
- « tea » (contexte) : retrait +3,64, masquage +3,76, vers oui (établi).
- « ordered » (contexte) : retrait +2,53, masquage +6,36, vers oui (établi).
- « Anna » (contexte) : retrait +1,21, masquage +1,79, vers oui (établi).
- « tea » (question) : retrait +0,53, masquage +3,70, vers oui (établi).
- « ? » (question) : retrait +0,44, masquage +5,16, vers oui (établi).

Contre la réponse oui :
- « Anna » (question) : retrait -1,72, masquage -0,10, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « . » (contexte) : retrait -1,54, masquage +0,99, vers non (incertain).
- « Did » (question) : retrait -0,27, masquage +0,18, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « order », « tea », « ordered », « Anna », « tea », la réponse devient non (score -1,26). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« order », « tea », « ordered ») fait reculer le score de +3,62 vers l'autre réponse ; la somme de leurs poids seuls vaut +10,33.
Sur 100 retraits de 3 mots tirés au hasard, 31 font reculer le score au moins autant : p = 0,317.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
