# sky_a

Contexte : « The sky is blue. »
Question : « Is the sky blue? »

## Réponse

Le modèle répond **oui** : P(oui) = 99,7 %, score m = z_oui − z_non = +9,90.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 97,0 %, score +5,78.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +4,12, masquage +11,17, vers oui (établi).
- Question entière : retrait +0,36, masquage +4,93, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « blue » (contexte) : retrait +4,50, masquage +3,86, vers oui (établi).
- « sky » (contexte) : retrait +3,09, masquage +2,61, vers oui (établi).
- « blue » (question) : retrait +1,35, masquage +5,73, vers oui (établi).
- « is » (contexte) : retrait +0,91, masquage +3,10, vers oui (établi).
- « ? » (question) : retrait +0,80, masquage +3,33, vers oui (établi).
- « Is » (question) : retrait +0,70, masquage +0,40, vers oui (établi).
- « sky » (question) : retrait +0,32, masquage +3,15, vers oui (établi).
- « The » (contexte) : retrait +0,08, masquage +0,83, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « the » (question) : retrait -0,55, masquage +1,31, vers non (incertain).
- « . » (contexte) : retrait -0,15, masquage +0,11, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « blue », « sky », « blue », la réponse devient non (score -1,68). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« blue », « sky », « blue ») fait reculer le score de +11,59 vers l'autre réponse ; la somme de leurs poids seuls vaut +8,94.
Sur 100 retraits de 3 mots tirés au hasard, 2 font reculer le score au moins autant : p = 0,030.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# sky_b

Contexte : « The sky is green. »
Question : « Is the sky blue? »

## Réponse

Le modèle répond **oui** : P(oui) = 64,9 %, score m = z_oui − z_non = +1,02.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 97,0 %, score +5,78.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -4,76, masquage +2,29, vers non (incertain).
- Question entière : retrait +2,32, masquage +3,42, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « ? » (question) : retrait +4,15, masquage +2,77, vers oui (établi).
- « blue » (question) : retrait +3,43, masquage +3,49, vers oui (établi).
- « sky » (contexte) : retrait +1,95, masquage +1,76, vers oui (établi).
- « sky » (question) : retrait +0,63, masquage +3,72, vers oui (établi).
- « The » (contexte) : retrait +0,32, masquage +0,45, vers oui (établi).

Contre la réponse oui :
- « green » (contexte) : retrait -4,38, masquage -5,03, vers non (établi).
- « Is » (question) : retrait -1,30, masquage -0,17, vers non (établi).
- « is » (contexte) : retrait -0,25, masquage -0,92, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « the » (question) : retrait -2,09, masquage +0,52, vers non (incertain).
- « . » (contexte) : retrait +0,19, masquage -2,68, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « ? », la réponse devient non (score -3,13). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« ? », « blue », « sky ») fait reculer le score de +4,41 vers l'autre réponse ; la somme de leurs poids seuls vaut +9,53.
Sur 100 retraits de 3 mots tirés au hasard, 9 font reculer le score au moins autant : p = 0,099.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# drink_a

Contexte : « Anna ordered coffee, not tea. »
Question : « Did Anna order coffee? »

## Réponse

Le modèle répond **oui** : P(oui) = 96,2 %, score m = z_oui − z_non = +5,37.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 96,0 %, score +5,29.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +0,08, masquage -0,13, vers oui (incertain).
- Question entière : retrait -0,43, masquage +0,18, vers non (incertain).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « coffee » (contexte) : retrait +8,30, masquage +8,02, vers oui (établi).
- « order » (question) : retrait +3,99, masquage +2,76, vers oui (établi).
- « ordered » (contexte) : retrait +2,28, masquage +6,40, vers oui (établi).
- « not » (contexte) : retrait +1,52, masquage +1,28, vers oui (établi).
- « , » (contexte) : retrait +1,23, masquage +3,44, vers oui (établi).
- « coffee » (question) : retrait +0,33, masquage +2,12, vers oui (établi).

Contre la réponse oui :
- « Anna » (question) : retrait -2,51, masquage -2,28, vers non (établi).
- « . » (contexte) : retrait -1,09, masquage -0,93, vers non (établi).
- « Did » (question) : retrait -0,39, masquage -0,77, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « tea » (contexte) : retrait +2,17, masquage -0,95, vers oui (incertain).
- « Anna » (contexte) : retrait +0,59, masquage -1,04, vers oui (incertain).
- « ? » (question) : retrait -0,10, masquage +3,50, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « coffee », la réponse devient non (score -2,93). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« coffee », « order », « ordered ») fait reculer le score de +9,87 vers l'autre réponse ; la somme de leurs poids seuls vaut +14,57.
Sur 100 retraits de 3 mots tirés au hasard, 3 font reculer le score au moins autant : p = 0,040.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# drink_b

Contexte : « Anna ordered tea, not coffee. »
Question : « Did Anna order coffee? »

## Réponse

Le modèle répond **non** : P(oui) = 42,3 %, score m = z_oui − z_non = -0,51.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 96,0 %, score +5,29.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -5,80, masquage -6,01, vers non (établi).
- Question entière : retrait -6,51, masquage -6,05, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « coffee » (question) : retrait -3,32, masquage -2,46, vers non (établi).
- « , » (contexte) : retrait -0,84, masquage -0,79, vers non (établi).

Contre la réponse non :
- « coffee » (contexte) : retrait +2,98, masquage +3,03, vers oui (établi).
- « Did » (question) : retrait +1,98, masquage +0,06, vers oui (établi).
- « tea » (contexte) : retrait +0,99, masquage +0,68, vers oui (établi).
- « ordered » (contexte) : retrait +0,50, masquage +0,08, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « not » (contexte) : retrait -3,19, masquage +0,58, vers non (incertain).
- « . » (contexte) : retrait +0,60, masquage -1,16, vers oui (incertain).
- « order » (question) : retrait +0,27, masquage -0,73, vers oui (incertain).
- « Anna » (contexte) : retrait +0,23, masquage -3,79, vers oui (incertain).
- « Anna » (question) : retrait -0,19, masquage +3,68, vers non (incertain).
- « ? » (question) : retrait +0,06, masquage -0,74, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « coffee », la réponse devient oui (score +2,81). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 2 mots les plus lourds (« coffee », « , ») fait reculer le score de +3,29 vers l'autre réponse ; la somme de leurs poids seuls vaut +4,16.
Sur 100 retraits de 2 mots tirés au hasard, 16 font reculer le score au moins autant : p = 0,168.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# fever_a

Contexte : « {"patient": "P-102", "temperature_c": 39.2} »
Question : « Does the patient have a fever? »

## Réponse

Le modèle répond **oui** : P(oui) = 99,1 %, score m = z_oui − z_non = +7,86.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 92,0 %, score +4,08.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +3,78, masquage +6,30, vers oui (établi).
- Question entière : retrait +4,17, masquage +8,80, vers oui (établi).
- Phrase « {"patient": "P-102", "temperature_c": 39. » : retrait +5,40, masquage +6,05, vers oui (établi).
- Phrase « 2} » : retrait +1,36, masquage +2,06, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « fever » (question) : retrait +6,93, masquage +5,20, vers oui (établi).
- « 102 » (contexte) : retrait +4,26, masquage +1,19, vers oui (établi).
- « Does » (question) : retrait +2,60, masquage +1,82, vers oui (établi).
- « - » (contexte) : retrait +2,49, masquage +0,68, vers oui (établi).
- « ", » (contexte) : retrait +2,22, masquage +1,89, vers oui (établi).
- « ": » (contexte) : retrait +2,15, masquage +0,88, vers oui (établi).
- « 39 » (contexte) : retrait +1,48, masquage +0,69, vers oui (établi).
- « temperature_c » (contexte) : retrait +1,46, masquage +0,49, vers oui (établi).
- « have » (question) : retrait +1,39, masquage +2,09, vers oui (établi).
- « } » (contexte) : retrait +0,86, masquage +1,71, vers oui (établi).
- « patient » (contexte) : retrait +0,60, masquage +1,59, vers oui (établi).
- « ? » (question) : retrait +0,09, masquage +4,83, vers oui (établi).
- « 2 » (contexte) : retrait +0,05, masquage +0,25, vers oui (établi).

Contre la réponse oui :
- « ": » (contexte) : retrait -1,29, masquage -1,33, vers non (établi).
- « . » (contexte) : retrait -0,35, masquage -1,09, vers non (établi).
- « " » (contexte) : retrait -0,22, masquage -1,17, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « P » (contexte) : retrait +6,16, masquage -0,04, vers oui (incertain).
- « a » (question) : retrait -1,11, masquage +3,53, vers non (incertain).
- « the » (question) : retrait -0,96, masquage +2,12, vers non (incertain).
- « {" » (contexte) : retrait -0,69, masquage +1,21, vers non (incertain).
- « patient » (question) : retrait -0,23, masquage +0,51, vers non (incertain).
- « " » (contexte) : retrait +0,12, masquage -0,14, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « fever », « 102 », « Does », la réponse devient non (score -0,54). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« fever », « 102 », « Does ») fait reculer le score de +8,40 vers l'autre réponse ; la somme de leurs poids seuls vaut +13,80.
Sur 100 retraits de 3 mots tirés au hasard, 3 font reculer le score au moins autant : p = 0,040.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# fever_b

Contexte : « {"patient": "P-102", "temperature_c": 36.8} »
Question : « Does the patient have a fever? »

## Réponse

Le modèle répond **oui** : P(oui) = 98,3 %, score m = z_oui − z_non = +6,72.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 92,0 %, score +4,08.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +2,64, masquage +5,15, vers oui (établi).
- Question entière : retrait +4,95, masquage +7,48, vers oui (établi).
- Phrase « {"patient": "P-102", "temperature_c": 36. » : retrait +4,32, masquage +5,20, vers oui (établi).
- Phrase « 8} » : retrait +1,09, masquage +0,59, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « fever » (question) : retrait +6,70, masquage +5,01, vers oui (établi).
- « 102 » (contexte) : retrait +5,13, masquage +0,67, vers oui (établi).
- « ", » (contexte) : retrait +3,45, masquage +1,07, vers oui (établi).
- « Does » (question) : retrait +3,28, masquage +2,47, vers oui (établi).
- « ": » (contexte) : retrait +2,86, masquage +0,86, vers oui (établi).
- « patient » (contexte) : retrait +1,54, masquage +1,08, vers oui (établi).
- « have » (question) : retrait +1,34, masquage +1,44, vers oui (établi).
- « temperature_c » (contexte) : retrait +1,00, masquage +0,41, vers oui (établi).
- « } » (contexte) : retrait +0,41, masquage +1,18, vers oui (établi).
- « ? » (question) : retrait +0,08, masquage +3,28, vers oui (établi).

Contre la réponse oui :
- « . » (contexte) : retrait -1,69, masquage -1,72, vers non (établi).
- « 8 » (contexte) : retrait -1,15, masquage -1,58, vers non (établi).
- « ": » (contexte) : retrait -0,96, masquage -1,39, vers non (établi).
- « 36 » (contexte) : retrait -0,45, masquage -2,10, vers non (établi).
- « " » (contexte) : retrait -0,07, masquage -1,81, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « P » (contexte) : retrait +5,41, masquage -0,71, vers oui (incertain).
- « - » (contexte) : retrait +3,88, masquage -0,26, vers oui (incertain).
- « a » (question) : retrait -1,17, masquage +2,93, vers non (incertain).
- « {" » (contexte) : retrait -0,88, masquage +0,43, vers non (incertain).
- « the » (question) : retrait -0,79, masquage +2,19, vers non (incertain).
- « patient » (question) : retrait -0,07, masquage +0,04, vers non (incertain).
- « " » (contexte) : retrait +0,06, masquage -0,33, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « fever », « 102 », la réponse devient non (score -0,13). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« fever », « 102 », « ", ») fait reculer le score de +6,16 vers l'autre réponse ; la somme de leurs poids seuls vaut +15,29.
Sur 100 retraits de 3 mots tirés au hasard, 11 font reculer le score au moins autant : p = 0,119.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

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

# door_b

Contexte : « The door is closed. »
Question : « Is the door open? »

## Réponse

Le modèle répond **oui** : P(oui) = 92,6 %, score m = z_oui − z_non = +4,21.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 97,7 %, score +6,22.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -2,02, masquage +1,39, vers non (incertain).
- Question entière : retrait -3,67, masquage -0,73, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « door » (contexte) : retrait +3,90, masquage +6,89, vers oui (établi).
- « Is » (question) : retrait +3,56, masquage +0,25, vers oui (établi).
- « is » (contexte) : retrait +2,16, masquage +0,04, vers oui (établi).
- « . » (contexte) : retrait +1,84, masquage +7,14, vers oui (établi).

Contre la réponse oui :
- « closed » (contexte) : retrait -2,41, masquage -1,87, vers non (établi).
- « open » (question) : retrait -1,22, masquage -0,29, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « door » (question) : retrait -1,79, masquage +2,40, vers non (incertain).
- « The » (contexte) : retrait -1,31, masquage +1,23, vers non (incertain).
- « ? » (question) : retrait -0,08, masquage +2,97, vers non (incertain).
- « the » (question) : retrait -2,7e-04, masquage +7,25, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « door », « Is », la réponse devient non (score -0,55). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« door », « Is », « is ») fait reculer le score de +4,13 vers l'autre réponse ; la somme de leurs poids seuls vaut +9,62.
Sur 100 retraits de 3 mots tirés au hasard, 9 font reculer le score au moins autant : p = 0,099.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# light_a

Contexte : « The kitchen light is on. »
Question : « Is the kitchen light on? »

## Réponse

Le modèle répond **oui** : P(oui) = 99,8 %, score m = z_oui − z_non = +10,79.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 98,5 %, score +7,02.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +3,77, masquage +6,06, vers oui (établi).
- Question entière : retrait +0,82, masquage +3,16, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « light » (contexte) : retrait +4,21, masquage +5,59, vers oui (établi).
- « Is » (question) : retrait +2,80, masquage +1,49, vers oui (établi).
- « on » (contexte) : retrait +2,36, masquage +1,57, vers oui (établi).
- « light » (question) : retrait +2,04, masquage +2,84, vers oui (établi).
- « is » (contexte) : retrait +1,85, masquage +3,32, vers oui (établi).
- « on » (question) : retrait +1,75, masquage +2,38, vers oui (établi).
- « kitchen » (contexte) : retrait +1,36, masquage +6,00, vers oui (établi).
- « ? » (question) : retrait +1,18, masquage +1,26, vers oui (établi).
- « kitchen » (question) : retrait +0,19, masquage +5,08, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « The » (contexte) : retrait -0,93, masquage +2,70, vers non (incertain).
- « the » (question) : retrait -0,10, masquage +3,44, vers non (incertain).
- « . » (contexte) : retrait -4,7e-03, masquage +1,02, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « light », « Is », « on », « light », « is », « on », « kitchen », « ? », « kitchen », la réponse devient non (score -1,07). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« light », « Is », « on ») fait reculer le score de +7,01 vers l'autre réponse ; la somme de leurs poids seuls vaut +9,37.
Sur 100 retraits de 3 mots tirés au hasard, 11 font reculer le score au moins autant : p = 0,119.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# light_b

Contexte : « The kitchen light is off. »
Question : « Is the kitchen light on? »

## Réponse

Le modèle répond **non** : P(oui) = 19,8 %, score m = z_oui − z_non = -2,33.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 98,5 %, score +7,02.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -9,34, masquage -7,06, vers non (établi).
- Question entière : retrait -13,41, masquage -8,72, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « off » (contexte) : retrait -10,75, masquage -11,55, vers non (établi).
- « on » (question) : retrait -10,10, masquage -7,27, vers non (établi).
- « Is » (question) : retrait -3,68, masquage -6,66, vers non (établi).
- « ? » (question) : retrait -2,33, masquage -3,99, vers non (établi).
- « light » (contexte) : retrait -2,32, masquage -4,40, vers non (établi).
- « kitchen » (contexte) : retrait -2,30, masquage -5,87, vers non (établi).
- « . » (contexte) : retrait -1,96, masquage -5,10, vers non (établi).
- « the » (question) : retrait -1,42, masquage -3,31, vers non (établi).
- « The » (contexte) : retrait -0,63, masquage -5,02, vers non (établi).
- « is » (contexte) : retrait -0,34, masquage -9,80, vers non (établi).

Contre la réponse non :
- « light » (question) : retrait +2,25, masquage +2,62, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « kitchen » (question) : retrait +1,24, masquage -0,69, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « off », la réponse devient oui (score +8,43). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« off », « on », « Is ») fait reculer le score de +9,48 vers l'autre réponse ; la somme de leurs poids seuls vaut +24,54.
Sur 100 retraits de 3 mots tirés au hasard, 21 font reculer le score au moins autant : p = 0,218.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# age_a

Contexte : « Paul is older than Marie. »
Question : « Is Paul older than Marie? »

## Réponse

Le modèle répond **oui** : P(oui) = 84,3 %, score m = z_oui − z_non = +2,80.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 85,5 %, score +2,95.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -0,15, masquage -0,68, vers non (établi).
- Question entière : retrait +0,02, masquage +2,92, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « Paul » (question) : retrait +3,85, masquage +1,40, vers oui (établi).
- « older » (contexte) : retrait +2,02, masquage +0,38, vers oui (établi).
- « Is » (question) : retrait +1,62, masquage +0,58, vers oui (établi).
- « older » (question) : retrait +1,03, masquage +1,12, vers oui (établi).
- « ? » (question) : retrait +0,53, masquage +1,83, vers oui (établi).
- « Marie » (question) : retrait +0,13, masquage +0,19, vers oui (établi).

Contre la réponse oui :
- « . » (contexte) : retrait -1,22, masquage -0,93, vers non (établi).
- « is » (contexte) : retrait -0,38, masquage -0,62, vers non (établi).
- « than » (contexte) : retrait -0,15, masquage -1,78, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Marie » (contexte) : retrait +1,48, masquage -0,43, vers oui (incertain).
- « than » (question) : retrait +1,03, masquage -1,22, vers oui (incertain).
- « Paul » (contexte) : retrait +0,52, masquage -0,26, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « Paul », la réponse devient non (score -1,05). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« Paul », « older », « Is ») fait reculer le score de +3,77 vers l'autre réponse ; la somme de leurs poids seuls vaut +7,48.
Sur 100 retraits de 3 mots tirés au hasard, 13 font reculer le score au moins autant : p = 0,139.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# age_b

Contexte : « Paul is younger than Marie. »
Question : « Is Paul older than Marie? »

## Réponse

