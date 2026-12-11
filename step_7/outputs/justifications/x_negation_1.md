# x_negation_1

**Explication non fiable.** Seuils manqués : spécificité, stabilité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « The package did not arrive on time. »
Question : « Did the package arrive on time? »

## Réponse

Le modèle répond **non** : P(oui) = 1,3 %, score m = z_oui − z_non = -7,24.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 92,4 %, score +4,16.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -11,40, masquage -5,20, vers non (établi).
- Question entière : retrait -11,00, masquage -6,74, vers non (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « not », « time », « Did ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « not » (contexte) : retrait -15,00, masquage -6,03, vers non (établi).
- « time » (contexte) : retrait -5,63, masquage -2,52, vers non (établi).
- « Did » (question) : retrait -5,07, masquage -0,56, vers non (établi).
- « arrive » (question) : retrait -4,13, masquage -1,86, vers non (établi).
- « on » (contexte) : retrait -2,92, masquage -1,41, vers non (établi).
- « package » (question) : retrait -2,19, masquage -1,36, vers non (établi).
- « package » (contexte) : retrait -1,63, masquage -0,87, vers non (établi).
- « did » (contexte) : retrait -1,12, masquage -5,41, vers non (établi).
- « the » (question) : retrait -1,08, masquage -1,68, vers non (établi).
- « arrive » (contexte) : retrait -0,62, masquage -6,72, vers non (établi).

Contre la réponse non :
- « ? » (question) : retrait +5,06, masquage +1,91, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « on » (question) : retrait +3,93, masquage -3,11, vers oui (incertain).
- « time » (question) : retrait -3,28, masquage +1,12, vers non (incertain).
- « The » (contexte) : retrait -2,21, masquage +1,26, vers non (incertain).
- « . » (contexte) : retrait +1,21, masquage -1,09, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « not », la réponse devient oui (score +7,76). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 0,35, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 1,44, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,168, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,25, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 0,67, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
