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