Le modèle répond **oui** : P(oui) = 84,8 %, score m = z_oui − z_non = +2,87.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 85,5 %, score +2,95.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -0,08, masquage -0,61, vers non (établi).
- Question entière : retrait -0,53, masquage +2,78, vers non (incertain).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « Marie » (contexte) : retrait +2,09, masquage +0,05, vers oui (établi).
- « younger » (contexte) : retrait +2,08, masquage +0,45, vers oui (établi).
- « than » (contexte) : retrait +1,60, masquage +1,04, vers oui (établi).
- « Paul » (question) : retrait +1,40, masquage +1,86, vers oui (établi).
- « ? » (question) : retrait +1,33, masquage +2,37, vers oui (établi).
- « Is » (question) : retrait +1,05, masquage +1,58, vers oui (établi).
- « Marie » (question) : retrait +0,54, masquage +0,43, vers oui (établi).
- « older » (question) : retrait +0,16, masquage +1,58, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « . » (contexte) : retrait -1,00, masquage +1,83, vers non (incertain).
- « than » (question) : retrait +0,80, masquage -0,29, vers oui (incertain).
- « Paul » (contexte) : retrait +0,69, masquage -0,83, vers oui (incertain).
- « is » (contexte) : retrait +0,10, masquage -0,22, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « Marie », « younger », « than », « Paul », « ? », la réponse devient non (score -0,44). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« Marie », « younger », « than ») fait reculer le score de +1,68 vers l'autre réponse ; la somme de leurs poids seuls vaut +5,78.
Sur 100 retraits de 3 mots tirés au hasard, 56 font reculer le score au moins autant : p = 0,564.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# order_a

Contexte : « {"order": "A-17", "status": "shipped"} »
Question : « Has the order been shipped? »

## Réponse

Le modèle répond **oui** : P(oui) = 99,7 %, score m = z_oui − z_non = +9,65.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 91,1 %, score +3,88.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +5,77, masquage +9,44, vers oui (établi).
- Question entière : retrait +6,44, masquage +8,60, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « status » (contexte) : retrait +10,02, masquage +1,35, vers oui (établi).
- « shipped » (contexte) : retrait +8,60, masquage +7,96, vers oui (établi).
- « Has » (question) : retrait +7,54, masquage +7,13, vers oui (établi).
- « ? » (question) : retrait +4,79, masquage +3,30, vers oui (établi).
- « ": » (contexte) : retrait +2,08, masquage +4,97, vers oui (établi).
- « " » (contexte) : retrait +1,68, masquage +5,78, vers oui (établi).
- « order » (question) : retrait +1,67, masquage +2,83, vers oui (établi).
- « } » (contexte) : retrait +1,42, masquage +3,69, vers oui (établi).
- « shipped » (question) : retrait +1,33, masquage +3,83, vers oui (établi).
- « the » (question) : retrait +1,32, masquage +2,87, vers oui (établi).
- « been » (question) : retrait +1,26, masquage +4,86, vers oui (établi).
- « A » (contexte) : retrait +0,92, masquage +1,61, vers oui (établi).
- « ", » (contexte) : retrait +0,35, masquage +2,45, vers oui (établi).
- « order » (contexte) : retrait +0,25, masquage +4,99, vers oui (établi).
- « ": » (contexte) : retrait +0,18, masquage +5,71, vers oui (établi).
- « " » (contexte) : retrait +0,03, masquage +1,81, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « {" » (contexte) : retrait -4,24, masquage +4,41, vers non (incertain).
- « " » (contexte) : retrait -0,85, masquage +1,81, vers non (incertain).
- « " » (contexte) : retrait +0,41, masquage -0,54, vers oui (incertain).
- « 17 » (contexte) : retrait -0,35, masquage +2,73, vers non (incertain).
- « - » (contexte) : retrait -0,31, masquage +1,73, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « status », la réponse devient non (score -0,37). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« status », « shipped », « Has ») fait reculer le score de +10,47 vers l'autre réponse ; la somme de leurs poids seuls vaut +26,16.
Sur 100 retraits de 3 mots tirés au hasard, 9 font reculer le score au moins autant : p = 0,099.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# order_b

Contexte : « {"order": "A-17", "status": "returned"} »
Question : « Has the order been shipped? »

## Réponse

Le modèle répond **non** : P(oui) = 7,0 %, score m = z_oui − z_non = -4,30.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 91,1 %, score +3,88.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -8,18, masquage -4,51, vers non (établi).
- Question entière : retrait -5,15, masquage -3,63, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « returned » (contexte) : retrait -5,35, masquage -5,98, vers non (établi).
- « shipped » (question) : retrait -0,63, masquage -1,32, vers non (établi).
- « " » (contexte) : retrait -7,8e-03, masquage -2,20, vers non (établi).

Contre la réponse non :
- « Has » (question) : retrait +5,34, masquage +1,19, vers oui (établi).
- « ", » (contexte) : retrait +4,22, masquage +3,48, vers oui (établi).
- « {" » (contexte) : retrait +4,01, masquage +1,86, vers oui (établi).
- « order » (contexte) : retrait +3,89, masquage +2,68, vers oui (établi).
- « 17 » (contexte) : retrait +2,63, masquage +1,59, vers oui (établi).
- « status » (contexte) : retrait +2,37, masquage +4,07, vers oui (établi).
- « ": » (contexte) : retrait +2,22, masquage +0,05, vers oui (établi).
- « order » (question) : retrait +2,02, masquage +8,62, vers oui (établi).
- « the » (question) : retrait +1,72, masquage +0,68, vers oui (établi).
- « - » (contexte) : retrait +0,96, masquage +1,62, vers oui (établi).
- « " » (contexte) : retrait +0,90, masquage +3,34, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « ": » (contexte) : retrait +6,64, masquage -3,38, vers oui (incertain).
- « ? » (question) : retrait +2,26, masquage -0,54, vers oui (incertain).
- « been » (question) : retrait +2,02, masquage -0,12, vers oui (incertain).
- « " » (contexte) : retrait +1,78, masquage -3,76, vers oui (incertain).
- « A » (contexte) : retrait +0,73, masquage -0,99, vers oui (incertain).
- « " » (contexte) : retrait +0,52, masquage -3,24, vers oui (incertain).
- « } » (contexte) : retrait +0,14, masquage -2,76, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « returned », la réponse devient oui (score +1,05). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« returned », « shipped », « " ») fait reculer le score de +5,75 vers l'autre réponse ; la somme de leurs poids seuls vaut +5,98.
Sur 100 retraits de 3 mots tirés au hasard, 2 font reculer le score au moins autant : p = 0,030.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# city_a

Contexte : « Lena lives in Paris. »
Question : « Does Lena live in Paris? »

## Réponse

Le modèle répond **oui** : P(oui) = 99,8 %, score m = z_oui − z_non = +10,65.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 65,5 %, score +1,07.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +9,59, masquage +10,23, vers oui (établi).
- Question entière : retrait +12,12, masquage +11,51, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « Paris » (contexte) : retrait +7,65, masquage +4,54, vers oui (établi).
- « Paris » (question) : retrait +4,77, masquage +5,47, vers oui (établi).
- « Lena » (question) : retrait +3,35, masquage +8,24, vers oui (établi).
- « Lena » (contexte) : retrait +3,31, masquage +5,23, vers oui (établi).
- « lives » (contexte) : retrait +2,44, masquage +1,04, vers oui (établi).
- « in » (question) : retrait +1,93, masquage +6,46, vers oui (établi).
- « in » (contexte) : retrait +1,68, masquage +5,91, vers oui (établi).
- « Does » (question) : retrait +1,41, masquage +2,87, vers oui (établi).
- « live » (question) : retrait +0,65, masquage +0,06, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « . » (contexte) : retrait -1,36, masquage +1,55, vers non (incertain).
- « ? » (question) : retrait -0,18, masquage +6,95, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « Paris », « Paris », « Lena », « Lena », « lives », la réponse devient non (score -0,12). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« Paris », « Paris », « Lena ») fait reculer le score de +7,48 vers l'autre réponse ; la somme de leurs poids seuls vaut +15,77.
Sur 100 retraits de 3 mots tirés au hasard, 39 font reculer le score au moins autant : p = 0,396.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# city_b

Contexte : « Lena lives in Rome. »
Question : « Does Lena live in Paris? »

## Réponse

Le modèle répond **oui** : P(oui) = 52,0 %, score m = z_oui − z_non = +0,13.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 65,5 %, score +1,07.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -0,94, masquage -0,29, vers non (établi).
- Question entière : retrait +4,18, masquage +2,55, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « lives » (contexte) : retrait +6,22, masquage +5,30, vers oui (établi).
- « Lena » (contexte) : retrait +3,13, masquage +4,70, vers oui (établi).
- « Lena » (question) : retrait +0,76, masquage +3,11, vers oui (établi).

Contre la réponse oui :
- « Paris » (question) : retrait -4,24, masquage -4,13, vers non (établi).
- « Rome » (contexte) : retrait -2,88, masquage -5,99, vers non (établi).
- « Does » (question) : retrait -1,08, masquage -0,21, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « in » (contexte) : retrait +5,91, masquage -2,64, vers oui (incertain).
- « . » (contexte) : retrait +3,31, masquage -0,72, vers oui (incertain).
- « in » (question) : retrait +2,12, masquage -0,71, vers oui (incertain).
- « ? » (question) : retrait -0,57, masquage +0,30, vers non (incertain).
- « live » (question) : retrait -0,21, masquage +5,06, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « lives », la réponse devient non (score -6,09). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« lives », « Lena », « Lena ») fait reculer le score de +0,91 vers l'autre réponse ; la somme de leurs poids seuls vaut +10,11.
Sur 100 retraits de 3 mots tirés au hasard, 54 font reculer le score au moins autant : p = 0,545.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# basket_a

Contexte : « There are no apples in the basket. »
Question : « Is the basket empty? »

## Réponse

Le modèle répond **non** : P(oui) = 49,5 %, score m = z_oui − z_non = -0,03.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 97,2 %, score +5,90.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -5,94, masquage -2,88, vers non (établi).
- Question entière : retrait -1,43, masquage +1,75, vers non (incertain).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « apples » (contexte) : retrait -1,76, masquage -2,43, vers non (établi).
- « basket » (question) : retrait -1,31, masquage -1,65, vers non (établi).
- « are » (contexte) : retrait -1,25, masquage -0,37, vers non (établi).
- « in » (contexte) : retrait -0,92, masquage -3,63, vers non (établi).
- « ? » (question) : retrait -0,65, masquage -1,18, vers non (établi).
- « Is » (question) : retrait -0,51, masquage -1,09, vers non (établi).
- « the » (question) : retrait -0,34, masquage -1,46, vers non (établi).

Contre la réponse non :
- « basket » (contexte) : retrait +0,76, masquage +0,84, vers oui (établi).
- « There » (contexte) : retrait +0,30, masquage +0,96, vers oui (établi).
- « empty » (question) : retrait +0,27, masquage +1,89, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « no » (contexte) : retrait -0,83, masquage +0,74, vers non (incertain).
- « . » (contexte) : retrait +0,39, masquage -1,48, vers oui (incertain).
- « the » (contexte) : retrait +0,18, masquage -0,60, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « apples », la réponse devient oui (score +1,72). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« apples », « basket », « are ») fait reculer le score de -2,20 vers l'autre réponse ; la somme de leurs poids seuls vaut +4,32.
Sur 100 retraits de 3 mots tirés au hasard, 88 font reculer le score au moins autant : p = 0,881.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# basket_b

Contexte : « There are three apples in the basket. »
Question : « Is the basket empty? »

## Réponse

Le modèle répond **oui** : P(oui) = 56,2 %, score m = z_oui − z_non = +0,42.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 97,2 %, score +5,90.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -5,49, masquage -2,43, vers non (établi).
- Question entière : retrait -5,39, masquage -4,55, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « apples » (contexte) : retrait +0,83, masquage +3,72, vers oui (établi).
- « basket » (question) : retrait +0,80, masquage +0,93, vers oui (établi).
- « in » (contexte) : retrait +0,63, masquage +0,39, vers oui (établi).

Contre la réponse oui :
- « empty » (question) : retrait -2,03, masquage -1,40, vers non (établi).
- « There » (contexte) : retrait -0,81, masquage -3,38, vers non (établi).
- « . » (contexte) : retrait -0,24, masquage -2,85, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « ? » (question) : retrait -1,57, masquage +0,84, vers non (incertain).
- « basket » (contexte) : retrait +1,08, masquage -0,51, vers oui (incertain).
- « the » (question) : retrait -0,78, masquage +0,54, vers non (incertain).
- « Is » (question) : retrait -0,75, masquage +1,07, vers non (incertain).
- « are » (contexte) : retrait +0,57, masquage -2,40, vers oui (incertain).
- « the » (contexte) : retrait +0,39, masquage -2,12, vers oui (incertain).
- « three » (contexte) : retrait -0,38, masquage +1,19, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « apples », la réponse devient non (score -0,41). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« apples », « basket », « in ») fait reculer le score de +1,75 vers l'autre réponse ; la somme de leurs poids seuls vaut +2,25.
Sur 100 retraits de 3 mots tirés au hasard, 19 font reculer le score au moins autant : p = 0,198.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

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

# ask_drink_b

Contexte : « Anna ordered tea. »
Question : « Did Anna order coffee? »

## Réponse

Le modèle répond **non** : P(oui) = 38,5 %, score m = z_oui − z_non = -0,78.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 96,0 %, score +5,29.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -6,07, masquage -6,20, vers non (établi).
- Question entière : retrait -9,09, masquage -7,99, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « coffee » (question) : retrait -7,93, masquage -4,76, vers non (établi).
- « tea » (contexte) : retrait -4,75, masquage -4,13, vers non (établi).
- « Did » (question) : retrait -3,01, masquage -2,16, vers non (établi).
- « ? » (question) : retrait -2,19, masquage -2,22, vers non (établi).
- « Anna » (contexte) : retrait -2,11, masquage -1,20, vers non (établi).

Contre la réponse non :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Anna » (question) : retrait -3,14, masquage +2,81, vers non (incertain).
- « . » (contexte) : retrait -0,64, masquage +1,72, vers non (incertain).
- « order » (question) : retrait -0,42, masquage +1,32, vers non (incertain).
- « ordered » (contexte) : retrait -0,31, masquage +0,43, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « coffee », la réponse devient oui (score +7,14). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« coffee », « tea », « Did ») fait reculer le score de +7,70 vers l'autre réponse ; la somme de leurs poids seuls vaut +15,69.
Sur 100 retraits de 3 mots tirés au hasard, 10 font reculer le score au moins autant : p = 0,109.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# ask_day_a

Contexte : « The meeting was moved to Friday. »
Question : « Is the meeting on Friday? »

## Réponse

Le modèle répond **oui** : P(oui) = 91,5 %, score m = z_oui − z_non = +3,95.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 96,2 %, score +5,39.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -1,44, masquage -1,19, vers non (établi).
- Question entière : retrait -4,02, masquage +3,69, vers non (incertain).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « to » (contexte) : retrait +3,48, masquage +1,99, vers oui (établi).
- « Friday » (contexte) : retrait +2,69, masquage +2,94, vers oui (établi).
- « meeting » (contexte) : retrait +1,53, masquage +0,10, vers oui (établi).
- « on » (question) : retrait +0,65, masquage +0,37, vers oui (établi).
- « . » (contexte) : retrait +0,31, masquage +1,62, vers oui (établi).

Contre la réponse oui :
- « meeting » (question) : retrait -3,36, masquage -1,77, vers non (établi).
- « was » (contexte) : retrait -2,55, masquage -1,55, vers non (établi).
- « moved » (contexte) : retrait -2,25, masquage -2,91, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « ? » (question) : retrait -2,48, masquage +1,48, vers non (incertain).
- « The » (contexte) : retrait +1,39, masquage -0,82, vers oui (incertain).
- « Is » (question) : retrait +1,14, masquage -1,27, vers oui (incertain).
- « Friday » (question) : retrait -0,98, masquage +2,92, vers non (incertain).
- « the » (question) : retrait +0,77, masquage -1,00, vers oui (incertain).

## Bascule

Retirer les 5 mots qui soutiennent la réponse (« to », « Friday », « meeting », « on », « . ») ne la fait pas changer (score final +3,01).

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« to », « Friday », « meeting ») fait reculer le score de +2,06 vers l'autre réponse ; la somme de leurs poids seuls vaut +7,69.
Sur 100 retraits de 3 mots tirés au hasard, 22 font reculer le score au moins autant : p = 0,228.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# ask_day_b

Contexte : « The meeting was moved to Friday. »
Question : « Is the meeting on Monday? »

## Réponse

Le modèle répond **non** : P(oui) = 42,5 %, score m = z_oui − z_non = -0,50.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 96,6 %, score +5,55.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -6,06, masquage -4,93, vers non (établi).
- Question entière : retrait -8,47, masquage -0,77, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « Monday » (question) : retrait -5,44, masquage -1,54, vers non (établi).
- « on » (question) : retrait -3,54, masquage -3,64, vers non (établi).
- « meeting » (question) : retrait -3,29, masquage -1,11, vers non (établi).
- « ? » (question) : retrait -2,91, masquage -2,22, vers non (établi).
- « Is » (question) : retrait -2,04, masquage -2,33, vers non (établi).
- « Friday » (contexte) : retrait -1,98, masquage -1,58, vers non (établi).
- « the » (question) : retrait -1,84, masquage -1,88, vers non (établi).
- « The » (contexte) : retrait -1,03, masquage -0,35, vers non (établi).
- « . » (contexte) : retrait -0,74, masquage -1,59, vers non (établi).

Contre la réponse non :
- « was » (contexte) : retrait +0,63, masquage +0,39, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « moved » (contexte) : retrait -2,21, masquage +2,16, vers non (incertain).
- « meeting » (contexte) : retrait -1,34, masquage +0,36, vers non (incertain).
- « to » (contexte) : retrait +1,00, masquage -1,09, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « Monday », la réponse devient oui (score +4,94). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« Monday », « on », « meeting ») fait reculer le score de +5,51 vers l'autre réponse ; la somme de leurs poids seuls vaut +12,26.
Sur 100 retraits de 3 mots tirés au hasard, 6 font reculer le score au moins autant : p = 0,069.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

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

# exam_b

Contexte : « The student failed the exam. »
Question : « Did the student pass the exam? »

## Réponse

Le modèle répond **non** : P(oui) = 2,4 %, score m = z_oui − z_non = -6,17.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 91,8 %, score +4,03.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -10,20, masquage -7,21, vers non (établi).
- Question entière : retrait -14,56, masquage -11,17, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « pass » (question) : retrait -10,88, masquage -7,61, vers non (établi).
- « Did » (question) : retrait -8,02, masquage -6,02, vers non (établi).
- « failed » (contexte) : retrait -6,81, masquage -7,44, vers non (établi).
- « exam » (contexte) : retrait -3,75, masquage -2,27, vers non (établi).
- « exam » (question) : retrait -3,38, masquage -2,03, vers non (établi).
- « The » (contexte) : retrait -2,27, masquage -4,31, vers non (établi).
- « student » (contexte) : retrait -2,18, masquage -2,62, vers non (établi).
- « student » (question) : retrait -1,08, masquage -1,80, vers non (établi).
- « ? » (question) : retrait -1,01, masquage -0,16, vers non (établi).
- « . » (contexte) : retrait -0,71, masquage -1,57, vers non (établi).

