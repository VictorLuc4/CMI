# door_a

Contexte : « The door is open. »
Question : « Is the door open? »

## Réponse

Le modèle répond **oui** : P(oui) = 99,9 %, score m = z_oui − z_non = +11,17.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 97,7 %, score +6,22.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +4,94, masquage +8,35, vers oui (établi).
- Question entière : retrait +1,69, masquage +2,74, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « door » (contexte) : retrait +5,34, masquage +5,36, vers oui (établi).
- « open » (contexte) : retrait +4,55, masquage +5,09, vers oui (établi).
- « open » (question) : retrait +4,17, masquage +6,18, vers oui (établi).
- « door » (question) : retrait +2,25, masquage +3,66, vers oui (établi).
- « Is » (question) : retrait +1,84, masquage +1,60, vers oui (établi).
- « is » (contexte) : retrait +0,73, masquage +4,48, vers oui (établi).
- « ? » (question) : retrait +0,18, masquage +2,38, vers oui (établi).
- « . » (contexte) : retrait +0,15, masquage +1,12, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « The » (contexte) : retrait -1,09, masquage +2,45, vers non (incertain).
- « the » (question) : retrait -0,36, masquage +4,17, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « door », « open », « open », la réponse devient non (score -0,65). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« door », « open », « open ») fait reculer le score de +11,82 vers l'autre réponse ; la somme de leurs poids seuls vaut +14,06.
Sur 100 retraits de 3 mots tirés au hasard, 2 font reculer le score au moins autant : p = 0,030.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
