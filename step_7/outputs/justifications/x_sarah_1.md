# x_sarah_1

**Explication non fiable.** Seuils manqués : spécificité, stabilité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « Sarah is a vegetarian. Her brother eats meat every day. »
Question : « Does Sarah eat meat? »

## Réponse

Le modèle répond **oui** : P(oui) = 88,8 %, score m = z_oui − z_non = +3,46.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 35,7 %, score -0,98.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait +4,44, masquage +0,29, vers oui (établi).
- Question entière : retrait +4,69, masquage +5,75, vers oui (établi).
- Phrase « Sarah is a vegetarian. » : retrait +2,31, masquage +2,91, vers oui (établi).
- Phrase « Her brother eats meat every day. » : retrait +1,44, masquage -0,08, vers oui (incertain).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « Does », « every », « day ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « Does » (question) : retrait +2,44, masquage +4,53, vers oui (établi).
- « every » (contexte) : retrait +1,65, masquage +0,78, vers oui (établi).
- « day » (contexte) : retrait +1,44, masquage +0,08, vers oui (établi).
- « . » (contexte) : retrait +1,13, masquage +3,33, vers oui (établi).
- « Sarah » (contexte) : retrait +0,79, masquage +0,08, vers oui (établi).
- « eat » (question) : retrait +0,76, masquage +1,86, vers oui (établi).

Contre la réponse oui :
- « brother » (contexte) : retrait -3,41, masquage -3,06, vers non (établi).
- « Her » (contexte) : retrait -1,79, masquage -0,42, vers non (établi).
- « eats » (contexte) : retrait -1,45, masquage -0,95, vers non (établi).
- « vegetarian » (contexte) : retrait -1,35, masquage -3,36, vers non (établi).
- « ? » (question) : retrait -0,28, masquage -0,04, vers non (établi).
- « a » (contexte) : retrait -0,18, masquage -0,09, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « meat » (contexte) : retrait +3,61, masquage -0,05, vers oui (incertain).
- « meat » (question) : retrait +2,31, masquage -1,00, vers oui (incertain).
- « Sarah » (question) : retrait -2,01, masquage +2,75, vers non (incertain).
- « . » (contexte) : retrait +1,36, masquage -0,97, vers oui (incertain).
- « is » (contexte) : retrait +0,75, masquage -1,22, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « Does », « every », la réponse devient non (score -0,79). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 0,02, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 0,92, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,356, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,00, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