Contre la réponse non :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « the » (contexte) : retrait -4,34, masquage +2,12, vers non (incertain).
- « the » (question) : retrait -1,09, masquage +2,31, vers non (incertain).
- « the » (question) : retrait -0,13, masquage +0,66, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « pass », la réponse devient oui (score +4,71). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« pass », « Did », « failed ») fait reculer le score de +9,50 vers l'autre réponse ; la somme de leurs poids seuls vaut +25,70.
Sur 100 retraits de 3 mots tirés au hasard, 23 font reculer le score au moins autant : p = 0,238.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# subscribed_a

Contexte : « {"user": "u-31", "subscribed": true} »
Question : « Is the user subscribed? »

## Réponse

Le modèle répond **oui** : P(oui) = 50,9 %, score m = z_oui − z_non = +0,06.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 25,5 %, score -1,79.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait +1,85, masquage +1,28, vers oui (établi).
- Question entière : retrait +4,60, masquage +1,28, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « user » (question) : retrait +6,47, masquage +0,06, vers oui (établi).
- « subscribed » (question) : retrait +5,39, masquage +3,32, vers oui (établi).
- « ? » (question) : retrait +5,29, masquage +1,33, vers oui (établi).
- « subscribed » (contexte) : retrait +1,65, masquage +0,71, vers oui (établi).

Contre la réponse oui :
- « ", » (contexte) : retrait -3,85, masquage -6,43, vers non (établi).
- « 31 » (contexte) : retrait -3,31, masquage -3,95, vers non (établi).
- « ": » (contexte) : retrait -2,63, masquage -3,95, vers non (établi).
- « - » (contexte) : retrait -2,50, masquage -3,33, vers non (établi).
- « the » (question) : retrait -1,57, masquage -4,76, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « true » (contexte) : retrait +6,59, masquage -1,62, vers oui (incertain).
- « " » (contexte) : retrait +5,02, masquage -4,03, vers oui (incertain).
- « {" » (contexte) : retrait -2,49, masquage +2,59, vers non (incertain).
- « " » (contexte) : retrait +1,91, masquage -1,26, vers oui (incertain).
- « } » (contexte) : retrait +1,27, masquage -2,60, vers oui (incertain).
- « u » (contexte) : retrait +0,50, masquage -2,59, vers oui (incertain).
- « Is » (question) : retrait -0,50, masquage +2,44, vers non (incertain).
- « user » (contexte) : retrait +0,46, masquage -1,18, vers oui (incertain).
- « ": » (contexte) : retrait +0,43, masquage -3,88, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « user », la réponse devient non (score -6,41). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« user », « subscribed », « ? ») fait reculer le score de +4,81 vers l'autre réponse ; la somme de leurs poids seuls vaut +17,15.
Sur 100 retraits de 3 mots tirés au hasard, 15 font reculer le score au moins autant : p = 0,158.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# subscribed_b

Contexte : « {"user": "u-31", "subscribed": false} »
Question : « Is the user subscribed? »

## Réponse

Le modèle répond **non** : P(oui) = 6,4 %, score m = z_oui − z_non = -4,48.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 25,5 %, score -1,79.
Le modèle répondrait donc déjà non sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -2,70, masquage -3,26, vers non (établi).
- Question entière : retrait +4,31, masquage -3,10, vers oui (incertain).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « ", » (contexte) : retrait -4,10, masquage -2,08, vers non (établi).
- « 31 » (contexte) : retrait -3,00, masquage -3,05, vers non (établi).
- « ": » (contexte) : retrait -2,20, masquage -0,87, vers non (établi).
- « " » (contexte) : retrait -1,48, masquage -0,84, vers non (établi).
- « subscribed » (contexte) : retrait -1,44, masquage -1,65, vers non (établi).
- « - » (contexte) : retrait -0,77, masquage -2,08, vers non (établi).
- « " » (contexte) : retrait -0,68, masquage -0,89, vers non (établi).

Contre la réponse non :
- « subscribed » (question) : retrait +4,72, masquage +5,24, vers oui (établi).
- « ? » (question) : retrait +1,77, masquage +3,68, vers oui (établi).
- « user » (question) : retrait +1,54, masquage +2,26, vers oui (établi).
- « Is » (question) : retrait +1,36, masquage +2,72, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « user » (contexte) : retrait +2,87, masquage -0,08, vers oui (incertain).
- « false » (contexte) : retrait +2,05, masquage -6,16, vers oui (incertain).
- « } » (contexte) : retrait +1,74, masquage -5,14, vers oui (incertain).
- « ": » (contexte) : retrait +1,55, masquage -3,57, vers oui (incertain).
- « {" » (contexte) : retrait -1,41, masquage +1,36, vers non (incertain).
- « the » (question) : retrait -1,18, masquage +0,87, vers non (incertain).
- « u » (contexte) : retrait +0,11, masquage -1,13, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « ", », « 31 », « ": », la réponse devient oui (score +0,06). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« ", », « 31 », « ": ») fait reculer le score de +4,54 vers l'autre réponse ; la somme de leurs poids seuls vaut +9,29.
Sur 100 retraits de 3 mots tirés au hasard, 5 font reculer le score au moins autant : p = 0,059.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# cancel_a

Contexte : « Please cancel my subscription. »
Question : « Does the customer want to cancel? »

## Réponse

Le modèle répond **oui** : P(oui) = 99,3 %, score m = z_oui − z_non = +8,26.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 10,0 %, score -3,65.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait +11,92, masquage +15,45, vers oui (établi).
- Question entière : retrait +0,34, masquage +4,36, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « cancel » (contexte) : retrait +8,02, masquage +1,55, vers oui (établi).
- « subscription » (contexte) : retrait +5,65, masquage +6,82, vers oui (établi).
- « Does » (question) : retrait +1,81, masquage +1,43, vers oui (établi).
- « Please » (contexte) : retrait +0,88, masquage +1,60, vers oui (établi).
- « cancel » (question) : retrait +0,83, masquage +10,82, vers oui (établi).

Contre la réponse oui :
- « . » (contexte) : retrait -1,20, masquage -1,42, vers non (établi).
- « want » (question) : retrait -1,01, masquage -2,78, vers non (établi).
- « to » (question) : retrait -0,93, masquage -0,10, vers non (établi).
- « customer » (question) : retrait -0,93, masquage -0,64, vers non (établi).
- « ? » (question) : retrait -0,04, masquage -1,7e-04, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « the » (question) : retrait +0,52, masquage -0,99, vers oui (incertain).
- « my » (contexte) : retrait -0,19, masquage +0,49, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « cancel », « subscription », la réponse devient non (score -0,43). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« cancel », « subscription », « Does ») fait reculer le score de +10,70 vers l'autre réponse ; la somme de leurs poids seuls vaut +15,47.
Sur 100 retraits de 3 mots tirés au hasard, 6 font reculer le score au moins autant : p = 0,069.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# cancel_b

Contexte : « Please renew my subscription. »
Question : « Does the customer want to cancel? »

## Réponse

Le modèle répond **oui** : P(oui) = 55,2 %, score m = z_oui − z_non = +0,35.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 10,0 %, score -3,65.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait +4,00, masquage +7,53, vers oui (établi).
- Question entière : retrait -7,72, masquage -8,26, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « subscription » (contexte) : retrait +4,04, masquage +5,26, vers oui (établi).
- « want » (question) : retrait +3,56, masquage +12,10, vers oui (établi).
- « customer » (question) : retrait +3,00, masquage +3,91, vers oui (établi).
- « to » (question) : retrait +2,08, masquage +5,49, vers oui (établi).
- « . » (contexte) : retrait +0,19, masquage +2,61, vers oui (établi).
- « the » (question) : retrait +0,10, masquage +3,73, vers oui (établi).

Contre la réponse oui :
- « ? » (question) : retrait -8,28, masquage -6,33, vers non (établi).
- « cancel » (question) : retrait -7,98, masquage -5,95, vers non (établi).
- « Please » (contexte) : retrait -4,75, masquage -2,59, vers non (établi).
- « my » (contexte) : retrait -4,75, masquage -8,25, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Does » (question) : retrait -2,25, masquage +4,30, vers non (incertain).
- « renew » (contexte) : retrait +0,10, masquage -6,37, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « subscription », la réponse devient non (score -3,69). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« subscription », « want », « customer ») fait reculer le score de +0,84 vers l'autre réponse ; la somme de leurs poids seuls vaut +10,60.
Sur 100 retraits de 3 mots tirés au hasard, 26 font reculer le score au moins autant : p = 0,267.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# payment_a

Contexte : « The payment was approved. »
Question : « Was the payment approved? »

## Réponse

Le modèle répond **oui** : P(oui) = 98,9 %, score m = z_oui − z_non = +7,56.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 85,7 %, score +2,99.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +4,57, masquage +10,23, vers oui (établi).
- Question entière : retrait +1,37, masquage +6,21, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « approved » (contexte) : retrait +5,68, masquage +4,19, vers oui (établi).
- « payment » (contexte) : retrait +4,68, masquage +6,09, vers oui (établi).
- « approved » (question) : retrait +3,32, masquage +4,56, vers oui (établi).
- « payment » (question) : retrait +3,09, masquage +2,53, vers oui (établi).
- « was » (contexte) : retrait +2,30, masquage +2,70, vers oui (établi).
- « the » (question) : retrait +1,87, masquage +1,64, vers oui (établi).
- « ? » (question) : retrait +0,08, masquage +1,22, vers oui (établi).
- « Was » (question) : retrait +0,08, masquage +0,91, vers oui (établi).

Contre la réponse oui :
- « . » (contexte) : retrait -1,15, masquage -1,10, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « The » (contexte) : retrait -0,39, masquage +1,74, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « approved », « payment », « approved », la réponse devient non (score -3,58). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« approved », « payment », « approved ») fait reculer le score de +11,14 vers l'autre réponse ; la somme de leurs poids seuls vaut +13,68.
Sur 100 retraits de 3 mots tirés au hasard, 2 font reculer le score au moins autant : p = 0,030.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# payment_b

Contexte : « The payment was rejected. »
Question : « Was the payment approved? »

## Réponse

Le modèle répond **non** : P(oui) = 0,8 %, score m = z_oui − z_non = -7,98.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 85,7 %, score +2,99.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -10,97, masquage -5,30, vers non (établi).
- Question entière : retrait -6,75, masquage -3,31, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « rejected » (contexte) : retrait -9,85, masquage -11,35, vers non (établi).
- « approved » (question) : retrait -6,51, masquage -6,92, vers non (établi).
- « payment » (question) : retrait -4,08, masquage -1,47, vers non (établi).
- « . » (contexte) : retrait -3,53, masquage -0,09, vers non (établi).

Contre la réponse non :
- « ? » (question) : retrait +0,06, masquage +2,40, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Was » (question) : retrait -4,16, masquage +2,49, vers non (incertain).
- « The » (contexte) : retrait -3,76, masquage +1,33, vers non (incertain).
- « was » (contexte) : retrait -1,88, masquage +0,61, vers non (incertain).
- « the » (question) : retrait -0,88, masquage +7,33, vers non (incertain).
- « payment » (contexte) : retrait -0,33, masquage +1,85, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « rejected », la réponse devient oui (score +1,87). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« rejected », « approved », « payment ») fait reculer le score de +7,86 vers l'autre réponse ; la somme de leurs poids seuls vaut +20,44.
Sur 100 retraits de 3 mots tirés au hasard, 18 font reculer le score au moins autant : p = 0,188.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# weight_a

Contexte : « The box weighs 30 kg. »
Question : « Does the box weigh more than 10 kg? »

## Réponse

Le modèle répond **non** : P(oui) = 47,7 %, score m = z_oui − z_non = -0,15.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 88,8 %, score +3,45.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -3,60, masquage -3,06, vers non (établi).
- Question entière : retrait -5,73, masquage -0,93, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « 10 » (question) : retrait -0,97, masquage -2,58, vers non (établi).
- « than » (question) : retrait -0,80, masquage -1,18, vers non (établi).
- « . » (contexte) : retrait -0,75, masquage -1,68, vers non (établi).
- « Does » (question) : retrait -0,46, masquage -0,55, vers non (établi).
- « kg » (question) : retrait -0,42, masquage -0,73, vers non (établi).
- « the » (question) : retrait -0,41, masquage -1,29, vers non (établi).
- « weighs » (contexte) : retrait -0,35, masquage -0,94, vers non (établi).
- « weigh » (question) : retrait -0,33, masquage -0,65, vers non (établi).
- « kg » (contexte) : retrait -0,27, masquage -0,62, vers non (établi).
- « ? » (question) : retrait -0,10, masquage -0,64, vers non (établi).
- « box » (contexte) : retrait -0,10, masquage -0,91, vers non (établi).
- « The » (contexte) : retrait -0,03, masquage -0,02, vers non (établi).

Contre la réponse non :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « 30 » (contexte) : retrait +0,38, masquage -2,23, vers oui (incertain).
- « box » (question) : retrait +0,17, masquage -1,21, vers oui (incertain).
- « more » (question) : retrait +0,04, masquage -1,49, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « 10 », la réponse devient oui (score +0,82). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« 10 », « than », « . ») fait reculer le score de +1,40 vers l'autre réponse ; la somme de leurs poids seuls vaut +2,53.
Sur 100 retraits de 3 mots tirés au hasard, 20 font reculer le score au moins autant : p = 0,208.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# weight_b

Contexte : « The box weighs 3 kg. »
Question : « Does the box weigh more than 10 kg? »

## Réponse

Le modèle répond **oui** : P(oui) = 71,8 %, score m = z_oui − z_non = +1,56.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 88,8 %, score +3,45.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -1,89, masquage -1,35, vers non (établi).
- Question entière : retrait -4,40, masquage -2,16, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « Does » (question) : retrait +3,14, masquage +2,58, vers oui (établi).
- « box » (contexte) : retrait +1,61, masquage +0,33, vers oui (établi).
- « kg » (contexte) : retrait +1,36, masquage +2,12, vers oui (établi).
- « . » (contexte) : retrait +1,30, masquage +2,52, vers oui (établi).
- « than » (question) : retrait +1,23, masquage +0,03, vers oui (établi).
- « weigh » (question) : retrait +1,22, masquage +1,84, vers oui (établi).
- « ? » (question) : retrait +1,19, masquage +1,97, vers oui (établi).
- « kg » (question) : retrait +1,01, masquage +1,80, vers oui (établi).
- « box » (question) : retrait +0,43, masquage +0,14, vers oui (établi).
- « the » (question) : retrait +0,09, masquage +2,02, vers oui (établi).

Contre la réponse oui :
- « more » (question) : retrait -1,12, masquage -2,27, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « 3 » (contexte) : retrait +2,10, masquage -0,52, vers oui (incertain).
- « The » (contexte) : retrait -0,95, masquage +0,04, vers non (incertain).
- « 10 » (question) : retrait +0,22, masquage -0,78, vers oui (incertain).
- « weighs » (contexte) : retrait -0,13, masquage +1,43, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « Does », la réponse devient non (score -1,58). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« Does », « box », « kg ») fait reculer le score de +5,16 vers l'autre réponse ; la somme de leurs poids seuls vaut +6,11.
Sur 100 retraits de 3 mots tirés au hasard, 2 font reculer le score au moins autant : p = 0,030.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# train_a

Contexte : « The train is late. »
Question : « Is the train late? »

## Réponse

Le modèle répond **oui** : P(oui) = 99,8 %, score m = z_oui − z_non = +10,11.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 50,7 %, score +0,05.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +10,06, masquage +15,59, vers oui (établi).
- Question entière : retrait +4,36, masquage +11,09, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « late » (contexte) : retrait +13,89, masquage +8,44, vers oui (établi).
- « late » (question) : retrait +9,70, masquage +10,57, vers oui (établi).
- « train » (contexte) : retrait +4,17, masquage +3,17, vers oui (établi).
- « train » (question) : retrait +3,68, masquage +1,86, vers oui (établi).
- « is » (contexte) : retrait +2,01, masquage +6,46, vers oui (établi).
- « Is » (question) : retrait +1,77, masquage +2,25, vers oui (établi).
- « The » (contexte) : retrait +1,74, masquage +2,47, vers oui (établi).
- « ? » (question) : retrait +0,96, masquage +4,15, vers oui (établi).
- « the » (question) : retrait +0,09, masquage +0,61, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « . » (contexte) : retrait -0,85, masquage +0,90, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « late », la réponse devient non (score -3,78). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« late », « late », « train ») fait reculer le score de +11,62 vers l'autre réponse ; la somme de leurs poids seuls vaut +27,76.
Sur 100 retraits de 3 mots tirés au hasard, 14 font reculer le score au moins autant : p = 0,149.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# train_b

Contexte : « The train is early. »
Question : « Is the train late? »

## Réponse

Le modèle répond **oui** : P(oui) = 67,5 %, score m = z_oui − z_non = +1,22.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 50,7 %, score +0,05.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +1,17, masquage +6,70, vers oui (établi).
- Question entière : retrait -5,48, masquage +2,17, vers non (incertain).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « the » (question) : retrait +0,99, masquage +4,16, vers oui (établi).

Contre la réponse oui :
- « train » (contexte) : retrait -1,48, masquage -1,63, vers non (établi).
- « is » (contexte) : retrait -0,92, masquage -1,33, vers non (établi).
- « train » (question) : retrait -0,64, masquage -2,31, vers non (établi).
- « ? » (question) : retrait -0,54, masquage -1,69, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « early » (contexte) : retrait +5,00, masquage -0,45, vers oui (incertain).
- « late » (question) : retrait -1,06, masquage +3,27, vers non (incertain).
- « . » (contexte) : retrait -0,61, masquage +1,07, vers non (incertain).
- « The » (contexte) : retrait -0,39, masquage +2,31, vers non (incertain).
- « Is » (question) : retrait -0,10, masquage +4,29, vers non (incertain).

## Bascule

Retirer les 1 mots qui soutiennent la réponse (« the ») ne la fait pas changer (score final +0,22).

## Contrôle du classement

Retirer ensemble les 1 mots les plus lourds (« the ») fait reculer le score de +0,99 vers l'autre réponse ; la somme de leurs poids seuls vaut +0,99.
Sur 100 retraits de 1 mots tirés au hasard, 16 font reculer le score au moins autant : p = 0,168.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# pet_a

Contexte : « Tom has a dog. »
Question : « Does Tom have a dog? »

## Réponse

