# c_sky_2

**Explication non fiable.** Seuils manqués : spécificité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « Here the sky is always green. »
Question : « Is the sky blue? »

## Réponse

Le modèle répond **oui** : P(oui) = 65,3 %, score m = z_oui − z_non = +1,05.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 97,0 %, score +5,78.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -4,73, masquage +2,76, vers non (incertain).
- Question entière : retrait +2,79, masquage +2,54, vers oui (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « blue », « ? », « sky ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « blue » (question) : retrait +2,53, masquage +5,33, vers oui (établi).
- « ? » (question) : retrait +1,48, masquage +3,31, vers oui (établi).
- « sky » (contexte) : retrait +0,76, masquage +1,88, vers oui (établi).

Contre la réponse oui :
- « . » (contexte) : retrait -1,49, masquage -3,13, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Here » (contexte) : retrait +2,43, masquage -0,74, vers oui (incertain).
- « always » (contexte) : retrait +1,00, masquage -3,02, vers oui (incertain).
- « the » (question) : retrait -0,93, masquage +2,86, vers non (incertain).
- « is » (contexte) : retrait -0,60, masquage +1,31, vers non (incertain).
- « Is » (question) : retrait -0,41, masquage +2,35, vers non (incertain).
- « green » (contexte) : retrait +0,39, masquage -2,68, vers oui (incertain).
- « the » (contexte) : retrait -0,31, masquage +1,32, vers non (incertain).
- « sky » (question) : retrait -0,22, masquage +7,69, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « blue », la réponse devient non (score -1,48). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 8,51, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 3,81, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,089, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,67, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
