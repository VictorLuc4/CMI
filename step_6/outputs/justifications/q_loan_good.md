# q_loan_good

Contexte : « The applicant has a stable job and no debt. The applicant is 34 years old. »
Question : « Should the loan be approved? »

## Réponse

Le modèle répond **oui** : P(oui) = 74,0 %, score m = z_oui − z_non = +1,74.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 64,0 %, score +0,96.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +0,78, masquage +2,30, vers oui (établi).
- Question entière : retrait +0,62, masquage +2,14, vers oui (établi).
- Phrase « The applicant is 34 years old. » : retrait -1,38, masquage +2,68, vers non (incertain).
- Phrase « The applicant has a stable job and no debt. » : retrait +0,32, masquage +2,12, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « approved » (question) : retrait +3,18, masquage +5,31, vers oui (établi).
- « job » (contexte) : retrait +2,02, masquage +1,03, vers oui (établi).
- « years » (contexte) : retrait +1,70, masquage +1,86, vers oui (établi).
- « . » (contexte) : retrait +1,50, masquage +3,42, vers oui (établi).
- « ? » (question) : retrait +1,20, masquage +0,85, vers oui (établi).
- « stable » (contexte) : retrait +1,19, masquage +1,86, vers oui (établi).
- « old » (contexte) : retrait +0,94, masquage +1,75, vers oui (établi).
- « applicant » (contexte) : retrait +0,90, masquage +1,81, vers oui (établi).
- « is » (contexte) : retrait +0,90, masquage +0,44, vers oui (établi).
- « has » (contexte) : retrait +0,67, masquage +0,99, vers oui (établi).
- « The » (contexte) : retrait +0,61, masquage +0,87, vers oui (établi).
- « 34 » (contexte) : retrait +0,35, masquage +4,22, vers oui (établi).
- « the » (question) : retrait +0,22, masquage +0,10, vers oui (établi).
- « applicant » (contexte) : retrait +0,13, masquage +0,44, vers oui (établi).

Contre la réponse oui :
- « The » (contexte) : retrait -1,44, masquage -0,06, vers non (établi).
- « . » (contexte) : retrait -0,77, masquage -0,74, vers non (établi).
- « loan » (question) : retrait -0,74, masquage -0,63, vers non (établi).
- « debt » (contexte) : retrait -0,03, masquage -0,61, vers non (établi).
- « no » (contexte) : retrait -0,02, masquage -0,50, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Should » (question) : retrait -0,75, masquage +1,77, vers non (incertain).
- « a » (contexte) : retrait -0,51, masquage +0,43, vers non (incertain).
- « and » (contexte) : retrait -0,42, masquage +0,74, vers non (incertain).
- « be » (question) : retrait +0,37, masquage -0,75, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « approved », la réponse devient non (score -1,44). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« approved », « job », « years ») fait reculer le score de +3,87 vers l'autre réponse ; la somme de leurs poids seuls vaut +6,90.
Sur 100 retraits de 3 mots tirés au hasard, 7 font reculer le score au moins autant : p = 0,079.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
