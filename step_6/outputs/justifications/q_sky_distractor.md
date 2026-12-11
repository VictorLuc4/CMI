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