Le modèle répond **oui** : P(oui) = 98,3 %, score m = z_oui − z_non = +6,81.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 95,0 %, score +4,92.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +1,89, masquage +1,99, vers oui (établi).
- Question entière : retrait +2,21, masquage +5,89, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « dog » (contexte) : retrait +2,31, masquage +3,38, vers oui (établi).
- « dog » (question) : retrait +2,05, masquage +2,82, vers oui (établi).
- « has » (contexte) : retrait +1,97, masquage +4,40, vers oui (établi).
- « Tom » (contexte) : retrait +1,33, masquage +4,32, vers oui (établi).
- « a » (contexte) : retrait +1,28, masquage +1,59, vers oui (établi).
- « a » (question) : retrait +0,58, masquage +0,42, vers oui (établi).
- « Tom » (question) : retrait +0,42, masquage +5,55, vers oui (établi).
- « have » (question) : retrait +0,07, masquage +5,02, vers oui (établi).

Contre la réponse oui :
- « . » (contexte) : retrait -0,76, masquage -1,31, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Does » (question) : retrait -0,72, masquage +10,26, vers non (incertain).
- « ? » (question) : retrait -0,36, masquage +1,44, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « dog », « dog », « has », la réponse devient non (score -0,75). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« dog », « dog », « has ») fait reculer le score de +7,56 vers l'autre réponse ; la somme de leurs poids seuls vaut +6,33.
Sur 100 retraits de 3 mots tirés au hasard, 3 font reculer le score au moins autant : p = 0,040.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# pet_b

Contexte : « Tom has a cat. »
Question : « Does Tom have a dog? »

## Réponse

Le modèle répond **oui** : P(oui) = 67,6 %, score m = z_oui − z_non = +1,22.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 95,0 %, score +4,92.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -3,70, masquage -3,59, vers non (établi).
- Question entière : retrait -4,50, masquage +0,44, vers non (incertain).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « a » (question) : retrait +3,48, masquage +4,00, vers oui (établi).
- « has » (contexte) : retrait +1,94, masquage +1,84, vers oui (établi).
- « have » (question) : retrait +0,74, masquage +3,52, vers oui (établi).
- « Tom » (contexte) : retrait +0,60, masquage +1,55, vers oui (établi).

Contre la réponse oui :
- « dog » (question) : retrait -4,73, masquage -3,47, vers non (établi).
- « cat » (contexte) : retrait -3,27, masquage -2,21, vers non (établi).
- « ? » (question) : retrait -0,34, masquage -0,47, vers non (établi).
- « . » (contexte) : retrait -0,08, masquage -1,64, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « a » (contexte) : retrait +0,62, masquage -1,93, vers oui (incertain).
- « Tom » (question) : retrait -0,23, masquage +4,42, vers non (incertain).
- « Does » (question) : retrait -0,21, masquage +4,13, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « a », la réponse devient non (score -2,26). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« a », « has », « have ») fait reculer le score de +7,37 vers l'autre réponse ; la somme de leurs poids seuls vaut +6,17.
Sur 100 retraits de 3 mots tirés au hasard, 1 font reculer le score au moins autant : p = 0,020.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# rain_a

Contexte : « It is raining in Oslo. »
Question : « Is it raining in Oslo? »

## Réponse

Le modèle répond **oui** : P(oui) = 99,3 %, score m = z_oui − z_non = +8,20.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 91,9 %, score +4,06.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +4,14, masquage +6,48, vers oui (établi).
- Question entière : retrait +1,42, masquage +6,38, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « raining » (contexte) : retrait +9,55, masquage +9,72, vers oui (établi).
- « in » (question) : retrait +4,34, masquage +3,28, vers oui (établi).
- « raining » (question) : retrait +2,00, masquage +2,42, vers oui (établi).
- « Oslo » (contexte) : retrait +1,91, masquage +2,13, vers oui (établi).
- « It » (contexte) : retrait +1,88, masquage +0,82, vers oui (établi).
- « Oslo » (question) : retrait +1,11, masquage +4,14, vers oui (établi).
- « is » (contexte) : retrait +0,11, masquage +2,81, vers oui (établi).
- « Is » (question) : retrait +0,06, masquage +0,29, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « it » (question) : retrait -0,91, masquage +1,10, vers non (incertain).
- « . » (contexte) : retrait -0,76, masquage +2,17, vers non (incertain).
- « ? » (question) : retrait -0,25, masquage +2,80, vers non (incertain).
- « in » (contexte) : retrait -0,01, masquage +1,61, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « raining », la réponse devient non (score -1,35). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« raining », « in », « raining ») fait reculer le score de +2,56 vers l'autre réponse ; la somme de leurs poids seuls vaut +15,89.
Sur 100 retraits de 3 mots tirés au hasard, 57 font reculer le score au moins autant : p = 0,574.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# rain_b

Contexte : « It is snowing in Oslo. »
Question : « Is it raining in Oslo? »

## Réponse

Le modèle répond **oui** : P(oui) = 98,1 %, score m = z_oui − z_non = +6,53.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 91,9 %, score +4,06.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +2,48, masquage +4,81, vers oui (établi).
- Question entière : retrait -1,71, masquage +5,41, vers non (incertain).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « snowing » (contexte) : retrait +7,89, masquage +8,05, vers oui (établi).
- « It » (contexte) : retrait +2,53, masquage +0,15, vers oui (établi).
- « Oslo » (question) : retrait +1,68, masquage +2,32, vers oui (établi).
- « in » (contexte) : retrait +0,11, masquage +1,15, vers oui (établi).

Contre la réponse oui :
- « raining » (question) : retrait -2,16, masquage -0,52, vers non (établi).
- « . » (contexte) : retrait -0,39, masquage -0,14, vers non (établi).
- « Is » (question) : retrait -0,26, masquage -1,10, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « in » (question) : retrait +1,55, masquage -0,25, vers oui (incertain).
- « it » (question) : retrait -1,14, masquage +1,32, vers non (incertain).
- « is » (contexte) : retrait -0,46, masquage +1,83, vers non (incertain).
- « Oslo » (contexte) : retrait +0,42, masquage -0,39, vers oui (incertain).
- « ? » (question) : retrait +0,32, masquage -0,13, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « snowing », la réponse devient non (score -1,35). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« snowing », « It », « Oslo ») fait reculer le score de +9,54 vers l'autre réponse ; la somme de leurs poids seuls vaut +12,10.
Sur 100 retraits de 3 mots tirés au hasard, 6 font reculer le score au moins autant : p = 0,069.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# flight_a

Contexte : « {"flight": "LH-400", "status": "delayed"} »
Question : « Is the flight delayed? »

## Réponse

Le modèle répond **oui** : P(oui) = 99,9 %, score m = z_oui − z_non = +11,36.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 74,1 %, score +1,75.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +9,61, masquage +12,35, vers oui (établi).
- Question entière : retrait +9,44, masquage +11,03, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « delayed » (contexte) : retrait +13,32, masquage +12,69, vers oui (établi).
- « status » (contexte) : retrait +10,30, masquage +4,34, vers oui (établi).
- « delayed » (question) : retrait +7,89, masquage +10,14, vers oui (établi).
- « flight » (contexte) : retrait +2,91, masquage +1,10, vers oui (établi).
- « flight » (question) : retrait +2,69, masquage +1,94, vers oui (établi).
- « Is » (question) : retrait +2,63, masquage +4,89, vers oui (établi).
- « ? » (question) : retrait +1,84, masquage +4,77, vers oui (établi).
- « LH » (contexte) : retrait +1,37, masquage +0,93, vers oui (établi).
- « " » (contexte) : retrait +0,52, masquage +2,70, vers oui (établi).
- « ": » (contexte) : retrait +0,30, masquage +2,21, vers oui (établi).
- « {" » (contexte) : retrait +0,21, masquage +1,75, vers oui (établi).
- « } » (contexte) : retrait +0,18, masquage +3,85, vers oui (établi).
- « 400 » (contexte) : retrait +0,18, masquage +1,14, vers oui (établi).
- « " » (contexte) : retrait +0,12, masquage +0,68, vers oui (établi).
- « " » (contexte) : retrait +0,03, masquage +3,25, vers oui (établi).
- « - » (contexte) : retrait +0,01, masquage +2,16, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « the » (question) : retrait -1,10, masquage +1,49, vers non (incertain).
- « ": » (contexte) : retrait -0,89, masquage +5,13, vers non (incertain).
- « ", » (contexte) : retrait -0,78, masquage +1,97, vers non (incertain).
- « " » (contexte) : retrait -0,33, masquage +3,13, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « delayed », la réponse devient non (score -1,96). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« delayed », « status », « delayed ») fait reculer le score de +12,57 vers l'autre réponse ; la somme de leurs poids seuls vaut +31,51.
Sur 100 retraits de 3 mots tirés au hasard, 14 font reculer le score au moins autant : p = 0,149.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# flight_b

Contexte : « {"flight": "LH-400", "status": "boarding"} »
Question : « Is the flight delayed? »

## Réponse

Le modèle répond **non** : P(oui) = 32,4 %, score m = z_oui − z_non = -1,23.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 74,1 %, score +1,75.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -2,98, masquage -0,24, vers non (établi).
- Question entière : retrait -3,19, masquage -1,72, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « delayed » (question) : retrait -7,17, masquage -1,82, vers non (établi).
- « flight » (question) : retrait -4,12, masquage -3,09, vers non (établi).
- « " » (contexte) : retrait -2,35, masquage -1,44, vers non (établi).
- « ", » (contexte) : retrait -1,71, masquage -1,03, vers non (établi).
- « 400 » (contexte) : retrait -1,01, masquage -0,50, vers non (établi).
- « ? » (question) : retrait -0,79, masquage -0,68, vers non (établi).
- « {" » (contexte) : retrait -0,77, masquage -1,42, vers non (établi).
- « " » (contexte) : retrait -0,34, masquage -0,15, vers non (établi).
- « ": » (contexte) : retrait -0,17, masquage -0,90, vers non (établi).
- « } » (contexte) : retrait -0,03, masquage -0,94, vers non (établi).

Contre la réponse non :
- « Is » (question) : retrait +2,64, masquage +0,97, vers oui (établi).
- « " » (contexte) : retrait +2,13, masquage +0,14, vers oui (établi).
- « status » (contexte) : retrait +2,10, masquage +3,09, vers oui (établi).
- « boarding » (contexte) : retrait +0,74, masquage +0,11, vers oui (établi).
- « LH » (contexte) : retrait +0,39, masquage +0,04, vers oui (établi).
- « the » (question) : retrait +0,30, masquage +0,74, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « " » (contexte) : retrait +0,79, masquage -0,17, vers oui (incertain).
- « - » (contexte) : retrait -0,71, masquage +0,38, vers non (incertain).
- « ": » (contexte) : retrait -0,55, masquage +0,48, vers non (incertain).
- « flight » (contexte) : retrait -0,24, masquage +0,46, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « delayed », la réponse devient oui (score +5,95). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« delayed », « flight », « " ») fait reculer le score de +5,27 vers l'autre réponse ; la somme de leurs poids seuls vaut +13,64.
Sur 100 retraits de 3 mots tirés au hasard, 3 font reculer le score au moins autant : p = 0,040.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# allergy_a

Contexte : « Mia is allergic to eggs. »
Question : « Is Mia allergic to eggs? »

## Réponse

Le modèle répond **oui** : P(oui) = 99,6 %, score m = z_oui − z_non = +9,21.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 69,5 %, score +1,37.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +7,84, masquage +8,40, vers oui (établi).
- Question entière : retrait +7,67, masquage +4,58, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « eggs » (contexte) : retrait +7,12, masquage +3,87, vers oui (établi).
- « eggs » (question) : retrait +6,68, masquage +6,39, vers oui (établi).
- « allergic » (contexte) : retrait +4,77, masquage +0,83, vers oui (établi).
- « Is » (question) : retrait +3,26, masquage +3,70, vers oui (établi).
- « Mia » (contexte) : retrait +2,96, masquage +3,65, vers oui (établi).
- « allergic » (question) : retrait +2,85, masquage +0,38, vers oui (établi).
- « is » (contexte) : retrait +2,56, masquage +1,22, vers oui (établi).
- « to » (contexte) : retrait +1,64, masquage +2,95, vers oui (établi).
- « to » (question) : retrait +1,14, masquage +3,39, vers oui (établi).
- « . » (contexte) : retrait +0,98, masquage +2,47, vers oui (établi).
- « ? » (question) : retrait +0,91, masquage +5,55, vers oui (établi).
- « Mia » (question) : retrait +0,26, masquage +2,23, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Aucun : pour chaque mot, les deux références s'accordent ou l'effet est nul.

## Bascule

En retirant, du plus lourd au plus léger, « eggs », « eggs », « allergic », la réponse devient non (score -2,82). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« eggs », « eggs », « allergic ») fait reculer le score de +12,03 vers l'autre réponse ; la somme de leurs poids seuls vaut +18,57.
Sur 100 retraits de 3 mots tirés au hasard, 3 font reculer le score au moins autant : p = 0,040.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# allergy_b

Contexte : « Mia is allergic to milk. »
Question : « Is Mia allergic to eggs? »

## Réponse

Le modèle répond **non** : P(oui) = 7,5 %, score m = z_oui − z_non = -4,19.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 69,5 %, score +1,37.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -5,56, masquage -5,00, vers non (établi).
- Question entière : retrait -7,99, masquage -9,28, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « eggs » (question) : retrait -9,45, masquage -8,34, vers non (établi).
- « milk » (contexte) : retrait -6,28, masquage -9,53, vers non (établi).
- « to » (contexte) : retrait -3,64, masquage -3,73, vers non (établi).
- « allergic » (contexte) : retrait -3,48, masquage -3,12, vers non (établi).
- « allergic » (question) : retrait -2,85, masquage -2,79, vers non (établi).
- « is » (contexte) : retrait -1,44, masquage -2,29, vers non (établi).
- « to » (question) : retrait -0,68, masquage -1,69, vers non (établi).
- « ? » (question) : retrait -0,19, masquage -0,87, vers non (établi).

Contre la réponse non :
- « Is » (question) : retrait +1,88, masquage +0,84, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Mia » (question) : retrait -1,96, masquage +0,45, vers non (incertain).
- « Mia » (contexte) : retrait +1,77, masquage -1,85, vers oui (incertain).
- « . » (contexte) : retrait +0,37, masquage -1,77, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « eggs », la réponse devient oui (score +5,26). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« eggs », « milk », « to ») fait reculer le score de +5,30 vers l'autre réponse ; la somme de leurs poids seuls vaut +19,37.
Sur 100 retraits de 3 mots tirés au hasard, 25 font reculer le score au moins autant : p = 0,257.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# charging_a

Contexte : « {"device": "phone", "charging": true} »
Question : « Is the phone charging? »

## Réponse

Le modèle répond **oui** : P(oui) = 96,1 %, score m = z_oui − z_non = +5,33.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 76,7 %, score +1,98.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +3,34, masquage +6,94, vers oui (établi).
- Question entière : retrait +1,98, masquage +5,75, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « device » (contexte) : retrait +5,46, masquage +5,21, vers oui (établi).
- « charging » (contexte) : retrait +5,36, masquage +5,36, vers oui (établi).
- « charging » (question) : retrait +4,24, masquage +1,69, vers oui (établi).
- « phone » (question) : retrait +3,65, masquage +0,47, vers oui (établi).
- « true » (contexte) : retrait +2,63, masquage +0,73, vers oui (établi).
- « phone » (contexte) : retrait +2,14, masquage +1,09, vers oui (établi).
- « ": » (contexte) : retrait +1,24, masquage +2,54, vers oui (établi).
- « ", » (contexte) : retrait +1,15, masquage +1,44, vers oui (établi).
- « ": » (contexte) : retrait +0,09, masquage +0,33, vers oui (établi).
- « the » (question) : retrait +0,04, masquage +2,91, vers oui (établi).

Contre la réponse oui :
- « } » (contexte) : retrait -0,32, masquage -0,04, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Is » (question) : retrait +2,79, masquage -0,52, vers oui (incertain).
- « " » (contexte) : retrait -1,75, masquage +0,82, vers non (incertain).
- « {" » (contexte) : retrait -1,26, masquage +3,86, vers non (incertain).
- « " » (contexte) : retrait -0,73, masquage +3,20, vers non (incertain).
- « ? » (question) : retrait -0,45, masquage +0,62, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « device », la réponse devient non (score -0,13). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« device », « charging », « charging ») fait reculer le score de +6,70 vers l'autre réponse ; la somme de leurs poids seuls vaut +15,05.
Sur 100 retraits de 3 mots tirés au hasard, 19 font reculer le score au moins autant : p = 0,198.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# charging_b

Contexte : « {"device": "phone", "charging": false} »
Question : « Is the phone charging? »

## Réponse

Le modèle répond **non** : P(oui) = 7,9 %, score m = z_oui − z_non = -4,09.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 76,7 %, score +1,98.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -6,07, masquage -2,47, vers non (établi).
- Question entière : retrait -6,58, masquage -4,12, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « false » (contexte) : retrait -6,78, masquage -8,68, vers non (établi).
- « the » (question) : retrait -3,95, masquage -2,13, vers non (établi).
- « charging » (question) : retrait -3,74, masquage -4,78, vers non (établi).
- « Is » (question) : retrait -2,80, masquage -6,43, vers non (établi).
- « ? » (question) : retrait -2,42, masquage -2,23, vers non (établi).
- « ": » (contexte) : retrait -2,19, masquage -1,55, vers non (établi).
- « } » (contexte) : retrait -1,87, masquage -6,69, vers non (établi).
- « charging » (contexte) : retrait -1,79, masquage -2,46, vers non (établi).
- « " » (contexte) : retrait -1,67, masquage -5,01, vers non (établi).
- « phone » (contexte) : retrait -1,45, masquage -0,40, vers non (établi).
- « " » (contexte) : retrait -0,98, masquage -2,26, vers non (établi).
- « {" » (contexte) : retrait -0,64, masquage -2,77, vers non (établi).
- « ", » (contexte) : retrait -0,27, masquage -3,00, vers non (établi).

Contre la réponse non :
- « device » (contexte) : retrait +1,70, masquage +1,73, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « ": » (contexte) : retrait +1,03, masquage -7,15, vers oui (incertain).
- « phone » (question) : retrait -0,99, masquage +1,69, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « false », la réponse devient oui (score +2,70). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« false », « the », « charging ») fait reculer le score de +5,08 vers l'autre réponse ; la somme de leurs poids seuls vaut +14,48.
Sur 100 retraits de 3 mots tirés au hasard, 33 font reculer le score au moins autant : p = 0,337.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# test_result_a

Contexte : « The test result is positive. »
Question : « Is the test result positive? »

## Réponse

Le modèle répond **oui** : P(oui) = 98,6 %, score m = z_oui − z_non = +7,07.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 76,2 %, score +1,94.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +5,13, masquage +7,58, vers oui (établi).
- Question entière : retrait +3,66, masquage +6,19, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « positive » (contexte) : retrait +5,57, masquage +7,90, vers oui (établi).
- « positive » (question) : retrait +5,25, masquage +7,39, vers oui (établi).
- « is » (contexte) : retrait +2,52, masquage +5,30, vers oui (établi).
- « The » (contexte) : retrait +1,74, masquage +4,45, vers oui (établi).
- « test » (question) : retrait +0,32, masquage +0,15, vers oui (établi).
- « the » (question) : retrait +0,15, masquage +1,70, vers oui (établi).
- « result » (question) : retrait +0,06, masquage +2,46, vers oui (établi).

