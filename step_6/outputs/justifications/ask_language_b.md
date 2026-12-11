# ask_language_b

Contexte : « Leo speaks Spanish. »
Question : « Does Leo speak German? »

## Réponse

Le modèle répond **non** : P(oui) = 2,6 %, score m = z_oui − z_non = -6,05.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 66,8 %, score +1,16.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -7,22, masquage -6,79, vers non (établi).
- Question entière : retrait -13,25, masquage -8,70, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « German » (question) : retrait -10,88, masquage -13,20, vers non (établi).
- « Spanish » (contexte) : retrait -9,56, masquage -8,42, vers non (établi).
- « Leo » (question) : retrait -6,39, masquage -5,44, vers non (établi).
- « speaks » (contexte) : retrait -3,09, masquage -4,35, vers non (établi).
- « Leo » (contexte) : retrait -2,10, masquage -2,53, vers non (établi).
- « speak » (question) : retrait -1,93, masquage -2,67, vers non (établi).
- « . » (contexte) : retrait -0,26, masquage -6,63, vers non (établi).

Contre la réponse non :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « ? » (question) : retrait -3,58, masquage +0,40, vers non (incertain).
- « Does » (question) : retrait +2,42, masquage -0,51, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « German », la réponse devient oui (score +4,82). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« German », « Spanish », « Leo ») fait reculer le score de +11,22 vers l'autre réponse ; la somme de leurs poids seuls vaut +26,83.
Sur 100 retraits de 3 mots tirés au hasard, 10 font reculer le score au moins autant : p = 0,109.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
