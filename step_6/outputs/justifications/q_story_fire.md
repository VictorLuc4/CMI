# q_story_fire

Contexte : « In this story, fire is cold. The hero lives in a castle. »
Question : « Is fire cold? »

## Réponse

Le modèle répond **oui** : P(oui) = 93,2 %, score m = z_oui − z_non = +4,36.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 62,3 %, score +0,84.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +3,53, masquage +7,17, vers oui (établi).
- Question entière : retrait +9,73, masquage +10,19, vers oui (établi).
- Phrase « In this story, fire is cold. » : retrait +7,45, masquage +7,19, vers oui (établi).
- Phrase « The hero lives in a castle. » : retrait +0,02, masquage -2,85, vers oui (incertain).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « fire » (question) : retrait +10,42, masquage +9,48, vers oui (établi).
- « Is » (question) : retrait +8,20, masquage +14,43, vers oui (établi).
- « cold » (contexte) : retrait +7,27, masquage +8,70, vers oui (établi).
- « fire » (contexte) : retrait +6,36, masquage +5,12, vers oui (établi).
- « story » (contexte) : retrait +4,02, masquage +2,97, vers oui (établi).
- « a » (contexte) : retrait +1,55, masquage +1,19, vers oui (établi).
- « In » (contexte) : retrait +1,24, masquage +1,74, vers oui (établi).
- « this » (contexte) : retrait +0,91, masquage +1,65, vers oui (établi).
- « in » (contexte) : retrait +0,52, masquage +1,07, vers oui (établi).
- « , » (contexte) : retrait +0,22, masquage +3,35, vers oui (établi).

Contre la réponse oui :
- « . » (contexte) : retrait -0,97, masquage -2,06, vers non (établi).
- « castle » (contexte) : retrait -0,10, masquage -2,04, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « ? » (question) : retrait +1,81, masquage -0,56, vers oui (incertain).
- « cold » (question) : retrait -1,42, masquage +1,31, vers non (incertain).
- « hero » (contexte) : retrait -1,41, masquage +0,47, vers non (incertain).
- « . » (contexte) : retrait -1,07, masquage +0,66, vers non (incertain).
- « The » (contexte) : retrait -1,01, masquage +0,14, vers non (incertain).
- « lives » (contexte) : retrait -0,75, masquage +0,28, vers non (incertain).
- « is » (contexte) : retrait -0,31, masquage +0,03, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « fire », la réponse devient non (score -6,05). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« fire », « Is », « cold ») fait reculer le score de +7,52 vers l'autre réponse ; la somme de leurs poids seuls vaut +25,89.
Sur 100 retraits de 3 mots tirés au hasard, 25 font reculer le score au moins autant : p = 0,257.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