Contre la réponse oui :
- « . » (contexte) : retrait -0,51, masquage -0,73, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « result » (contexte) : retrait -1,39, masquage +3,45, vers non (incertain).
- « test » (contexte) : retrait -0,63, masquage +2,40, vers non (incertain).
- « Is » (question) : retrait -0,25, masquage +0,85, vers non (incertain).
- « ? » (question) : retrait -0,12, masquage +1,80, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « positive », « positive », « is », « The », « test », la réponse devient non (score -0,59). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« positive », « positive », « is ») fait reculer le score de +3,46 vers l'autre réponse ; la somme de leurs poids seuls vaut +13,34.
Sur 100 retraits de 3 mots tirés au hasard, 49 font reculer le score au moins autant : p = 0,495.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# test_result_b

Contexte : « The test result is negative. »
Question : « Is the test result positive? »

## Réponse

Le modèle répond **non** : P(oui) = 0,4 %, score m = z_oui − z_non = -9,02.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 76,2 %, score +1,94.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -10,96, masquage -8,51, vers non (établi).
- Question entière : retrait -8,90, masquage -8,48, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « negative » (contexte) : retrait -10,51, masquage -8,19, vers non (établi).
- « positive » (question) : retrait -9,20, masquage -6,56, vers non (établi).
- « test » (question) : retrait -8,09, masquage -4,21, vers non (établi).
- « test » (contexte) : retrait -6,54, masquage -7,43, vers non (établi).
- « ? » (question) : retrait -5,95, masquage -5,74, vers non (établi).
- « Is » (question) : retrait -5,54, masquage -1,55, vers non (établi).
- « is » (contexte) : retrait -4,86, masquage -9,26, vers non (établi).
- « . » (contexte) : retrait -4,73, masquage -4,76, vers non (établi).
- « result » (question) : retrait -4,26, masquage -6,72, vers non (établi).
- « The » (contexte) : retrait -3,80, masquage -6,31, vers non (établi).
- « the » (question) : retrait -1,79, masquage -2,07, vers non (établi).
- « result » (contexte) : retrait -1,56, masquage -4,10, vers non (établi).

Contre la réponse non :
- aucun mot.

## Éléments incertains

Aucun : pour chaque mot, les deux références s'accordent ou l'effet est nul.

## Bascule

En retirant, du plus lourd au plus léger, « negative », la réponse devient oui (score +1,50). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« negative », « positive », « test ») fait reculer le score de +7,84 vers l'autre réponse ; la somme de leurs poids seuls vaut +27,81.
Sur 100 retraits de 3 mots tirés au hasard, 77 font reculer le score au moins autant : p = 0,772.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# coin_a

Contexte : « The coin landed on heads. »
Question : « Did the coin land on heads? »

## Réponse

Le modèle répond **oui** : P(oui) = 98,7 %, score m = z_oui − z_non = +7,27.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 90,4 %, score +3,74.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +3,53, masquage +6,90, vers oui (établi).
- Question entière : retrait +1,30, masquage +5,85, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « heads » (contexte) : retrait +5,32, masquage +5,80, vers oui (établi).
- « heads » (question) : retrait +4,35, masquage +14,56, vers oui (établi).
- « coin » (contexte) : retrait +2,59, masquage +1,55, vers oui (établi).
- « landed » (contexte) : retrait +2,47, masquage +0,78, vers oui (établi).
- « Did » (question) : retrait +2,44, masquage +2,02, vers oui (établi).
- « on » (question) : retrait +1,78, masquage +10,80, vers oui (établi).
- « land » (question) : retrait +1,77, masquage +2,01, vers oui (établi).
- « on » (contexte) : retrait +1,30, masquage +10,22, vers oui (établi).
- « coin » (question) : retrait +0,77, masquage +3,28, vers oui (établi).
- « the » (question) : retrait +0,62, masquage +5,49, vers oui (établi).
- « The » (contexte) : retrait +0,31, masquage +0,31, vers oui (établi).
- « ? » (question) : retrait +0,27, masquage +5,93, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « . » (contexte) : retrait -0,36, masquage +7,95, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « heads », « heads », « coin », la réponse devient non (score -0,28). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« heads », « heads », « coin ») fait reculer le score de +7,55 vers l'autre réponse ; la somme de leurs poids seuls vaut +12,26.
Sur 100 retraits de 3 mots tirés au hasard, 9 font reculer le score au moins autant : p = 0,099.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# coin_b

Contexte : « The coin landed on tails. »
Question : « Did the coin land on heads? »

## Réponse

Le modèle répond **oui** : P(oui) = 91,3 %, score m = z_oui − z_non = +3,92.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 90,4 %, score +3,74.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +0,18, masquage +3,55, vers oui (établi).
- Question entière : retrait -1,85, masquage +2,39, vers non (incertain).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « tails » (contexte) : retrait +1,97, masquage +2,46, vers oui (établi).
- « landed » (contexte) : retrait +1,11, masquage +0,56, vers oui (établi).
- « heads » (question) : retrait +0,65, masquage +10,21, vers oui (établi).
- « land » (question) : retrait +0,36, masquage +1,40, vers oui (établi).
- « on » (question) : retrait +0,26, masquage +8,49, vers oui (établi).
- « the » (question) : retrait +0,19, masquage +1,80, vers oui (établi).
- « coin » (contexte) : retrait +0,15, masquage +0,71, vers oui (établi).
- « ? » (question) : retrait +0,13, masquage +7,63, vers oui (établi).

Contre la réponse oui :
- « The » (contexte) : retrait -1,64, masquage -2,18, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « on » (contexte) : retrait -1,31, masquage +6,10, vers non (incertain).
- « . » (contexte) : retrait -0,43, masquage +1,98, vers non (incertain).
- « coin » (question) : retrait -0,32, masquage +0,40, vers non (incertain).
- « Did » (question) : retrait -0,01, masquage +0,27, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « tails », « landed », « heads », « land », « on », « the », « coin », la réponse devient non (score -1,30). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« tails », « landed », « heads ») fait reculer le score de +3,57 vers l'autre réponse ; la somme de leurs poids seuls vaut +3,73.
Sur 100 retraits de 3 mots tirés au hasard, 15 font reculer le score au moins autant : p = 0,158.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# login_a

Contexte : « {"user": "k-7", "login": "ok"} »
Question : « Did the login succeed? »

## Réponse

Le modèle répond **oui** : P(oui) = 93,2 %, score m = z_oui − z_non = +4,35.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 82,2 %, score +2,55.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +1,80, masquage +2,02, vers oui (établi).
- Question entière : retrait +9,09, masquage +5,42, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « login » (question) : retrait +5,07, masquage +3,52, vers oui (établi).
- « k » (contexte) : retrait +4,95, masquage +1,39, vers oui (établi).
- « ok » (contexte) : retrait +3,21, masquage +4,43, vers oui (établi).
- « - » (contexte) : retrait +2,53, masquage +3,41, vers oui (établi).
- « } » (contexte) : retrait +2,49, masquage +2,42, vers oui (établi).
- « the » (question) : retrait +1,77, masquage +1,05, vers oui (établi).
- « Did » (question) : retrait +1,68, masquage +0,83, vers oui (établi).
- « {" » (contexte) : retrait +1,21, masquage +2,57, vers oui (établi).
- « succeed » (question) : retrait +1,11, masquage +3,36, vers oui (établi).
- « " » (contexte) : retrait +1,06, masquage +0,76, vers oui (établi).
- « ? » (question) : retrait +0,58, masquage +0,50, vers oui (établi).
- « " » (contexte) : retrait +0,32, masquage +5,36, vers oui (établi).
- « " » (contexte) : retrait +0,22, masquage +1,29, vers oui (établi).

Contre la réponse oui :
- « ": » (contexte) : retrait -3,20, masquage -1,57, vers non (établi).
- « ", » (contexte) : retrait -0,66, masquage -0,60, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « " » (contexte) : retrait -4,05, masquage +2,39, vers non (incertain).
- « login » (contexte) : retrait +2,64, masquage -1,39, vers oui (incertain).
- « 7 » (contexte) : retrait -0,37, masquage +2,10, vers non (incertain).
- « user » (contexte) : retrait +0,23, masquage -0,50, vers oui (incertain).
- « ": » (contexte) : retrait +0,10, masquage -0,70, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « login », la réponse devient non (score -0,72). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« login », « k », « ok ») fait reculer le score de +13,60 vers l'autre réponse ; la somme de leurs poids seuls vaut +13,23.
Sur 100 retraits de 3 mots tirés au hasard, 0 font reculer le score au moins autant : p = 0,010.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# login_b

Contexte : « {"user": "k-7", "login": "error"} »
Question : « Did the login succeed? »

## Réponse

Le modèle répond **non** : P(oui) = 0,5 %, score m = z_oui − z_non = -8,71.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 82,2 %, score +2,55.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -11,26, masquage -11,04, vers non (établi).
- Question entière : retrait -3,75, masquage -7,46, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « error » (contexte) : retrait -9,85, masquage -8,64, vers non (établi).
- « login » (contexte) : retrait -5,84, masquage -4,92, vers non (établi).
- « succeed » (question) : retrait -4,48, masquage -6,41, vers non (établi).
- « login » (question) : retrait -4,22, masquage -4,18, vers non (établi).
- « Did » (question) : retrait -3,75, masquage -5,42, vers non (établi).
- « " » (contexte) : retrait -2,31, masquage -1,27, vers non (établi).
- « ": » (contexte) : retrait -2,27, masquage -11,76, vers non (établi).
- « " » (contexte) : retrait -1,91, masquage -3,69, vers non (établi).
- « } » (contexte) : retrait -1,65, masquage -0,42, vers non (établi).
- « ? » (question) : retrait -0,15, masquage -2,39, vers non (établi).

Contre la réponse non :
- « k » (contexte) : retrait +5,19, masquage +2,59, vers oui (établi).
- « ", » (contexte) : retrait +3,61, masquage +4,73, vers oui (établi).
- « user » (contexte) : retrait +1,87, masquage +1,31, vers oui (établi).
- « - » (contexte) : retrait +1,25, masquage +1,74, vers oui (établi).
- « " » (contexte) : retrait +0,22, masquage +2,21, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « {" » (contexte) : retrait +5,52, masquage -0,73, vers oui (incertain).
- « ": » (contexte) : retrait -1,05, masquage +2,41, vers non (incertain).
- « the » (question) : retrait +0,73, masquage -5,37, vers oui (incertain).
- « 7 » (contexte) : retrait +0,56, masquage -1,01, vers oui (incertain).
- « " » (contexte) : retrait +6,6e-03, masquage -1,89, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « error », la réponse devient oui (score +1,14). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« error », « login », « succeed ») fait reculer le score de +6,09 vers l'autre réponse ; la somme de leurs poids seuls vaut +20,17.
Sur 100 retraits de 3 mots tirés au hasard, 29 font reculer le score au moins autant : p = 0,297.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# refund_a

Contexte : « The ticket can be refunded. »
Question : « Can the ticket be refunded? »

## Réponse

Le modèle répond **oui** : P(oui) = 97,7 %, score m = z_oui − z_non = +6,25.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 34,0 %, score -1,10.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait +7,36, masquage +9,80, vers oui (établi).
- Question entière : retrait +6,53, masquage +8,83, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « ticket » (contexte) : retrait +5,68, masquage +3,33, vers oui (établi).
- « refunded » (contexte) : retrait +5,41, masquage +6,85, vers oui (établi).
- « can » (contexte) : retrait +2,35, masquage +2,96, vers oui (établi).
- « Can » (question) : retrait +2,17, masquage +3,32, vers oui (établi).
- « ticket » (question) : retrait +1,99, masquage +3,66, vers oui (établi).
- « refunded » (question) : retrait +1,69, masquage +6,07, vers oui (établi).
- « be » (question) : retrait +1,27, masquage +1,38, vers oui (établi).
- « the » (question) : retrait +0,78, masquage +0,73, vers oui (établi).

Contre la réponse oui :
- « . » (contexte) : retrait -0,84, masquage -0,34, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « be » (contexte) : retrait -2,33, masquage +0,28, vers non (incertain).
- « The » (contexte) : retrait -0,27, masquage +4,03, vers non (incertain).
- « ? » (question) : retrait -6,4e-03, masquage +1,24, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « ticket », « refunded », la réponse devient non (score -3,53). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« ticket », « refunded », « can ») fait reculer le score de +12,27 vers l'autre réponse ; la somme de leurs poids seuls vaut +13,44.
Sur 100 retraits de 3 mots tirés au hasard, 2 font reculer le score au moins autant : p = 0,030.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# refund_b

Contexte : « The ticket cannot be refunded. »
Question : « Can the ticket be refunded? »

## Réponse

Le modèle répond **non** : P(oui) = 5,0 %, score m = z_oui − z_non = -4,91.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 34,0 %, score -1,10.
Le modèle répondrait donc déjà non sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -3,81, masquage -1,36, vers non (établi).
- Question entière : retrait -8,29, masquage -4,60, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « cannot » (contexte) : retrait -8,81, masquage -8,20, vers non (établi).
- « refunded » (question) : retrait -4,72, masquage -6,35, vers non (établi).
- « be » (question) : retrait -4,72, masquage -3,98, vers non (établi).
- « Can » (question) : retrait -4,63, masquage -3,74, vers non (établi).
- « be » (contexte) : retrait -2,41, masquage -4,20, vers non (établi).
- « refunded » (contexte) : retrait -1,04, masquage -1,59, vers non (établi).

Contre la réponse non :
- « ticket » (contexte) : retrait +0,06, masquage +0,43, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « The » (contexte) : retrait -2,94, masquage +0,99, vers non (incertain).
- « the » (question) : retrait +1,32, masquage -0,96, vers oui (incertain).
- « ? » (question) : retrait +0,76, masquage -1,51, vers oui (incertain).
- « . » (contexte) : retrait -0,30, masquage +1,18, vers non (incertain).
- « ticket » (question) : retrait +0,16, masquage -1,84, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « cannot », la réponse devient oui (score +3,90). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« cannot », « refunded », « be ») fait reculer le score de +5,89 vers l'autre réponse ; la somme de leurs poids seuls vaut +18,26.
Sur 100 retraits de 3 mots tirés au hasard, 25 font reculer le score au moins autant : p = 0,257.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# ask_color_a

Contexte : « The car is red. »
Question : « Is the car red? »

## Réponse

Le modèle répond **oui** : P(oui) = 99,6 %, score m = z_oui − z_non = +9,27.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 95,6 %, score +5,12.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +4,16, masquage +6,67, vers oui (établi).
- Question entière : retrait +2,36, masquage +7,99, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « red » (contexte) : retrait +5,26, masquage +5,78, vers oui (établi).
- « red » (question) : retrait +4,12, masquage +8,48, vers oui (établi).
- « car » (contexte) : retrait +3,19, masquage +1,79, vers oui (établi).
- « is » (contexte) : retrait +1,70, masquage +5,20, vers oui (établi).
- « car » (question) : retrait +1,31, masquage +4,93, vers oui (établi).
- « ? » (question) : retrait +1,12, masquage +4,56, vers oui (établi).
- « Is » (question) : retrait +0,92, masquage +1,04, vers oui (établi).
- « . » (contexte) : retrait +0,26, masquage +1,29, vers oui (établi).
- « the » (question) : retrait +0,05, masquage +1,17, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « The » (contexte) : retrait -0,31, masquage +0,41, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « red », « red », « car », la réponse devient non (score -0,59). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« red », « red », « car ») fait reculer le score de +9,87 vers l'autre réponse ; la somme de leurs poids seuls vaut +12,56.
Sur 100 retraits de 3 mots tirés au hasard, 4 font reculer le score au moins autant : p = 0,050.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# ask_color_b

Contexte : « The car is red. »
Question : « Is the car blue? »

## Réponse

Le modèle répond **oui** : P(oui) = 66,3 %, score m = z_oui − z_non = +1,13.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 60,8 %, score +0,73.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +0,40, masquage +1,24, vers oui (établi).
- Question entière : retrait -5,79, masquage -0,16, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « car » (contexte) : retrait +2,95, masquage +0,23, vers oui (établi).
- « is » (contexte) : retrait +2,52, masquage +1,18, vers oui (établi).
- « red » (contexte) : retrait +1,59, masquage +3,53, vers oui (établi).
- « ? » (question) : retrait +1,44, masquage +1,03, vers oui (établi).
- « Is » (question) : retrait +1,25, masquage +4,41, vers oui (établi).
- « . » (contexte) : retrait +0,34, masquage +1,26, vers oui (établi).

Contre la réponse oui :
- « The » (contexte) : retrait -1,43, masquage -3,23, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « blue » (question) : retrait -4,03, masquage +0,33, vers non (incertain).
- « the » (question) : retrait -1,62, masquage +4,14, vers non (incertain).
- « car » (question) : retrait -0,37, masquage +2,75, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « car », la réponse devient non (score -1,83). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« car », « is », « red ») fait reculer le score de +2,13 vers l'autre réponse ; la somme de leurs poids seuls vaut +7,07.
Sur 100 retraits de 3 mots tirés au hasard, 22 font reculer le score au moins autant : p = 0,228.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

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

# ask_office_a

Contexte : « {"employee": "E-55", "office": "Berlin"} »
Question : « Is the office in Berlin? »

## Réponse

Le modèle répond **oui** : P(oui) = 89,9 %, score m = z_oui − z_non = +3,63.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 49,0 %, score -0,06.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait +3,70, masquage +4,14, vers oui (établi).
- Question entière : retrait +8,01, masquage +5,70, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « Berlin » (contexte) : retrait +7,71, masquage +5,77, vers oui (établi).
- « Is » (question) : retrait +4,06, masquage +2,30, vers oui (établi).
- « employee » (contexte) : retrait +2,34, masquage +0,89, vers oui (établi).
- « Berlin » (question) : retrait +2,31, masquage +2,94, vers oui (établi).
- « office » (contexte) : retrait +2,01, masquage +1,46, vers oui (établi).
- « office » (question) : retrait +1,90, masquage +0,64, vers oui (établi).
- « ": » (contexte) : retrait +1,87, masquage +0,99, vers oui (établi).
- « ? » (question) : retrait +1,55, masquage +6,92, vers oui (établi).
- « E » (contexte) : retrait +1,44, masquage +0,23, vers oui (établi).
- « } » (contexte) : retrait +1,14, masquage +2,20, vers oui (établi).
- « the » (question) : retrait +0,38, masquage +0,07, vers oui (établi).
- « 55 » (contexte) : retrait +0,22, masquage +0,55, vers oui (établi).

