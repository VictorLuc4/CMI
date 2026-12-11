# q_museum

Contexte : « The museum is closed on Mondays. Today is a sunny day. »
Question : « Is the museum closed on Mondays? »

## Réponse

Le modèle répond **oui** : P(oui) = 93,8 %, score m = z_oui − z_non = +4,53.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 79,5 %, score +2,26.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +2,27, masquage +9,95, vers oui (établi).
- Question entière : retrait +8,89, masquage +8,83, vers oui (établi).
- Phrase « The museum is closed on Mondays. » : retrait +5,63, masquage +11,48, vers oui (établi).
- Phrase « Today is a sunny day. » : retrait -1,45, masquage -1,55, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « closed » (contexte) : retrait +12,85, masquage +6,31, vers oui (établi).
- « Mondays » (contexte) : retrait +3,94, masquage +0,61, vers oui (établi).
- « closed » (question) : retrait +2,68, masquage +0,69, vers oui (établi).
- « is » (contexte) : retrait +2,15, masquage +3,65, vers oui (établi).
- « The » (contexte) : retrait +1,67, masquage +0,28, vers oui (établi).
- « . » (contexte) : retrait +1,10, masquage +0,33, vers oui (établi).

Contre la réponse oui :
- « sunny » (contexte) : retrait -3,43, masquage -3,74, vers non (établi).
- « . » (contexte) : retrait -3,08, masquage -1,17, vers non (établi).
- « ? » (question) : retrait -1,58, masquage -2,55, vers non (établi).
- « the » (question) : retrait -1,58, masquage -1,80, vers non (établi).
- « museum » (question) : retrait -1,40, masquage -1,13, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Mondays » (question) : retrait -3,78, masquage +3,14, vers non (incertain).
- « Today » (contexte) : retrait +3,69, masquage -1,30, vers oui (incertain).
- « day » (contexte) : retrait +3,48, masquage -3,84, vers oui (incertain).
- « museum » (contexte) : retrait +2,42, masquage -1,31, vers oui (incertain).
- « a » (contexte) : retrait +2,27, masquage -1,93, vers oui (incertain).
- « on » (contexte) : retrait -2,03, masquage +0,05, vers non (incertain).
- « on » (question) : retrait -0,82, masquage +1,71, vers non (incertain).
- « Is » (question) : retrait +0,46, masquage -2,10, vers oui (incertain).
- « is » (contexte) : retrait +0,12, masquage -1,53, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « closed », la réponse devient non (score -8,32). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« closed », « Mondays », « closed ») fait reculer le score de +8,34 vers l'autre réponse ; la somme de leurs poids seuls vaut +19,46.
Sur 100 retraits de 3 mots tirés au hasard, 9 font reculer le score au moins autant : p = 0,099.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
