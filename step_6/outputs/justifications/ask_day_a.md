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