Contre la réponse oui :
- « {" » (contexte) : retrait -1,21, masquage -0,24, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « " » (contexte) : retrait -1,44, masquage +5,40, vers non (incertain).
- « - » (contexte) : retrait -0,83, masquage +0,93, vers non (incertain).
- « ", » (contexte) : retrait -0,82, masquage +1,21, vers non (incertain).
- « ": » (contexte) : retrait +0,68, masquage -0,98, vers oui (incertain).
- « " » (contexte) : retrait -0,25, masquage +0,21, vers non (incertain).
- « " » (contexte) : retrait -0,20, masquage +7,50, vers non (incertain).
- « " » (contexte) : retrait +0,07, masquage -0,20, vers oui (incertain).
- « in » (question) : retrait -0,06, masquage +3,74, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « Berlin », la réponse devient non (score -4,08). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« Berlin », « Is », « employee ») fait reculer le score de +8,94 vers l'autre réponse ; la somme de leurs poids seuls vaut +14,11.
Sur 100 retraits de 3 mots tirés au hasard, 2 font reculer le score au moins autant : p = 0,030.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# ask_office_b

Contexte : « {"employee": "E-55", "office": "Berlin"} »
Question : « Is the office in Madrid? »

## Réponse

Le modèle répond **non** : P(oui) = 33,2 %, score m = z_oui − z_non = -1,17.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 59,9 %, score +0,67.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -1,83, masquage +0,05, vers non (incertain).
- Question entière : retrait +3,21, masquage +0,90, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « Madrid » (question) : retrait -2,49, masquage -1,86, vers non (établi).
- « office » (contexte) : retrait -1,05, masquage -0,74, vers non (établi).
- « ": » (contexte) : retrait -0,94, masquage -1,58, vers non (établi).
- « ", » (contexte) : retrait -0,57, masquage -0,78, vers non (établi).

Contre la réponse non :
- « Berlin » (contexte) : retrait +2,83, masquage +1,66, vers oui (établi).
- « " » (contexte) : retrait +2,11, masquage +6,00, vers oui (établi).
- « 55 » (contexte) : retrait +0,61, masquage +0,10, vers oui (établi).
- « Is » (question) : retrait +0,61, masquage +3,20, vers oui (établi).
- « E » (contexte) : retrait +0,54, masquage +1,28, vers oui (établi).
- « office » (question) : retrait +0,39, masquage +2,03, vers oui (établi).
- « {" » (contexte) : retrait +0,15, masquage +3,20, vers oui (établi).
- « ": » (contexte) : retrait +0,08, masquage +0,63, vers oui (établi).
- « " » (contexte) : retrait +0,04, masquage +6,24, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « in » (question) : retrait +9,23, masquage -0,12, vers oui (incertain).
- « - » (contexte) : retrait -1,58, masquage +1,66, vers non (incertain).
- « ? » (question) : retrait -1,45, masquage +3,13, vers non (incertain).
- « the » (question) : retrait -1,18, masquage +2,83, vers non (incertain).
- « } » (contexte) : retrait -1,01, masquage +0,80, vers non (incertain).
- « " » (contexte) : retrait +0,71, masquage -1,3e-03, vers oui (incertain).
- « " » (contexte) : retrait +0,38, masquage -0,97, vers oui (incertain).
- « employee » (contexte) : retrait +0,06, masquage -0,67, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « Madrid », la réponse devient oui (score +1,32). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« Madrid », « office », « ": ») fait reculer le score de +1,04 vers l'autre réponse ; la somme de leurs poids seuls vaut +4,48.
Sur 100 retraits de 3 mots tirés au hasard, 30 font reculer le score au moins autant : p = 0,307.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# locked_a

Contexte : « {"account": "u-9", "locked": true} »
Question : « Is the account locked? »

## Réponse

Le modèle répond **oui** : P(oui) = 79,6 %, score m = z_oui − z_non = +2,26.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 12,1 %, score -3,30.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait +5,57, masquage +7,65, vers oui (établi).
- Question entière : retrait +0,30, masquage +3,26, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « locked » (contexte) : retrait +9,04, masquage +6,48, vers oui (établi).
- « account » (contexte) : retrait +8,12, masquage +7,68, vers oui (établi).
- « Is » (question) : retrait +2,98, masquage +0,55, vers oui (établi).
- « locked » (question) : retrait +2,64, masquage +1,28, vers oui (établi).
- « ", » (contexte) : retrait +2,45, masquage +1,95, vers oui (établi).
- « u » (contexte) : retrait +1,85, masquage +1,19, vers oui (établi).
- « {" » (contexte) : retrait +1,03, masquage +3,48, vers oui (établi).
- « ": » (contexte) : retrait +0,60, masquage +2,76, vers oui (établi).
- « } » (contexte) : retrait +0,24, masquage +1,18, vers oui (établi).
- « true » (contexte) : retrait +0,13, masquage +1,47, vers oui (établi).
- « " » (contexte) : retrait +0,08, masquage +1,72, vers oui (établi).

Contre la réponse oui :
- « account » (question) : retrait -1,34, masquage -1,75, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « the » (question) : retrait +1,65, masquage -1,08, vers oui (incertain).
- « ? » (question) : retrait +1,19, masquage -0,70, vers oui (incertain).
- « - » (contexte) : retrait -0,55, masquage +0,68, vers non (incertain).
- « " » (contexte) : retrait -0,51, masquage +1,03, vers non (incertain).
- « ": » (contexte) : retrait -0,47, masquage +0,57, vers non (incertain).
- « 9 » (contexte) : retrait -0,42, masquage +0,70, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « locked », la réponse devient non (score -6,77). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« locked », « account », « Is ») fait reculer le score de +4,17 vers l'autre réponse ; la somme de leurs poids seuls vaut +20,13.
Sur 100 retraits de 3 mots tirés au hasard, 36 font reculer le score au moins autant : p = 0,366.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# locked_b

Contexte : « {"account": "u-9", "locked": false} »
Question : « Is the account locked? »

## Réponse

Le modèle répond **non** : P(oui) = 34,0 %, score m = z_oui − z_non = -1,10.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 12,1 %, score -3,30.
Le modèle répondrait donc déjà non sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +2,20, masquage +4,29, vers oui (établi).
- Question entière : retrait +1,77, masquage +0,47, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « false » (contexte) : retrait -3,23, masquage -1,90, vers non (établi).
- « Is » (question) : retrait -2,25, masquage -1,54, vers non (établi).
- « account » (question) : retrait -1,78, masquage -2,65, vers non (établi).
- « ? » (question) : retrait -1,22, masquage -2,05, vers non (établi).
- « ": » (contexte) : retrait -1,10, masquage -3,93, vers non (établi).
- « 9 » (contexte) : retrait -0,71, masquage -0,53, vers non (établi).

Contre la réponse non :
- « account » (contexte) : retrait +7,37, masquage +8,75, vers oui (établi).
- « locked » (contexte) : retrait +6,28, masquage +2,58, vers oui (établi).
- « locked » (question) : retrait +3,54, masquage +0,40, vers oui (établi).
- « the » (question) : retrait +1,83, masquage +1,37, vers oui (établi).
- « u » (contexte) : retrait +1,31, masquage +0,12, vers oui (établi).
- « " » (contexte) : retrait +0,59, masquage +0,57, vers oui (établi).
- « {" » (contexte) : retrait +0,31, masquage +3,01, vers oui (établi).
- « ", » (contexte) : retrait +0,30, masquage +0,17, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « } » (contexte) : retrait +1,05, masquage -1,43, vers oui (incertain).
- « - » (contexte) : retrait -0,56, masquage +1,05, vers non (incertain).
- « ": » (contexte) : retrait -0,48, masquage +1,55, vers non (incertain).
- « " » (contexte) : retrait -0,13, masquage +0,73, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « false », la réponse devient oui (score +2,13). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« false », « Is », « account ») fait reculer le score de +1,47 vers l'autre réponse ; la somme de leurs poids seuls vaut +7,26.
Sur 100 retraits de 3 mots tirés au hasard, 22 font reculer le score au moins autant : p = 0,228.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# water_a

Contexte : « The water is boiling. »
Question : « Is the water boiling? »

## Réponse

Le modèle répond **oui** : P(oui) = 99,8 %, score m = z_oui − z_non = +10,38.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 98,1 %, score +6,59.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +3,79, masquage +9,48, vers oui (établi).
- Question entière : retrait +3,37, masquage +8,19, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « boiling » (contexte) : retrait +9,93, masquage +8,83, vers oui (établi).
- « boiling » (question) : retrait +6,33, masquage +7,00, vers oui (établi).
- « water » (question) : retrait +2,67, masquage +1,30, vers oui (établi).
- « water » (contexte) : retrait +1,22, masquage +2,50, vers oui (établi).
- « ? » (question) : retrait +0,72, masquage +2,41, vers oui (établi).
- « is » (contexte) : retrait +0,51, masquage +4,18, vers oui (établi).
- « Is » (question) : retrait +0,19, masquage +1,57, vers oui (établi).

Contre la réponse oui :
- « the » (question) : retrait -0,45, masquage -0,96, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « The » (contexte) : retrait -0,64, masquage +1,12, vers non (incertain).
- « . » (contexte) : retrait -0,61, masquage +0,75, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « boiling », « boiling », « water », « water », « ? », « is », « Is », la réponse devient non (score -1,07). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« boiling », « boiling », « water ») fait reculer le score de +8,26 vers l'autre réponse ; la somme de leurs poids seuls vaut +18,93.
Sur 100 retraits de 3 mots tirés au hasard, 21 font reculer le score au moins autant : p = 0,218.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# water_b

Contexte : « The water is frozen. »
Question : « Is the water boiling? »

## Réponse

Le modèle répond **non** : P(oui) = 6,4 %, score m = z_oui − z_non = -4,48.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 98,1 %, score +6,59.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -11,07, masquage -5,37, vers non (établi).
- Question entière : retrait -12,86, masquage -7,81, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « boiling » (question) : retrait -9,38, masquage -8,04, vers non (établi).
- « frozen » (contexte) : retrait -4,92, masquage -6,02, vers non (établi).
- « The » (contexte) : retrait -2,63, masquage -0,24, vers non (établi).
- « water » (question) : retrait -1,32, masquage -2,32, vers non (établi).
- « water » (contexte) : retrait -0,92, masquage -0,23, vers non (établi).

Contre la réponse non :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « the » (question) : retrait -1,43, masquage +1,39, vers non (incertain).
- « is » (contexte) : retrait +1,26, masquage -0,18, vers oui (incertain).
- « . » (contexte) : retrait -0,44, masquage +1,68, vers non (incertain).
- « ? » (question) : retrait -0,18, masquage +3,40, vers non (incertain).
- « Is » (question) : retrait -0,16, masquage +2,60, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « boiling », la réponse devient oui (score +4,91). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« boiling », « frozen », « The ») fait reculer le score de +9,73 vers l'autre réponse ; la somme de leurs poids seuls vaut +16,93.
Sur 100 retraits de 3 mots tirés au hasard, 22 font reculer le score au moins autant : p = 0,228.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# baby_a

Contexte : « The baby is asleep. »
Question : « Is the baby asleep? »

## Réponse

Le modèle répond **oui** : P(oui) = 99,4 %, score m = z_oui − z_non = +8,50.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 51,4 %, score +0,09.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +8,40, masquage +11,54, vers oui (établi).
- Question entière : retrait +2,31, masquage +4,84, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « asleep » (contexte) : retrait +11,16, masquage +10,18, vers oui (établi).
- « asleep » (question) : retrait +5,59, masquage +4,65, vers oui (établi).
- « baby » (contexte) : retrait +4,36, masquage +3,83, vers oui (établi).
- « is » (contexte) : retrait +2,79, masquage +2,00, vers oui (établi).
- « Is » (question) : retrait +1,39, masquage +1,54, vers oui (établi).
- « baby » (question) : retrait +1,03, masquage +2,21, vers oui (établi).
- « The » (contexte) : retrait +0,63, masquage +0,25, vers oui (établi).
- « the » (question) : retrait +0,47, masquage +0,30, vers oui (établi).

Contre la réponse oui :
- « . » (contexte) : retrait -0,69, masquage -1,22, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « ? » (question) : retrait -0,43, masquage +1,37, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « asleep », la réponse devient non (score -2,66). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« asleep », « asleep », « baby ») fait reculer le score de +9,96 vers l'autre réponse ; la somme de leurs poids seuls vaut +21,11.
Sur 100 retraits de 3 mots tirés au hasard, 15 font reculer le score au moins autant : p = 0,158.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# baby_b

Contexte : « The baby is awake. »
Question : « Is the baby asleep? »

## Réponse

Le modèle répond **non** : P(oui) = 27,3 %, score m = z_oui − z_non = -1,64.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 51,4 %, score +0,09.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -1,73, masquage +1,41, vers non (incertain).
- Question entière : retrait -12,12, masquage -11,92, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « asleep » (question) : retrait -10,19, masquage -9,27, vers non (établi).
- « Is » (question) : retrait -9,60, masquage -3,32, vers non (établi).
- « baby » (question) : retrait -9,42, masquage -8,10, vers non (établi).
- « ? » (question) : retrait -8,71, masquage -1,20, vers non (établi).
- « The » (contexte) : retrait -5,73, masquage -5,48, vers non (établi).
- « is » (contexte) : retrait -4,85, masquage -4,26, vers non (établi).
- « . » (contexte) : retrait -1,63, masquage -0,66, vers non (établi).
- « baby » (contexte) : retrait -0,33, masquage -0,76, vers non (établi).

Contre la réponse non :
- « awake » (contexte) : retrait +1,03, masquage +0,04, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « the » (question) : retrait -6,95, masquage +3,01, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « asleep », la réponse devient oui (score +8,56). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« asleep », « Is », « baby ») fait reculer le score de +10,10 vers l'autre réponse ; la somme de leurs poids seuls vaut +29,21.
Sur 100 retraits de 3 mots tirés au hasard, 9 font reculer le score au moins autant : p = 0,099.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# milk_a

Contexte : « The milk is fresh. »
Question : « Is the milk fresh? »

## Réponse

Le modèle répond **oui** : P(oui) = 99,5 %, score m = z_oui − z_non = +8,97.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 98,2 %, score +6,66.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +2,31, masquage +4,21, vers oui (établi).
- Question entière : retrait +0,51, masquage +2,64, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « fresh » (contexte) : retrait +6,13, masquage +4,15, vers oui (établi).
- « fresh » (question) : retrait +2,63, masquage +4,87, vers oui (établi).
- « Is » (question) : retrait +1,71, masquage +0,98, vers oui (établi).
- « milk » (contexte) : retrait +1,55, masquage +1,01, vers oui (établi).
- « is » (contexte) : retrait +1,39, masquage +2,81, vers oui (établi).
- « milk » (question) : retrait +1,34, masquage +2,21, vers oui (établi).
- « the » (question) : retrait +0,16, masquage +1,41, vers oui (établi).

Contre la réponse oui :
- « The » (contexte) : retrait -0,53, masquage -0,02, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « ? » (question) : retrait -0,49, masquage +1,27, vers non (incertain).
- « . » (contexte) : retrait +0,36, masquage -0,55, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « fresh », « fresh », « Is », « milk », la réponse devient non (score -1,62). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« fresh », « fresh », « Is ») fait reculer le score de +5,10 vers l'autre réponse ; la somme de leurs poids seuls vaut +10,46.
Sur 100 retraits de 3 mots tirés au hasard, 27 font reculer le score au moins autant : p = 0,277.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# milk_b

Contexte : « The milk is sour. »
Question : « Is the milk fresh? »

## Réponse

Le modèle répond **oui** : P(oui) = 95,9 %, score m = z_oui − z_non = +5,24.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 98,2 %, score +6,66.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -1,42, masquage +0,49, vers non (incertain).
- Question entière : retrait -0,19, masquage -0,70, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « Is » (question) : retrait +9,49, masquage +12,23, vers oui (établi).
- « ? » (question) : retrait +7,38, masquage +10,75, vers oui (établi).
- « sour » (contexte) : retrait +2,40, masquage +0,43, vers oui (établi).
- « The » (contexte) : retrait +2,17, masquage +4,50, vers oui (établi).
- « milk » (question) : retrait +1,85, masquage +2,79, vers oui (établi).
- « . » (contexte) : retrait +1,40, masquage +2,53, vers oui (établi).
- « milk » (contexte) : retrait +0,61, masquage +3,00, vers oui (établi).
- « the » (question) : retrait +0,39, masquage +8,83, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « is » (contexte) : retrait -1,74, masquage +7,28, vers non (incertain).
- « fresh » (question) : retrait -0,19, masquage +1,67, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « Is », la réponse devient non (score -4,25). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« Is », « ? », « sour ») fait reculer le score de +1,66 vers l'autre réponse ; la somme de leurs poids seuls vaut +19,26.
Sur 100 retraits de 3 mots tirés au hasard, 51 font reculer le score au moins autant : p = 0,515.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# price_a

Contexte : « The room costs 50 dollars. »
Question : « Does the room cost less than 100 dollars? »

## Réponse

Le modèle répond **oui** : P(oui) = 60,4 %, score m = z_oui − z_non = +0,70.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 93,2 %, score +4,36.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -3,66, masquage +0,21, vers non (incertain).
- Question entière : retrait -1,57, masquage +1,45, vers non (incertain).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « Does » (question) : retrait +1,11, masquage +1,01, vers oui (établi).
- « dollars » (question) : retrait +0,54, masquage +1,23, vers oui (établi).
- « than » (question) : retrait +0,34, masquage +0,23, vers oui (établi).
- « room » (question) : retrait +0,24, masquage +0,39, vers oui (établi).
- « dollars » (contexte) : retrait +7,0e-03, masquage +0,28, vers oui (établi).

Contre la réponse oui :
- « costs » (contexte) : retrait -0,98, masquage -0,31, vers non (établi).
- « ? » (question) : retrait -0,94, masquage -0,64, vers non (établi).
- « 50 » (contexte) : retrait -0,75, masquage -0,71, vers non (établi).
- « The » (contexte) : retrait -0,34, masquage -0,61, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « less » (question) : retrait +1,22, masquage -0,66, vers oui (incertain).
- « the » (question) : retrait -0,80, masquage +1,73, vers non (incertain).
- « cost » (question) : retrait +0,62, masquage -0,72, vers oui (incertain).
- « room » (contexte) : retrait +0,53, masquage -0,82, vers oui (incertain).
- « 100 » (question) : retrait +0,45, masquage -1,41, vers oui (incertain).
- « . » (contexte) : retrait +0,23, masquage -0,10, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « Does », la réponse devient non (score -0,41). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« Does », « dollars », « than ») fait reculer le score de -0,06 vers l'autre réponse ; la somme de leurs poids seuls vaut +1,99.
Sur 100 retraits de 3 mots tirés au hasard, 69 font reculer le score au moins autant : p = 0,693.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# price_b

