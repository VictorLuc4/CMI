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
