# a_stock_2

**Explication non fiable.** Seuils manqués : suffisance, spécificité, stabilité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « {"name": "Nova", "growth_pct": 5, "debt_level": "medium"} »
Question : « Is Nova a good investment? »

## Réponse

Le modèle répond **oui** : P(oui) = 73,0 %, score m = z_oui − z_non = +1,65.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 31,2 %, score -1,32.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait +2,97, masquage +1,87, vers oui (établi).
- Question entière : retrait +1,48, masquage +2,89, vers oui (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « Nova », « growth_pct », « Is ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « Nova » (contexte) : retrait +1,32, masquage +0,84, vers oui (établi).
- « growth_pct » (contexte) : retrait +1,24, masquage +1,47, vers oui (établi).
- « Is » (question) : retrait +1,24, masquage +2,80, vers oui (établi).
- « debt_level » (contexte) : retrait +0,56, masquage +1,52, vers oui (établi).
- « medium » (contexte) : retrait +0,47, masquage +1,60, vers oui (établi).
- « good » (question) : retrait +0,43, masquage +0,62, vers oui (établi).
- « " » (contexte) : retrait +0,13, masquage +2,26, vers oui (établi).
- « ": » (contexte) : retrait +0,09, masquage +0,20, vers oui (établi).
- « , » (contexte) : retrait +0,03, masquage +0,70, vers oui (établi).
- « ": » (contexte) : retrait +0,02, masquage +0,19, vers oui (établi).
- « " » (contexte) : retrait +0,01, masquage +0,29, vers oui (établi).

Contre la réponse oui :
- « investment » (question) : retrait -0,23, masquage -0,25, vers non (établi).
- « " » (contexte) : retrait -0,09, masquage -0,49, vers non (établi).
- « ", » (contexte) : retrait -0,03, masquage -0,19, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « ? » (question) : retrait +1,05, masquage -0,51, vers oui (incertain).
- « Nova » (question) : retrait -0,67, masquage +0,44, vers non (incertain).
- « " » (contexte) : retrait -0,44, masquage +0,28, vers non (incertain).
- « ": » (contexte) : retrait +0,39, masquage -1,07, vers oui (incertain).
- « } » (contexte) : retrait -0,33, masquage +0,98, vers non (incertain).
- « {" » (contexte) : retrait +0,15, masquage -0,81, vers oui (incertain).
- « 5 » (contexte) : retrait -0,10, masquage +1,08, vers non (incertain).
- « a » (question) : retrait -0,06, masquage +2,24, vers non (incertain).
- « name » (contexte) : retrait +0,05, masquage -0,72, vers oui (incertain).
- « " » (contexte) : retrait -0,03, masquage +0,85, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « Nova », « growth_pct », la réponse devient non (score -1,26). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : -0,41, seuil > 0,00 : échoue.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 0,79, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,158, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,00, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 0,67, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
