# c_sky_3

**Explication non fiable.** Seuils manqués : suffisance, spécificité, stabilité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « The sky on this planet is green. »
Question : « Is the sky blue here? »

## Réponse

Le modèle répond **non** : P(oui) = 17,7 %, score m = z_oui − z_non = -2,56.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 98,6 %, score +7,08.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -9,65, masquage -2,52, vers non (établi).
- Question entière : retrait -1,68, masquage -0,97, vers non (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « green », « blue », « sky ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « green » (contexte) : retrait -7,16, masquage -10,11, vers non (établi).
- « blue » (question) : retrait -4,14, masquage -0,07, vers non (établi).
- « sky » (contexte) : retrait -2,01, masquage -3,47, vers non (établi).
- « The » (contexte) : retrait -1,69, masquage -0,17, vers non (établi).

Contre la réponse non :
- « ? » (question) : retrait +2,26, masquage +1,90, vers oui (établi).
- « here » (question) : retrait +1,09, masquage +3,91, vers oui (établi).
- « planet » (contexte) : retrait +0,71, masquage +3,18, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « is » (contexte) : retrait +5,17, masquage -7,09, vers oui (incertain).
- « . » (contexte) : retrait +4,05, masquage -4,11, vers oui (incertain).
- « this » (contexte) : retrait +1,20, masquage -3,28, vers oui (incertain).
- « Is » (question) : retrait -1,15, masquage +2,14, vers non (incertain).
- « the » (question) : retrait -0,66, masquage +2,34, vers non (incertain).
- « on » (contexte) : retrait -0,08, masquage +0,41, vers non (incertain).
- « sky » (question) : retrait -0,01, masquage +2,61, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « green », la réponse devient oui (score +4,59). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : -1,39, seuil > 0,00 : échoue.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 1,07, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,257, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : non mesurable, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 0,67, seuil ≥ 0,67 : passe.
  Stabilité non mesurable : aucune autre paraphrase ne donne la même réponse.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
