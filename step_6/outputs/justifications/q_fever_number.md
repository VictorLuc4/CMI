# q_fever_number

Contexte : « The patient's temperature is 40 degrees Celsius. The patient is 50 years old. »
Question : « Does the patient have a fever? »

## Réponse

Le modèle répond **oui** : P(oui) = 91,4 %, score m = z_oui − z_non = +3,94.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 92,0 %, score +4,08.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -0,14, masquage +2,37, vers non (incertain).
- Question entière : retrait +6,09, masquage +5,34, vers oui (établi).
- Phrase « The patient's temperature is 40 degrees Celsius. » : retrait +7,45, masquage +4,40, vers oui (établi).
- Phrase « The patient is 50 years old. » : retrait -0,17, masquage -0,55, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « fever » (question) : retrait +8,72, masquage +8,16, vers oui (établi).
- « is » (contexte) : retrait +1,94, masquage +1,65, vers oui (établi).
- « patient's » (contexte) : retrait +1,28, masquage +0,93, vers oui (établi).
- « is » (contexte) : retrait +1,11, masquage +0,07, vers oui (établi).
- « old » (contexte) : retrait +0,84, masquage +0,28, vers oui (établi).
- « patient » (question) : retrait +0,82, masquage +0,50, vers oui (établi).
- « have » (question) : retrait +0,79, masquage +0,72, vers oui (établi).
- « Does » (question) : retrait +0,61, masquage +0,81, vers oui (établi).
- « the » (question) : retrait +0,49, masquage +1,20, vers oui (établi).

Contre la réponse oui :
- « a » (question) : retrait -2,40, masquage -0,30, vers non (établi).
- « 50 » (contexte) : retrait -1,69, masquage -2,82, vers non (établi).
- « 40 » (contexte) : retrait -1,25, masquage -2,37, vers non (établi).
- « The » (contexte) : retrait -0,07, masquage -0,07, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « . » (contexte) : retrait +1,29, masquage -0,02, vers oui (incertain).
- « ? » (question) : retrait -1,03, masquage +2,10, vers non (incertain).
- « degrees » (contexte) : retrait +0,77, masquage -3,06, vers oui (incertain).
- « years » (contexte) : retrait +0,50, masquage -1,43, vers oui (incertain).
- « Celsius » (contexte) : retrait +0,48, masquage -0,29, vers oui (incertain).
- « . » (contexte) : retrait +0,32, masquage -0,07, vers oui (incertain).
- « temperature » (contexte) : retrait +0,19, masquage -2,72, vers oui (incertain).
- « The » (contexte) : retrait +0,10, masquage -0,20, vers oui (incertain).
- « patient » (contexte) : retrait +0,03, masquage -0,71, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « fever », la réponse devient non (score -4,78). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« fever », « is », « patient's ») fait reculer le score de +8,48 vers l'autre réponse ; la somme de leurs poids seuls vaut +11,93.
Sur 100 retraits de 3 mots tirés au hasard, 3 font reculer le score au moins autant : p = 0,040.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
