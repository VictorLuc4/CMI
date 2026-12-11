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
