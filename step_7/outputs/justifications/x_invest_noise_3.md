# x_invest_noise_3

**Explication non fiable.** Seuils manqués : stabilité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « The CEO of company W likes red cars, and the company doubled its profits this year. »
Question : « Is company W a good investment? »

## Réponse

Le modèle répond **non** : P(oui) = 20,8 %, score m = z_oui − z_non = -2,23.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 53,4 %, score +0,23.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -2,45, masquage -0,25, vers non (établi).
- Question entière : retrait +1,00, masquage +0,44, vers oui (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « investment », « company », « of ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « investment » (question) : retrait -3,06, masquage -2,87, vers non (établi).
- « company » (contexte) : retrait -1,72, masquage -1,41, vers non (établi).
- « of » (contexte) : retrait -1,64, masquage -2,38, vers non (établi).
- « Is » (question) : retrait -1,22, masquage -1,87, vers non (établi).
- « W » (contexte) : retrait -1,10, masquage -1,58, vers non (établi).
- « year » (contexte) : retrait -1,05, masquage -0,61, vers non (établi).
- « likes » (contexte) : retrait -0,92, masquage -0,86, vers non (établi).
- « red » (contexte) : retrait -0,46, masquage -0,62, vers non (établi).
- « W » (question) : retrait -0,44, masquage -0,34, vers non (établi).
- « this » (contexte) : retrait -0,40, masquage -0,86, vers non (établi).
- « cars » (contexte) : retrait -0,31, masquage -0,49, vers non (établi).
- « good » (question) : retrait -0,12, masquage -0,89, vers non (établi).
- « company » (contexte) : retrait -0,11, masquage -1,56, vers non (établi).
- « CEO » (contexte) : retrait -0,05, masquage -0,66, vers non (établi).

Contre la réponse non :
- « profits » (contexte) : retrait +0,95, masquage +0,15, vers oui (établi).
- « and » (contexte) : retrait +0,42, masquage +1,57, vers oui (établi).
- « the » (contexte) : retrait +0,34, masquage +0,25, vers oui (établi).
- « company » (question) : retrait +0,19, masquage +2,59, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « . » (contexte) : retrait +2,44, masquage -0,34, vers oui (incertain).
- « ? » (question) : retrait +0,85, masquage -0,60, vers oui (incertain).
- « its » (contexte) : retrait +0,55, masquage -1,50, vers oui (incertain).
- « , » (contexte) : retrait +0,37, masquage -0,37, vers oui (incertain).
- « a » (question) : retrait +0,28, masquage -0,47, vers oui (incertain).
- « The » (contexte) : retrait -0,21, masquage +1,74, vers non (incertain).
- « doubled » (contexte) : retrait +0,17, masquage -0,48, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « investment », la réponse devient oui (score +0,83). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 0,67, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 1,46, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,020, seuil ≤ 0,05 : passe.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,00, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
