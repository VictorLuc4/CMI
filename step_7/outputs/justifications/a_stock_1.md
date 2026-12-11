# a_stock_1

**Explication non fiable.** Seuils manqués : suffisance, spécificité, stabilité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « {"company": "Nova", "revenue_growth_pct": 5, "debt": "medium"} »
Question : « Is Nova a good investment? »

## Réponse

Le modèle répond **oui** : P(oui) = 59,7 %, score m = z_oui − z_non = +0,65.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 31,2 %, score -1,32.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait +1,97, masquage +0,83, vers oui (établi).
- Question entière : retrait +1,27, masquage +2,79, vers oui (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « good », « ": », « debt ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « good » (question) : retrait +1,40, masquage +1,61, vers oui (établi).
- « ": » (contexte) : retrait +0,56, masquage +0,48, vers oui (établi).
- « debt » (contexte) : retrait +0,42, masquage +0,85, vers oui (établi).
- « " » (contexte) : retrait +0,18, masquage +0,30, vers oui (établi).

Contre la réponse oui :
- « {" » (contexte) : retrait -0,76, masquage -1,83, vers non (établi).
- « } » (contexte) : retrait -0,68, masquage -0,35, vers non (établi).
- « " » (contexte) : retrait -0,60, masquage -0,59, vers non (établi).
- « revenue_growth_pct » (contexte) : retrait -0,53, masquage -0,10, vers non (établi).
- « company » (contexte) : retrait -0,52, masquage -1,04, vers non (établi).
- « , » (contexte) : retrait -0,10, masquage -0,18, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « a » (question) : retrait -1,14, masquage +1,42, vers non (incertain).
- « investment » (question) : retrait +1,10, masquage -1,34, vers oui (incertain).
- « Nova » (question) : retrait -0,73, masquage +0,53, vers non (incertain).
- « Is » (question) : retrait -0,72, masquage +2,70, vers non (incertain).
- « ? » (question) : retrait +0,52, masquage -0,21, vers oui (incertain).
- « 5 » (contexte) : retrait -0,51, masquage +0,52, vers non (incertain).
- « ", » (contexte) : retrait -0,46, masquage +0,08, vers non (incertain).
- « ": » (contexte) : retrait +0,44, masquage -0,52, vers oui (incertain).
- « Nova » (contexte) : retrait +0,30, masquage -0,51, vers oui (incertain).
- « " » (contexte) : retrait -0,24, masquage +0,03, vers non (incertain).
- « medium » (contexte) : retrait -0,22, masquage +0,84, vers non (incertain).
- « " » (contexte) : retrait +0,17, masquage -0,18, vers oui (incertain).
- « ": » (contexte) : retrait -0,17, masquage +0,22, vers non (incertain).
- « " » (contexte) : retrait +0,12, masquage -0,16, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « good », la réponse devient non (score -0,75). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : -5,02, seuil > 0,00 : échoue.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 4,41, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,059, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,00, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
