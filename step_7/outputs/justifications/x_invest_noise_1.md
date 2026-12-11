# x_invest_noise_1

**Explication non fiable.** Seuils manqués : stabilité, prédiction. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « Company W doubled its profits this year. The CEO likes red cars. »
Question : « Should we invest in company W? »

## Réponse

Le modèle répond **non** : P(oui) = 24,8 %, score m = z_oui − z_non = -1,85.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 48,2 %, score -0,12.
Le modèle répondrait donc déjà non sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -1,73, masquage -2,25, vers non (établi).
- Question entière : retrait -3,35, masquage -0,18, vers non (établi).
- Phrase « The CEO likes red cars. » : retrait -6,18, masquage -5,47, vers non (établi).
- Phrase « Company W doubled its profits this year. » : retrait -0,16, masquage -0,18, vers non (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « this », « its », « W ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « this » (contexte) : retrait -1,05, masquage -0,91, vers non (établi).
- « its » (contexte) : retrait -1,01, masquage -1,67, vers non (établi).
- « W » (question) : retrait -0,93, masquage -0,92, vers non (établi).
- « ? » (question) : retrait -0,85, masquage -0,90, vers non (établi).
- « doubled » (contexte) : retrait -0,71, masquage -1,95, vers non (établi).
- « The » (contexte) : retrait -0,48, masquage -0,35, vers non (établi).
- « year » (contexte) : retrait -0,47, masquage -0,63, vers non (établi).
- « cars » (contexte) : retrait -0,23, masquage -0,63, vers non (établi).
- « Should » (question) : retrait -0,14, masquage -1,07, vers non (établi).
- « . » (contexte) : retrait -0,05, masquage -1,06, vers non (établi).

Contre la réponse non :
- « invest » (question) : retrait +1,55, masquage +1,11, vers oui (établi).
- « company » (question) : retrait +0,73, masquage +2,25, vers oui (établi).
- « profits » (contexte) : retrait +0,59, masquage +0,15, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « likes » (contexte) : retrait +1,78, masquage -0,44, vers oui (incertain).
- « W » (contexte) : retrait +1,41, masquage -1,58, vers oui (incertain).
- « Company » (contexte) : retrait -0,44, masquage +1,88, vers non (incertain).
- « CEO » (contexte) : retrait +0,29, masquage -0,89, vers oui (incertain).
- « we » (question) : retrait +0,24, masquage -0,66, vers oui (incertain).
- « in » (question) : retrait +0,05, masquage -0,72, vers oui (incertain).
- « . » (contexte) : retrait +0,04, masquage -1,73, vers oui (incertain).
- « red » (contexte) : retrait +7,2e-04, masquage -0,66, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « this », « its », « W », la réponse devient oui (score +0,51). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 0,09, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 1,28, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,030, seuil ≤ 0,05 : passe.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,00, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 0,33, seuil ≥ 0,67 : échoue.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
