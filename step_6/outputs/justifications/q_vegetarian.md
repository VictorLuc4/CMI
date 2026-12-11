# q_vegetarian

Contexte : « Sarah is a vegetarian. She lives near the station. »
Question : « Does Sarah eat meat? »

## Réponse

Le modèle répond **oui** : P(oui) = 50,9 %, score m = z_oui − z_non = +0,06.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 35,7 %, score -0,98.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait +1,04, masquage -3,28, vers oui (incertain).
- Question entière : retrait +2,80, masquage +0,65, vers oui (établi).
- Phrase « Sarah is a vegetarian. » : retrait +3,26, masquage +2,74, vers oui (établi).
- Phrase « She lives near the station. » : retrait -1,96, masquage -3,48, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « vegetarian » (contexte) : retrait +4,32, masquage +2,47, vers oui (établi).
- « Does » (question) : retrait +2,44, masquage +3,48, vers oui (établi).
- « eat » (question) : retrait +1,84, masquage +2,94, vers oui (établi).
- « Sarah » (question) : retrait +1,27, masquage +3,03, vers oui (établi).

Contre la réponse oui :
- « ? » (question) : retrait -2,40, masquage -1,37, vers non (établi).
- « station » (contexte) : retrait -1,60, masquage -1,45, vers non (établi).
- « lives » (contexte) : retrait -1,47, masquage -1,66, vers non (établi).
- « near » (contexte) : retrait -1,27, masquage -0,21, vers non (établi).
- « She » (contexte) : retrait -1,04, masquage -0,15, vers non (établi).
- « . » (contexte) : retrait -0,95, masquage -0,70, vers non (établi).
- « is » (contexte) : retrait -0,75, masquage -2,22, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « . » (contexte) : retrait -1,63, masquage +1,56, vers non (incertain).
- « the » (contexte) : retrait -0,57, masquage +0,37, vers non (incertain).
- « meat » (question) : retrait -0,23, masquage +8,7e-04, vers non (incertain).
- « Sarah » (contexte) : retrait +0,19, masquage -1,24, vers oui (incertain).
- « a » (contexte) : retrait -0,11, masquage +3,32, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « vegetarian », la réponse devient non (score -4,26). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« vegetarian », « Does », « eat ») fait reculer le score de +5,37 vers l'autre réponse ; la somme de leurs poids seuls vaut +8,60.
Sur 100 retraits de 3 mots tirés au hasard, 5 font reculer le score au moins autant : p = 0,059.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
