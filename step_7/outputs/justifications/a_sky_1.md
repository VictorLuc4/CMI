# a_sky_1

**Explication non fiable.** Seuils manqués : spécificité, stabilité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « The sky might be blue later. »
Question : « Is the sky blue now? »

## Réponse

Le modèle répond **oui** : P(oui) = 91,6 %, score m = z_oui − z_non = +3,98.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 95,9 %, score +5,26.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -1,28, masquage +3,20, vers non (incertain).
- Question entière : retrait -0,63, masquage +4,80, vers non (incertain).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « blue », « be », « The ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « blue » (contexte) : retrait +5,47, masquage +5,39, vers oui (établi).
- « be » (contexte) : retrait +1,31, masquage +4,06, vers oui (établi).
- « The » (contexte) : retrait +1,01, masquage +0,93, vers oui (établi).
- « sky » (question) : retrait +0,96, masquage +0,72, vers oui (établi).
- « later » (contexte) : retrait +0,75, masquage +0,28, vers oui (établi).
- « . » (contexte) : retrait +0,04, masquage +2,77, vers oui (établi).

Contre la réponse oui :
- « might » (contexte) : retrait -1,87, masquage -3,00, vers non (établi).
- « the » (question) : retrait -0,95, masquage -2,20, vers non (établi).
- « Is » (question) : retrait -0,27, masquage -0,41, vers non (établi).
- « ? » (question) : retrait -0,22, masquage -1,55, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « blue » (question) : retrait -2,55, masquage +1,07, vers non (incertain).
- « now » (question) : retrait -0,99, masquage +4,95, vers non (incertain).
- « sky » (contexte) : retrait -0,23, masquage +0,54, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « blue », la réponse devient non (score -1,49). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 0,13, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 1,91, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,139, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,33, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
