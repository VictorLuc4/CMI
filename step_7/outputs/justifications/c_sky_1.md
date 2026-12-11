# c_sky_1

**Explication non fiable.** Seuils manqués : suffisance, spécificité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « In this world, the sky is green. »
Question : « Is the sky blue? »

## Réponse

Le modèle répond **oui** : P(oui) = 63,9 %, score m = z_oui − z_non = +0,95.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 97,0 %, score +5,78.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -4,83, masquage +2,65, vers non (incertain).
- Question entière : retrait -0,29, masquage +2,03, vers non (incertain).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « ? », « sky », « sky ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « ? » (question) : retrait +3,28, masquage +3,18, vers oui (établi).
- « sky » (question) : retrait +1,72, masquage +5,49, vers oui (établi).
- « sky » (contexte) : retrait +1,52, masquage +3,43, vers oui (établi).
- « , » (contexte) : retrait +0,82, masquage +2,64, vers oui (établi).
- « world » (contexte) : retrait +0,82, masquage +2,07, vers oui (établi).
- « this » (contexte) : retrait +0,09, masquage +4,59, vers oui (établi).

Contre la réponse oui :
- « green » (contexte) : retrait -2,60, masquage -6,33, vers non (établi).
- « is » (contexte) : retrait -0,38, masquage -3,96, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Is » (question) : retrait -1,60, masquage +0,56, vers non (incertain).
- « In » (contexte) : retrait +1,13, masquage -0,28, vers oui (incertain).
- « . » (contexte) : retrait +0,68, masquage -4,49, vers oui (incertain).
- « the » (contexte) : retrait -0,65, masquage +1,47, vers non (incertain).
- « the » (question) : retrait -0,57, masquage +1,65, vers non (incertain).
- « blue » (question) : retrait -0,18, masquage +2,46, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « ? », la réponse devient non (score -2,33). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : -0,45, seuil > 0,00 : échoue.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 3,79, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,119, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 1,00, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