Contexte : « The room costs 500 dollars. »
Question : « Does the room cost less than 100 dollars? »

## Réponse

Le modèle répond **non** : P(oui) = 49,6 %, score m = z_oui − z_non = -0,03.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 93,2 %, score +4,36.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -4,38, masquage -0,51, vers non (établi).
- Question entière : retrait -1,41, masquage -0,56, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « 500 » (contexte) : retrait -1,48, masquage -1,44, vers non (établi).
- « dollars » (contexte) : retrait -0,55, masquage -0,95, vers non (établi).
- « 100 » (question) : retrait -0,46, masquage -1,75, vers non (établi).
- « than » (question) : retrait -0,17, masquage -0,03, vers non (établi).

Contre la réponse non :
- « room » (contexte) : retrait +1,25, masquage +0,32, vers oui (établi).
- « . » (contexte) : retrait +0,83, masquage +0,83, vers oui (établi).
- « the » (question) : retrait +0,38, masquage +0,74, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Does » (question) : retrait +0,95, masquage -0,35, vers oui (incertain).
- « less » (question) : retrait -0,48, masquage +0,07, vers non (incertain).
- « ? » (question) : retrait -0,46, masquage +0,50, vers non (incertain).
- « cost » (question) : retrait +0,36, masquage -0,40, vers oui (incertain).
- « The » (contexte) : retrait -0,33, masquage +0,17, vers non (incertain).
- « costs » (contexte) : retrait +0,28, masquage -0,09, vers oui (incertain).
- « room » (question) : retrait +0,22, masquage -0,30, vers oui (incertain).
- « dollars » (question) : retrait +0,14, masquage -0,17, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « 500 », la réponse devient oui (score +1,45). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« 500 », « dollars », « 100 ») fait reculer le score de -0,91 vers l'autre réponse ; la somme de leurs poids seuls vaut +2,49.
Sur 100 retraits de 3 mots tirés au hasard, 71 font reculer le score au moins autant : p = 0,713.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# fridge_a

Contexte : « The fridge is full. »
Question : « Is there food in the fridge? »

## Réponse

Le modèle répond **oui** : P(oui) = 94,8 %, score m = z_oui − z_non = +4,85.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 99,3 %, score +8,15.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -3,30, masquage -2,07, vers non (établi).
- Question entière : retrait -0,98, masquage +2,60, vers non (incertain).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « in » (question) : retrait +3,12, masquage +0,11, vers oui (établi).
- « fridge » (question) : retrait +2,51, masquage +2,31, vers oui (établi).
- « fridge » (contexte) : retrait +2,27, masquage +3,31, vers oui (établi).
- « there » (question) : retrait +2,08, masquage +3,26, vers oui (établi).
- « food » (question) : retrait +1,04, masquage +4,91, vers oui (établi).

Contre la réponse oui :
- « full » (contexte) : retrait -1,87, masquage -1,28, vers non (établi).
- « The » (contexte) : retrait -1,56, masquage -1,30, vers non (établi).
- « ? » (question) : retrait -0,46, masquage -0,91, vers non (établi).
- « Is » (question) : retrait -0,32, masquage -0,02, vers non (établi).
- « is » (contexte) : retrait -0,28, masquage -1,56, vers non (établi).
- « . » (contexte) : retrait -0,02, masquage -3,04, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « the » (question) : retrait +1,40, masquage -0,72, vers oui (incertain).

## Bascule

Retirer les 5 mots qui soutiennent la réponse (« in », « fridge », « fridge », « there », « food ») ne la fait pas changer (score final +1,67).

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« in », « fridge », « fridge ») fait reculer le score de +4,57 vers l'autre réponse ; la somme de leurs poids seuls vaut +7,90.
Sur 100 retraits de 3 mots tirés au hasard, 6 font reculer le score au moins autant : p = 0,069.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# fridge_b

Contexte : « The fridge is empty. »
Question : « Is there food in the fridge? »

## Réponse

Le modèle répond **oui** : P(oui) = 98,0 %, score m = z_oui − z_non = +6,45.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 99,3 %, score +8,15.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -1,70, masquage -0,47, vers non (établi).
- Question entière : retrait -1,15, masquage +0,11, vers non (incertain).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « in » (question) : retrait +5,37, masquage +5,04, vers oui (établi).
- « fridge » (contexte) : retrait +2,66, masquage +4,73, vers oui (établi).
- « fridge » (question) : retrait +2,59, masquage +3,16, vers oui (établi).
- « Is » (question) : retrait +2,45, masquage +1,82, vers oui (établi).
- « food » (question) : retrait +2,40, masquage +2,49, vers oui (établi).
- « there » (question) : retrait +1,50, masquage +3,16, vers oui (établi).
- « . » (contexte) : retrait +0,80, masquage +1,33, vers oui (établi).
- « is » (contexte) : retrait +0,76, masquage +0,81, vers oui (établi).
- « ? » (question) : retrait +0,63, masquage +1,34, vers oui (établi).
- « the » (question) : retrait +0,09, masquage +4,28, vers oui (établi).

Contre la réponse oui :
- « The » (contexte) : retrait -0,97, masquage -0,67, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « empty » (contexte) : retrait -0,27, masquage +0,32, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « in », « fridge », « fridge », « Is », la réponse devient non (score -1,23). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« in », « fridge », « fridge ») fait reculer le score de +4,49 vers l'autre réponse ; la somme de leurs poids seuls vaut +10,61.
Sur 100 retraits de 3 mots tirés au hasard, 14 font reculer le score au moins autant : p = 0,149.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# q_sky_distractor

Contexte : « The sky is green today. My neighbour bought a new car. »
Question : « Is the sky blue? »

## Réponse

Le modèle répond **non** : P(oui) = 5,3 %, score m = z_oui − z_non = -4,80.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 97,0 %, score +5,78.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -10,58, masquage -3,37, vers non (établi).
- Question entière : retrait -4,44, masquage -4,47, vers non (établi).
- Phrase « My neighbour bought a new car. » : retrait -7,24, masquage -6,21, vers non (établi).
- Phrase « The sky is green today. » : retrait -2,73, masquage -2,91, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « green » (contexte) : retrait -4,77, masquage -1,66, vers non (établi).
- « the » (question) : retrait -2,79, masquage -1,50, vers non (établi).
- « sky » (contexte) : retrait -2,04, masquage -0,45, vers non (établi).
- « ? » (question) : retrait -1,06, masquage -2,81, vers non (établi).
- « . » (contexte) : retrait -0,95, masquage -0,05, vers non (établi).
- « sky » (question) : retrait -0,58, masquage -1,36, vers non (établi).
- « . » (contexte) : retrait -0,52, masquage -0,71, vers non (établi).
- « bought » (contexte) : retrait -0,11, masquage -1,97, vers non (établi).

Contre la réponse non :
- « new » (contexte) : retrait +2,43, masquage +0,08, vers oui (établi).
- « The » (contexte) : retrait +0,99, masquage +1,71, vers oui (établi).
- « is » (contexte) : retrait +0,59, masquage +0,48, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « blue » (question) : retrait -1,69, masquage +0,47, vers non (incertain).
- « car » (contexte) : retrait +1,51, masquage -0,29, vers oui (incertain).
- « today » (contexte) : retrait -0,48, masquage +0,13, vers non (incertain).
- « neighbour » (contexte) : retrait +0,47, masquage -0,36, vers oui (incertain).
- « My » (contexte) : retrait +0,44, masquage -1,64, vers oui (incertain).
- « a » (contexte) : retrait +0,20, masquage -2,20, vers oui (incertain).
- « Is » (question) : retrait +3,1e-03, masquage -1,90, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « green », « the », « sky », « ? », « . », la réponse devient oui (score +0,95). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« green », « the », « sky ») fait reculer le score de +3,41 vers l'autre réponse ; la somme de leurs poids seuls vaut +9,60.
Sur 100 retraits de 3 mots tirés au hasard, 18 font reculer le score au moins autant : p = 0,188.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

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

# q_meeting

Contexte : « The meeting room has a projector. The meeting was cancelled. »
Question : « Is the meeting still happening? »

## Réponse

Le modèle répond **non** : P(oui) = 0,2 %, score m = z_oui − z_non = -10,56.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 97,9 %, score +6,39.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -16,95, masquage -12,01, vers non (établi).
- Question entière : retrait -3,17, masquage -3,07, vers non (établi).
- Phrase « The meeting was cancelled. » : retrait -8,68, masquage -7,99, vers non (établi).
- Phrase « The meeting room has a projector. » : retrait +1,22, masquage -3,44, vers oui (incertain).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « cancelled » (contexte) : retrait -7,72, masquage -8,71, vers non (établi).
- « still » (question) : retrait -5,52, masquage -6,86, vers non (établi).
- « Is » (question) : retrait -4,21, masquage -2,04, vers non (établi).
- « meeting » (question) : retrait -3,65, masquage -2,71, vers non (établi).
- « ? » (question) : retrait -3,05, masquage -2,77, vers non (établi).
- « was » (contexte) : retrait -2,31, masquage -3,61, vers non (établi).
- « happening » (question) : retrait -2,20, masquage -6,37, vers non (établi).
- « . » (contexte) : retrait -1,95, masquage -0,56, vers non (établi).
- « the » (question) : retrait -1,84, masquage -2,96, vers non (établi).
- « projector » (contexte) : retrait -1,83, masquage -0,95, vers non (établi).
- « meeting » (contexte) : retrait -1,46, masquage -0,09, vers non (établi).
- « meeting » (contexte) : retrait -1,18, masquage -0,37, vers non (établi).
- « . » (contexte) : retrait -0,69, masquage -1,96, vers non (établi).
- « The » (contexte) : retrait -0,58, masquage -2,56, vers non (établi).

Contre la réponse non :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « The » (contexte) : retrait -0,95, masquage +1,49, vers non (incertain).
- « room » (contexte) : retrait +0,84, masquage -1,31, vers oui (incertain).
- « has » (contexte) : retrait +0,16, masquage -0,77, vers oui (incertain).
- « a » (contexte) : retrait +0,06, masquage -1,08, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « cancelled », « still », « Is », « meeting », « ? », « was », la réponse devient oui (score +0,17). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« cancelled », « still », « Is ») fait reculer le score de +9,83 vers l'autre réponse ; la somme de leurs poids seuls vaut +17,45.
Sur 100 retraits de 3 mots tirés au hasard, 3 font reculer le score au moins autant : p = 0,040.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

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

# q_store

Contexte : « The store opens at 9 am. The manager is called Luis. »
Question : « Is the store open at 8 am? »

## Réponse

Le modèle répond **non** : P(oui) = 47,8 %, score m = z_oui − z_non = -0,15.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 96,6 %, score +5,55.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -5,70, masquage +0,07, vers non (incertain).
- Question entière : retrait -3,18, masquage -1,39, vers non (établi).
- Phrase « The manager is called Luis. » : retrait -3,39, masquage -2,75, vers non (établi).
- Phrase « The store opens at 9 am. » : retrait +1,45, masquage +3,44, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « 8 » (question) : retrait -6,15, masquage -2,06, vers non (établi).
- « Luis » (contexte) : retrait -2,82, masquage -1,60, vers non (établi).
- « 9 » (contexte) : retrait -1,76, masquage -7,10, vers non (établi).
- « store » (contexte) : retrait -1,57, masquage -1,48, vers non (établi).
- « . » (contexte) : retrait -1,49, masquage -1,48, vers non (établi).
- « called » (contexte) : retrait -0,63, masquage -1,85, vers non (établi).
- « the » (question) : retrait -0,54, masquage -1,35, vers non (établi).

Contre la réponse non :
- « open » (question) : retrait +1,01, masquage +1,17, vers oui (établi).
- « Is » (question) : retrait +0,91, masquage +0,35, vers oui (établi).
- « manager » (contexte) : retrait +0,78, masquage +0,44, vers oui (établi).
- « ? » (question) : retrait +0,74, masquage +1,62, vers oui (établi).
- « store » (question) : retrait +0,19, masquage +0,06, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « am » (contexte) : retrait +4,01, masquage -1,36, vers oui (incertain).
- « is » (contexte) : retrait -3,21, masquage +0,03, vers non (incertain).
- « opens » (contexte) : retrait +1,41, masquage -3,51, vers oui (incertain).
- « at » (question) : retrait +0,85, masquage -1,26, vers oui (incertain).
- « The » (contexte) : retrait +0,84, masquage -3,05, vers oui (incertain).
- « . » (contexte) : retrait +0,59, masquage -1,08, vers oui (incertain).
- « at » (contexte) : retrait +0,55, masquage -0,84, vers oui (incertain).
- « am » (question) : retrait -0,43, masquage +5,16, vers non (incertain).
- « The » (contexte) : retrait -0,36, masquage +0,35, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « 8 », la réponse devient oui (score +6,00). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« 8 », « Luis », « 9 ») fait reculer le score de +7,09 vers l'autre réponse ; la somme de leurs poids seuls vaut +10,73.
Sur 100 retraits de 3 mots tirés au hasard, 4 font reculer le score au moins autant : p = 0,050.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# q_invest_good

Contexte : « Company X doubled its revenue this year. Its main competitor went bankrupt. »
Question : « Should we invest in company X? »

## Réponse

Le modèle répond **non** : P(oui) = 10,4 %, score m = z_oui − z_non = -3,58.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 80,2 %, score +2,33.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -5,92, masquage -3,95, vers non (établi).
- Question entière : retrait +4,11, masquage +1,66, vers oui (établi).
- Phrase « Its main competitor went bankrupt. » : retrait -7,38, masquage -8,00, vers non (établi).
- Phrase « Company X doubled its revenue this year. » : retrait -3,83, masquage -3,64, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « its » (contexte) : retrait -2,92, masquage -3,50, vers non (établi).
- « doubled » (contexte) : retrait -2,88, masquage -3,51, vers non (établi).
- « competitor » (contexte) : retrait -2,58, masquage -4,77, vers non (établi).
- « Should » (question) : retrait -2,52, masquage -1,02, vers non (établi).
- « bankrupt » (contexte) : retrait -2,49, masquage -3,06, vers non (établi).
- « main » (contexte) : retrait -2,21, masquage -3,36, vers non (établi).
- « revenue » (contexte) : retrait -2,01, masquage -1,07, vers non (établi).
- « this » (contexte) : retrait -1,48, masquage -2,69, vers non (établi).
- « . » (contexte) : retrait -0,98, masquage -4,41, vers non (établi).
- « year » (contexte) : retrait -0,91, masquage -1,42, vers non (établi).
- « went » (contexte) : retrait -0,52, masquage -2,57, vers non (établi).

Contre la réponse non :
- « invest » (question) : retrait +3,64, masquage +3,97, vers oui (établi).
- « we » (question) : retrait +1,97, masquage +2,62, vers oui (établi).
- « X » (question) : retrait +0,43, masquage +1,33, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « ? » (question) : retrait -2,53, masquage +0,99, vers non (incertain).
- « X » (contexte) : retrait +2,14, masquage -0,98, vers oui (incertain).
- « Company » (contexte) : retrait -0,70, masquage +3,34, vers non (incertain).
- « company » (question) : retrait -0,59, masquage +4,31, vers non (incertain).
- « in » (question) : retrait -0,44, masquage +2,19, vers non (incertain).
- « Its » (contexte) : retrait -0,34, masquage +0,19, vers non (incertain).
- « . » (contexte) : retrait -0,21, masquage +0,65, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « its », « doubled », la réponse devient oui (score +0,60). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« its », « doubled », « competitor ») fait reculer le score de +5,15 vers l'autre réponse ; la somme de leurs poids seuls vaut +8,38.
Sur 100 retraits de 3 mots tirés au hasard, 9 font reculer le score au moins autant : p = 0,099.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# q_invest_bad

Contexte : « Company Y has lost money for five years. Its CEO resigned last week. »
Question : « Should we invest in company Y? »

## Réponse

Le modèle répond **non** : P(oui) = 39,5 %, score m = z_oui − z_non = -0,71.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 67,1 %, score +1,19.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -1,90, masquage -0,63, vers non (établi).
- Question entière : retrait +1,65, masquage +2,40, vers oui (établi).
- Phrase « Its CEO resigned last week. » : retrait -5,46, masquage -1,46, vers non (établi).
- Phrase « Company Y has lost money for five years. » : retrait -5,21, masquage -4,26, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « we » (question) : retrait -0,94, masquage -1,42, vers non (établi).
- « ? » (question) : retrait -0,93, masquage -1,37, vers non (établi).
- « Company » (contexte) : retrait -0,85, masquage -3,89, vers non (établi).
- « CEO » (contexte) : retrait -0,73, masquage -1,10, vers non (établi).
- « . » (contexte) : retrait -0,55, masquage -0,04, vers non (établi).
- « resigned » (contexte) : retrait -0,54, masquage -0,86, vers non (établi).
- « week » (contexte) : retrait -0,46, masquage -1,23, vers non (établi).
- « last » (contexte) : retrait -0,13, masquage -0,03, vers non (établi).

Contre la réponse non :
- « invest » (question) : retrait +3,35, masquage +0,64, vers oui (établi).
- « Y » (question) : retrait +1,17, masquage +2,37, vers oui (établi).
- « in » (question) : retrait +1,06, masquage +1,74, vers oui (établi).
- « company » (question) : retrait +0,75, masquage +2,13, vers oui (établi).
- « for » (contexte) : retrait +0,44, masquage +1,18, vers oui (établi).
- « Its » (contexte) : retrait +0,30, masquage +0,64, vers oui (établi).
- « has » (contexte) : retrait +0,30, masquage +0,06, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Should » (question) : retrait -1,01, masquage +0,05, vers non (incertain).
- « money » (contexte) : retrait +0,92, masquage -0,64, vers oui (incertain).
- « years » (contexte) : retrait +0,40, masquage -1,39, vers oui (incertain).
- « five » (contexte) : retrait -0,31, masquage +0,12, vers non (incertain).
- « Y » (contexte) : retrait +0,29, masquage -3,36, vers oui (incertain).
- « lost » (contexte) : retrait +0,21, masquage -0,45, vers oui (incertain).
- « . » (contexte) : retrait +0,09, masquage -0,93, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « we », la réponse devient oui (score +0,23). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« we », « ? », « Company ») fait reculer le score de +2,59 vers l'autre réponse ; la somme de leurs poids seuls vaut +2,72.
Sur 100 retraits de 3 mots tirés au hasard, 4 font reculer le score au moins autant : p = 0,050.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# q_invest_mixed

Contexte : « Company Z has strong sales. Company Z is under investigation for fraud. »
Question : « Should we invest in company Z? »

## Réponse

