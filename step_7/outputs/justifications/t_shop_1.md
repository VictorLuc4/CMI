# t_shop_1

**Explication non fiable.** Seuils manqués : suffisance, spécificité, stabilité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « The shop is closed today. »
Question : « Is the shop open today? »

## Réponse

Le modèle répond **non** : P(oui) = 1,7 %, score m = z_oui − z_non = -6,80.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 93,0 %, score +4,31.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -11,12, masquage -8,65, vers non (établi).
- Question entière : retrait -9,82, masquage -8,04, vers non (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « closed », « open », « shop ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « closed » (contexte) : retrait -12,47, masquage -11,67, vers non (établi).
- « open » (question) : retrait -9,27, masquage -6,93, vers non (établi).
- « shop » (contexte) : retrait -2,83, masquage -2,48, vers non (établi).
- « today » (contexte) : retrait -2,61, masquage -0,06, vers non (établi).
- « shop » (question) : retrait -2,60, masquage -4,43, vers non (établi).
- « The » (contexte) : retrait -2,53, masquage -3,92, vers non (établi).
- « Is » (question) : retrait -2,42, masquage -0,46, vers non (établi).
- « . » (contexte) : retrait -1,96, masquage -4,36, vers non (établi).
- « today » (question) : retrait -1,54, masquage -0,25, vers non (établi).
- « is » (contexte) : retrait -0,22, masquage -9,19, vers non (établi).

Contre la réponse non :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « ? » (question) : retrait +3,39, masquage -0,89, vers oui (incertain).
- « the » (question) : retrait +0,73, masquage -2,38, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « closed », la réponse devient oui (score +5,67). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : -0,22, seuil > 0,00 : échoue.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 1,14, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,347, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,25, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
