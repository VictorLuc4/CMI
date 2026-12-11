# exam_a

Contexte : « The student passed the exam. »
Question : « Did the student pass the exam? »

## Réponse

Le modèle répond **oui** : P(oui) = 99,7 %, score m = z_oui − z_non = +9,51.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 91,8 %, score +4,03.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +5,48, masquage +8,46, vers oui (établi).
- Question entière : retrait +1,37, masquage +3,51, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « passed » (contexte) : retrait +8,87, masquage +8,24, vers oui (établi).
- « pass » (question) : retrait +4,16, masquage +6,48, vers oui (établi).
- « exam » (contexte) : retrait +4,00, masquage +1,99, vers oui (établi).
- « exam » (question) : retrait +2,81, masquage +4,51, vers oui (établi).
- « student » (contexte) : retrait +2,76, masquage +2,62, vers oui (établi).
- « student » (question) : retrait +1,66, masquage +2,58, vers oui (établi).
- « the » (contexte) : retrait +1,31, masquage +4,09, vers oui (établi).
- « Did » (question) : retrait +1,19, masquage +1,38, vers oui (établi).
- « the » (question) : retrait +0,34, masquage +2,68, vers oui (établi).
- « The » (contexte) : retrait +0,07, masquage +1,90, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « . » (contexte) : retrait -2,98, masquage +0,08, vers non (incertain).
- « the » (question) : retrait -0,89, masquage +0,22, vers non (incertain).
- « ? » (question) : retrait -0,72, masquage +1,58, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « passed », « pass », « exam », « exam », « student », « student », « the », « Did », la réponse devient non (score -0,60). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« passed », « pass », « exam ») fait reculer le score de +8,45 vers l'autre réponse ; la somme de leurs poids seuls vaut +17,03.
Sur 100 retraits de 3 mots tirés au hasard, 8 font reculer le score au moins autant : p = 0,089.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