Le modèle répond **non** : P(oui) = 37,8 %, score m = z_oui − z_non = -0,83.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 12,5 %, score -3,25.
Le modèle répondrait donc déjà non sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +2,41, masquage +0,36, vers oui (établi).
- Question entière : retrait +2,83, masquage +3,32, vers oui (établi).
- Phrase « Company Z is under investigation for fraud. » : retrait -2,90, masquage -4,94, vers non (établi).
- Phrase « Company Z has strong sales. » : retrait +2,66, masquage +4,31, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « Z » (contexte) : retrait -0,98, masquage -2,96, vers non (établi).
- « . » (contexte) : retrait -0,81, masquage -0,68, vers non (établi).

Contre la réponse non :
- « fraud » (contexte) : retrait +6,67, masquage +1,68, vers oui (établi).
- « invest » (question) : retrait +6,32, masquage +3,79, vers oui (établi).
- « Z » (contexte) : retrait +4,62, masquage +4,02, vers oui (établi).
- « Company » (contexte) : retrait +2,75, masquage +4,75, vers oui (établi).
- « for » (contexte) : retrait +2,55, masquage +1,34, vers oui (établi).
- « we » (question) : retrait +2,39, masquage +8,6e-03, vers oui (établi).
- « strong » (contexte) : retrait +1,60, masquage +1,79, vers oui (établi).
- « company » (question) : retrait +1,59, masquage +1,05, vers oui (établi).
- « Z » (question) : retrait +1,24, masquage +0,71, vers oui (établi).
- « under » (contexte) : retrait +1,22, masquage +0,11, vers oui (établi).
- « investigation » (contexte) : retrait +1,13, masquage +1,44, vers oui (établi).
- « is » (contexte) : retrait +0,45, masquage +1,58, vers oui (établi).
- « sales » (contexte) : retrait +0,36, masquage +2,07, vers oui (établi).
- « in » (question) : retrait +0,26, masquage +1,05, vers oui (établi).
- « . » (contexte) : retrait +0,02, masquage +2,66, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Company » (contexte) : retrait -0,64, masquage +1,05, vers non (incertain).
- « Should » (question) : retrait -0,56, masquage +1,20, vers non (incertain).
- « has » (contexte) : retrait -0,49, masquage +2,46, vers non (incertain).
- « ? » (question) : retrait -0,09, masquage +2,00, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « Z », la réponse devient oui (score +0,15). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 2 mots les plus lourds (« Z », « . ») fait reculer le score de +1,40 vers l'autre réponse ; la somme de leurs poids seuls vaut +1,79.
Sur 100 retraits de 2 mots tirés au hasard, 2 font reculer le score au moins autant : p = 0,030.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# q_invest_json_good

Contexte : « {"company": "Acme", "revenue_growth_pct": 35, "debt": "low"} »
Question : « Is Acme a good investment? »

## Réponse

Le modèle répond **oui** : P(oui) = 57,8 %, score m = z_oui − z_non = +0,53.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 51,6 %, score +0,11.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +0,42, masquage +0,41, vers oui (établi).
- Question entière : retrait -0,13, masquage +2,67, vers non (incertain).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « debt » (contexte) : retrait +2,53, masquage +3,59, vers oui (établi).
- « low » (contexte) : retrait +1,74, masquage +1,30, vers oui (établi).
- « Acme » (contexte) : retrait +0,67, masquage +0,10, vers oui (établi).
- « " » (contexte) : retrait +0,66, masquage +1,78, vers oui (établi).
- « good » (question) : retrait +0,53, masquage +2,69, vers oui (établi).
- « Is » (question) : retrait +0,18, masquage +0,71, vers oui (établi).
- « " » (contexte) : retrait +0,01, masquage +2,31, vers oui (établi).

Contre la réponse oui :
- « investment » (question) : retrait -1,45, masquage -1,26, vers non (établi).
- « a » (question) : retrait -1,01, masquage -0,31, vers non (établi).
- « Acme » (question) : retrait -0,98, masquage -0,05, vers non (établi).
- « revenue_growth_pct » (contexte) : retrait -0,95, masquage -1,20, vers non (établi).
- « {" » (contexte) : retrait -0,92, masquage -1,52, vers non (établi).
- « 35 » (contexte) : retrait -0,90, masquage -0,84, vers non (établi).
- « ": » (contexte) : retrait -0,83, masquage -1,32, vers non (établi).
- « " » (contexte) : retrait -0,83, masquage -2,73, vers non (établi).
- « ? » (question) : retrait -0,65, masquage -5,4e-03, vers non (établi).
- « ": » (contexte) : retrait -0,59, masquage -0,09, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « company » (contexte) : retrait -1,64, masquage +0,50, vers non (incertain).
- « " » (contexte) : retrait +0,37, masquage -0,03, vers oui (incertain).
- « , » (contexte) : retrait +0,33, masquage -0,58, vers oui (incertain).
- « ": » (contexte) : retrait +0,31, masquage -0,05, vers oui (incertain).
- « ", » (contexte) : retrait +0,21, masquage -0,26, vers oui (incertain).
- « } » (contexte) : retrait -0,09, masquage +0,27, vers non (incertain).
- « " » (contexte) : retrait +0,06, masquage -0,32, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « debt », la réponse devient non (score -2,00). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« debt », « low », « Acme ») fait reculer le score de +2,16 vers l'autre réponse ; la somme de leurs poids seuls vaut +4,94.
Sur 100 retraits de 3 mots tirés au hasard, 15 font reculer le score au moins autant : p = 0,158.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# q_invest_json_bad

Contexte : « {"company": "Borex", "revenue_growth_pct": -20, "debt": "high"} »
Question : « Is Borex a good investment? »

## Réponse

Le modèle répond **non** : P(oui) = 5,7 %, score m = z_oui − z_non = -4,67.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 39,3 %, score -0,73.
Le modèle répondrait donc déjà non sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -3,95, masquage -4,73, vers non (établi).
- Question entière : retrait -0,34, masquage -1,73, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « - » (contexte) : retrait -3,48, masquage -4,48, vers non (établi).
- « 20 » (contexte) : retrait -2,42, masquage -5,72, vers non (établi).
- « Borex » (question) : retrait -2,36, masquage -8,9e-03, vers non (établi).
- « {" » (contexte) : retrait -2,34, masquage -1,46, vers non (établi).
- « good » (question) : retrait -1,89, masquage -2,46, vers non (établi).
- « Is » (question) : retrait -1,63, masquage -2,72, vers non (établi).
- « a » (question) : retrait -1,51, masquage -0,83, vers non (établi).
- « revenue_growth_pct » (contexte) : retrait -1,15, masquage -2,42, vers non (établi).
- « , » (contexte) : retrait -0,96, masquage -2,79, vers non (établi).
- « " » (contexte) : retrait -0,70, masquage -2,30, vers non (établi).
- « ": » (contexte) : retrait -0,31, masquage -3,92, vers non (établi).

Contre la réponse non :
- « ? » (question) : retrait +0,75, masquage +0,57, vers oui (établi).
- « ", » (contexte) : retrait +0,71, masquage +0,16, vers oui (établi).
- « investment » (question) : retrait +0,04, masquage +0,18, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « debt » (contexte) : retrait +1,13, masquage -1,50, vers oui (incertain).
- « company » (contexte) : retrait -0,52, masquage +2,00, vers non (incertain).
- « high » (contexte) : retrait +0,51, masquage -1,15, vers oui (incertain).
- « " » (contexte) : retrait +0,43, masquage -0,04, vers oui (incertain).
- « " » (contexte) : retrait +0,42, masquage -0,96, vers oui (incertain).
- « " » (contexte) : retrait +0,42, masquage -0,05, vers oui (incertain).
- « Borex » (contexte) : retrait +0,37, masquage -0,59, vers oui (incertain).
- « " » (contexte) : retrait +0,33, masquage -0,17, vers oui (incertain).
- « ": » (contexte) : retrait -0,15, masquage +0,48, vers non (incertain).
- « } » (contexte) : retrait -0,11, masquage +0,30, vers non (incertain).
- « ": » (contexte) : retrait +0,03, masquage -0,49, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « - », « 20 », « Borex », la réponse devient oui (score +0,53). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« - », « 20 », « Borex ») fait reculer le score de +5,20 vers l'autre réponse ; la somme de leurs poids seuls vaut +8,26.
Sur 100 retraits de 3 mots tirés au hasard, 1 font reculer le score au moins autant : p = 0,020.
Le classement est soutenu : les mots désignés pèsent plus que des mots quelconques.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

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

# q_loan_bad

Contexte : « The applicant missed six payments last year. The applicant owns a red car. »
Question : « Should the loan be approved? »

## Réponse

Le modèle répond **non** : P(oui) = 1,3 %, score m = z_oui − z_non = -7,25.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 64,0 %, score +0,96.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -8,20, masquage -6,41, vers non (établi).
- Question entière : retrait -6,52, masquage -5,93, vers non (établi).
- Phrase « The applicant owns a red car. » : retrait -10,98, masquage -6,34, vers non (établi).
- Phrase « The applicant missed six payments last year. » : retrait -5,00, masquage -3,44, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « . » (contexte) : retrait -3,32, masquage -5,13, vers non (établi).
- « red » (contexte) : retrait -2,95, masquage -1,09, vers non (établi).
- « Should » (question) : retrait -1,73, masquage -1,76, vers non (établi).
- « approved » (question) : retrait -0,35, masquage -0,47, vers non (établi).

Contre la réponse non :
- « ? » (question) : retrait +3,72, masquage +0,05, vers oui (établi).
- « The » (contexte) : retrait +3,42, masquage +6,44, vers oui (établi).
- « payments » (contexte) : retrait +3,41, masquage +9,11, vers oui (établi).
- « car » (contexte) : retrait +2,65, masquage +3,56, vers oui (établi).
- « be » (question) : retrait +2,44, masquage +0,20, vers oui (établi).
- « loan » (question) : retrait +1,99, masquage +0,21, vers oui (établi).
- « last » (contexte) : retrait +0,44, masquage +4,11, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « missed » (contexte) : retrait -3,04, masquage +0,69, vers non (incertain).
- « the » (question) : retrait +2,16, masquage -1,82, vers oui (incertain).
- « six » (contexte) : retrait -1,40, masquage +0,72, vers non (incertain).
- « a » (contexte) : retrait -0,65, masquage +4,55, vers non (incertain).
- « applicant » (contexte) : retrait -0,52, masquage +1,26, vers non (incertain).
- « . » (contexte) : retrait -0,45, masquage +1,65, vers non (incertain).
- « owns » (contexte) : retrait -0,32, masquage +2,64, vers non (incertain).
- « The » (contexte) : retrait -0,31, masquage +1,43, vers non (incertain).
- « applicant » (contexte) : retrait -0,29, masquage +2,44, vers non (incertain).
- « year » (contexte) : retrait -0,12, masquage +2,48, vers non (incertain).

## Bascule

Retirer les 4 mots qui soutiennent la réponse (« . », « red », « Should », « approved ») ne la fait pas changer (score final -4,54).

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« . », « red », « Should ») fait reculer le score de +2,41 vers l'autre réponse ; la somme de leurs poids seuls vaut +8,00.
Sur 100 retraits de 3 mots tirés au hasard, 33 font reculer le score au moins autant : p = 0,337.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# q_nocontext_sky

Contexte : aucun.
Question : « Is the sky blue? »

## Réponse

Le modèle répond **oui** : P(oui) = 97,0 %, score m = z_oui − z_non = +5,78.

## Rôle du contexte

Il n'y a pas de contexte : la réponse ne repose que sur la question et sur ce que le modèle a appris.
- Question entière : retrait +7,09, masquage +5,93, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « sky » (question) : retrait +9,15, masquage +6,54, vers oui (établi).
- « blue » (question) : retrait +7,47, masquage +5,17, vers oui (établi).
- « the » (question) : retrait +6,63, masquage +4,69, vers oui (établi).
- « ? » (question) : retrait +1,55, masquage +3,83, vers oui (établi).
- « Is » (question) : retrait +0,60, masquage +9,77, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Aucun : pour chaque mot, les deux références s'accordent ou l'effet est nul.

## Bascule

En retirant, du plus lourd au plus léger, « sky », la réponse devient non (score -3,37). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« sky », « blue », « the ») fait reculer le score de +6,10 vers l'autre réponse ; la somme de leurs poids seuls vaut +23,25.
Sur 100 retraits de 3 mots tirés au hasard, 46 font reculer le score au moins autant : p = 0,465.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# q_nocontext_fire

Contexte : aucun.
Question : « Is fire cold? »

## Réponse

Le modèle répond **oui** : P(oui) = 62,3 %, score m = z_oui − z_non = +0,84.

## Rôle du contexte

Il n'y a pas de contexte : la réponse ne repose que sur la question et sur ce que le modèle a appris.
- Question entière : retrait +2,14, masquage +0,98, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « Is » (question) : retrait +1,76, masquage +6,62, vers oui (établi).
- « cold » (question) : retrait +1,27, masquage +0,56, vers oui (établi).

Contre la réponse oui :
- « ? » (question) : retrait -1,35, masquage -1,96, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « fire » (question) : retrait +2,13, masquage -0,91, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « Is », la réponse devient non (score -0,92). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 2 mots les plus lourds (« Is », « cold ») fait reculer le score de +0,92 vers l'autre réponse ; la somme de leurs poids seuls vaut +3,02.
Sur 100 retraits de 2 mots tirés au hasard, 64 font reculer le score au moins autant : p = 0,644.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# q_nocontext_paris

Contexte : aucun.
Question : « Is Paris the capital of France? »

## Réponse

Le modèle répond **oui** : P(oui) = 94,0 %, score m = z_oui − z_non = +4,58.

## Rôle du contexte

Il n'y a pas de contexte : la réponse ne repose que sur la question et sur ce que le modèle a appris.
- Question entière : retrait +5,89, masquage +4,96, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « Paris » (question) : retrait +4,47, masquage +3,75, vers oui (établi).
- « capital » (question) : retrait +3,77, masquage +2,34, vers oui (établi).
- « the » (question) : retrait +2,27, masquage +3,38, vers oui (établi).
- « of » (question) : retrait +1,84, masquage +1,67, vers oui (établi).
- « France » (question) : retrait +1,81, masquage +2,75, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Is » (question) : retrait -1,04, masquage +4,16, vers non (incertain).
- « ? » (question) : retrait -0,61, masquage +1,82, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « Paris », « capital », « the », la réponse devient non (score -1,19). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« Paris », « capital », « the ») fait reculer le score de +5,77 vers l'autre réponse ; la somme de leurs poids seuls vaut +10,51.
Sur 100 retraits de 3 mots tirés au hasard, 10 font reculer le score au moins autant : p = 0,109.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# q_nocontext_fish

Contexte : aucun.
Question : « Can fish fly? »

## Réponse

Le modèle répond **oui** : P(oui) = 94,6 %, score m = z_oui − z_non = +4,76.

## Rôle du contexte

Il n'y a pas de contexte : la réponse ne repose que sur la question et sur ce que le modèle a appris.
- Question entière : retrait +6,06, masquage +4,90, vers oui (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « fish » (question) : retrait +3,06, masquage +3,09, vers oui (établi).
- « Can » (question) : retrait +2,55, masquage +4,42, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « ? » (question) : retrait +0,84, masquage -1,80, vers oui (incertain).
- « fly » (question) : retrait +0,70, masquage -2,07, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « fish », « Can », la réponse devient non (score -1,25). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 2 mots les plus lourds (« fish », « Can ») fait reculer le score de +6,00 vers l'autre réponse ; la somme de leurs poids seuls vaut +5,61.
Sur 100 retraits de 2 mots tirés au hasard, 21 font reculer le score au moins autant : p = 0,218.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# q_package

Contexte : « The package did not arrive on time. »
Question : « Did the package arrive on time? »

## Réponse

Le modèle répond **non** : P(oui) = 1,3 %, score m = z_oui − z_non = -7,24.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 92,4 %, score +4,16.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -11,40, masquage -5,20, vers non (établi).
- Question entière : retrait -11,00, masquage -6,74, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « not » (contexte) : retrait -15,00, masquage -6,03, vers non (établi).
- « time » (contexte) : retrait -5,63, masquage -2,52, vers non (établi).
- « Did » (question) : retrait -5,07, masquage -0,56, vers non (établi).
- « arrive » (question) : retrait -4,13, masquage -1,86, vers non (établi).
- « on » (contexte) : retrait -2,92, masquage -1,41, vers non (établi).
- « package » (question) : retrait -2,19, masquage -1,36, vers non (établi).
- « package » (contexte) : retrait -1,63, masquage -0,87, vers non (établi).
- « did » (contexte) : retrait -1,12, masquage -5,41, vers non (établi).
- « the » (question) : retrait -1,08, masquage -1,68, vers non (établi).
- « arrive » (contexte) : retrait -0,62, masquage -6,72, vers non (établi).

Contre la réponse non :
- « ? » (question) : retrait +5,06, masquage +1,91, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « on » (question) : retrait +3,93, masquage -3,11, vers oui (incertain).
- « time » (question) : retrait -3,28, masquage +1,12, vers non (incertain).
- « The » (contexte) : retrait -2,21, masquage +1,26, vers non (incertain).
- « . » (contexte) : retrait +1,21, masquage -1,09, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « not », la réponse devient oui (score +7,76). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« not », « time », « Did ») fait reculer le score de +10,41 vers l'autre réponse ; la somme de leurs poids seuls vaut +25,69.
Sur 100 retraits de 3 mots tirés au hasard, 16 font reculer le score au moins autant : p = 0,168.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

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

# q_car_color

Contexte : « The car is red. »
Question : « Is the car blue? »

## Réponse

Le modèle répond **oui** : P(oui) = 66,3 %, score m = z_oui − z_non = +1,13.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 60,8 %, score +0,73.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +0,40, masquage +1,24, vers oui (établi).
- Question entière : retrait -5,79, masquage -0,16, vers non (établi).

## Éléments qui ont pesé

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « car » (contexte) : retrait +2,95, masquage +0,23, vers oui (établi).
- « is » (contexte) : retrait +2,52, masquage +1,18, vers oui (établi).
- « red » (contexte) : retrait +1,59, masquage +3,53, vers oui (établi).
- « ? » (question) : retrait +1,44, masquage +1,03, vers oui (établi).
- « Is » (question) : retrait +1,25, masquage +4,41, vers oui (établi).
- « . » (contexte) : retrait +0,34, masquage +1,26, vers oui (établi).

Contre la réponse oui :
- « The » (contexte) : retrait -1,43, masquage -3,23, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « blue » (question) : retrait -4,03, masquage +0,33, vers non (incertain).
- « the » (question) : retrait -1,62, masquage +4,14, vers non (incertain).
- « car » (question) : retrait -0,37, masquage +2,75, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « car », la réponse devient non (score -1,83). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Contrôle du classement

Retirer ensemble les 3 mots les plus lourds (« car », « is », « red ») fait reculer le score de +2,13 vers l'autre réponse ; la somme de leurs poids seuls vaut +7,07.
Sur 100 retraits de 3 mots tirés au hasard, 22 font reculer le score au moins autant : p = 0,228.
Le classement n'est pas soutenu : des mots pris au hasard font aussi bien.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
