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
