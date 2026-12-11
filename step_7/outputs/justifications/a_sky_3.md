# a_sky_3

**Explication non fiable.** Seuils manqués : spécificité, prédiction. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « Later, the sky could be blue. »
Question : « Is the sky blue at the moment? »

## Réponse

Le modèle répond **oui** : P(oui) = 60,3 %, score m = z_oui − z_non = +0,70.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 97,8 %, score +6,32.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -5,62, masquage +1,51, vers non (incertain).
- Question entière : retrait -3,05, masquage +2,28, vers non (incertain).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « moment », « blue ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « moment » (question) : retrait +0,61, masquage +0,23, vers oui (établi).
- « blue » (question) : retrait +0,17, masquage +1,93, vers oui (établi).

Contre la réponse oui :
- « Later » (contexte) : retrait -4,72, masquage -7,02, vers non (établi).
- « the » (question) : retrait -2,78, masquage -3,32, vers non (établi).
- « could » (contexte) : retrait -2,57, masquage -4,45, vers non (établi).
- « Is » (question) : retrait -2,47, masquage -3,21, vers non (établi).
- « the » (question) : retrait -1,40, masquage -2,87, vers non (établi).
- « . » (contexte) : retrait -1,34, masquage -0,55, vers non (établi).
- « ? » (question) : retrait -1,34, masquage -0,20, vers non (établi).
- « at » (question) : retrait -0,99, masquage -0,51, vers non (établi).
- « sky » (contexte) : retrait -0,81, masquage -0,22, vers non (établi).
- « , » (contexte) : retrait -0,61, masquage -4,77, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « the » (contexte) : retrait +1,76, masquage -2,86, vers oui (incertain).
- « blue » (contexte) : retrait +1,57, masquage -0,72, vers oui (incertain).
- « sky » (question) : retrait +1,40, masquage -1,61, vers oui (incertain).
- « be » (contexte) : retrait +0,57, masquage -0,18, vers oui (incertain).

## Bascule

Retirer les 2 mots qui soutiennent la réponse (« moment », « blue ») ne la fait pas changer (score final +0,29).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 2,27, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 0,59, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,267, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 1,00, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 0,50, seuil ≥ 0,67 : échoue.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
