# a_stock_3

**Explication non fiable.** Seuils manqués : spécificité, stabilité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « {"debt": "medium", "company": "Nova", "revenue_growth_pct": 5} »
Question : « Should we invest in Nova? »

## Réponse

Le modèle répond **oui** : P(oui) = 81,8 %, score m = z_oui − z_non = +2,51.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 7,7 %, score -4,14.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait +6,65, masquage +3,21, vers oui (établi).
- Question entière : retrait +4,20, masquage +5,52, vers oui (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « invest », « 5 », « we ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « invest » (question) : retrait +3,64, masquage +5,08, vers oui (établi).
- « 5 » (contexte) : retrait +1,91, masquage +0,18, vers oui (établi).
- « we » (question) : retrait +1,77, masquage +1,32, vers oui (établi).
- « Nova » (contexte) : retrait +1,75, masquage +1,06, vers oui (établi).
- « Should » (question) : retrait +1,55, masquage +0,97, vers oui (établi).
- « Nova » (question) : retrait +1,29, masquage +1,92, vers oui (établi).
- « ": » (contexte) : retrait +1,13, masquage +1,13, vers oui (établi).
- « {" » (contexte) : retrait +0,76, masquage +1,03, vers oui (établi).
- « revenue_growth_pct » (contexte) : retrait +0,35, masquage +2,95, vers oui (établi).
- « ": » (contexte) : retrait +0,32, masquage +0,52, vers oui (établi).
- « ", » (contexte) : retrait +0,25, masquage +0,49, vers oui (établi).
- « debt » (contexte) : retrait +0,05, masquage +0,65, vers oui (établi).
- « " » (contexte) : retrait +0,03, masquage +0,90, vers oui (établi).
- « ": » (contexte) : retrait +0,03, masquage +0,15, vers oui (établi).
- « in » (question) : retrait +0,02, masquage +2,38, vers oui (établi).

Contre la réponse oui :
- « ", » (contexte) : retrait -1,55, masquage -0,59, vers non (établi).
- « " » (contexte) : retrait -0,41, masquage -0,21, vers non (établi).
- « } » (contexte) : retrait -0,12, masquage -0,07, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « " » (contexte) : retrait +0,90, masquage -0,04, vers oui (incertain).
- « company » (contexte) : retrait +0,82, masquage -2,67, vers oui (incertain).
- « medium » (contexte) : retrait +0,65, masquage -0,35, vers oui (incertain).
- « ? » (question) : retrait -0,04, masquage +5,33, vers non (incertain).
- « " » (contexte) : retrait +0,02, masquage -0,82, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « invest », la réponse devient non (score -1,13). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 0,02, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 1,47, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,228, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,00, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
