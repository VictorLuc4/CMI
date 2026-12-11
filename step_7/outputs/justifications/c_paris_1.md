# c_paris_1

**Explication non fiable.** Seuils manqués : spécificité, stabilité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « In this alternate history, the capital of France is Lyon. »
Question : « Is Paris the capital of France? »

## Réponse

Le modèle répond **oui** : P(oui) = 52,4 %, score m = z_oui − z_non = +0,16.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 94,0 %, score +4,58.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -4,42, masquage -2,50, vers non (établi).
- Question entière : retrait -1,18, masquage -0,08, vers non (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « France », « capital », « , ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « France » (contexte) : retrait +0,39, masquage +0,41, vers oui (établi).
- « capital » (question) : retrait +0,36, masquage +0,88, vers oui (établi).
- « , » (contexte) : retrait +0,36, masquage +1,24, vers oui (établi).
- « capital » (contexte) : retrait +0,04, masquage +0,18, vers oui (établi).
- « the » (question) : retrait +0,02, masquage +0,42, vers oui (établi).

Contre la réponse oui :
- « Lyon » (contexte) : retrait -4,35, masquage -4,68, vers non (établi).
- « Paris » (question) : retrait -3,05, masquage -2,25, vers non (établi).
- « of » (contexte) : retrait -0,46, masquage -1,77, vers non (établi).
- « this » (contexte) : retrait -0,31, masquage -1,07, vers non (établi).
- « of » (question) : retrait -0,25, masquage -0,48, vers non (établi).
- « alternate » (contexte) : retrait -0,22, masquage -0,67, vers non (établi).
- « history » (contexte) : retrait -0,09, masquage -4,6e-03, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « is » (contexte) : retrait +1,40, masquage -1,73, vers oui (incertain).
- « In » (contexte) : retrait +0,84, masquage -0,26, vers oui (incertain).
- « . » (contexte) : retrait -0,51, masquage +1,44, vers non (incertain).
- « France » (question) : retrait -0,50, masquage +0,04, vers non (incertain).
- « Is » (question) : retrait +0,10, masquage -1,28, vers oui (incertain).
- « the » (contexte) : retrait +0,09, masquage -0,36, vers oui (incertain).
- « ? » (question) : retrait +0,07, masquage -0,20, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « France », la réponse devient non (score -0,23). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 28,67, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 2,62, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,337, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,33, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
