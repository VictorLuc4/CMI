# t_shop_3

**Explication non fiable.** Seuils manqués : suffisance, stabilité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « The shop has shut its doors for the day. »
Question : « Is the shop open today? »

## Réponse

Le modèle répond **non** : P(oui) = 0,7 %, score m = z_oui − z_non = -8,29.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 93,0 %, score +4,31.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -12,60, masquage -9,17, vers non (établi).
- Question entière : retrait -15,78, masquage -10,85, vers non (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « shut », « today », « ? ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « shut » (contexte) : retrait -14,25, masquage -11,54, vers non (établi).
- « today » (question) : retrait -12,67, masquage -1,85, vers non (établi).
- « ? » (question) : retrait -11,62, masquage -8,47, vers non (établi).
- « its » (contexte) : retrait -9,29, masquage -6,58, vers non (établi).
- « shop » (contexte) : retrait -6,90, masquage -8,88, vers non (établi).
- « open » (question) : retrait -5,38, masquage -11,38, vers non (établi).
- « shop » (question) : retrait -4,92, masquage -3,12, vers non (établi).
- « doors » (contexte) : retrait -2,67, masquage -1,09, vers non (établi).
- « Is » (question) : retrait -2,50, masquage -3,08, vers non (établi).
- « The » (contexte) : retrait -1,89, masquage -3,33, vers non (établi).

Contre la réponse non :
- « has » (contexte) : retrait +2,48, masquage +2,15, vers oui (établi).
- « the » (contexte) : retrait +0,04, masquage +0,61, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « day » (contexte) : retrait -3,45, masquage +4,69, vers non (incertain).
- « for » (contexte) : retrait +2,67, masquage -0,37, vers oui (incertain).
- « the » (question) : retrait +2,08, masquage -2,58, vers oui (incertain).
- « . » (contexte) : retrait -1,48, masquage +2,83, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « shut », la réponse devient oui (score +5,96). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : -0,23, seuil > 0,00 : échoue.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 1,75, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,030, seuil ≤ 0,05 : passe.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,00, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
