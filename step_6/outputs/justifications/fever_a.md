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
