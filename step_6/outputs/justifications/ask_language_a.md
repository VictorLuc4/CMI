# ask_language_a

Contexte : « Leo speaks Spanish. »
Question : « Does Leo speak Spanish? »

## Réponse

Le modèle répond **oui** : P(oui) = 99,0 %, score m = z_oui − z_non = +7,71.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 77,6 %, score +2,07.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +5,64, masquage +6,62, vers oui (établi).
- Question entière : retrait +0,51, masquage +5,06, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « Spanish » (contexte) : retrait +5,97, masquage +5,08, vers oui (établi).
- « speaks » (contexte) : retrait +4,83, masquage +6,97, vers oui (établi).
- « speak » (question) : retrait +4,33, masquage +2,88, vers oui (établi).
- « Spanish » (question) : retrait +2,88, masquage +0,56, vers oui (établi).
- « Does » (question) : retrait +2,20, masquage +2,10, vers oui (établi).
- « Leo » (contexte) : retrait +2,01, masquage +5,29, vers oui (établi).
- « ? » (question) : retrait +0,13, masquage +4,65, vers oui (établi).
- « . » (contexte) : retrait +0,06, masquage +1,54, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Leo » (question) : retrait +0,13, masquage -1,11, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « Spanish », « speaks », « speak », la réponse devient non (score -4,83). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« Spanish », « speaks », « speak ») fait reculer le score de +12,54 vers l'autre réponse ; la somme de leurs poids seuls vaut +15,13.
Sur 100 retraits de 3 mots tirés au hasard, 1 font reculer le score au moins autant : p = 0,020.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
