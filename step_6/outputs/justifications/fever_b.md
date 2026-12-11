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
