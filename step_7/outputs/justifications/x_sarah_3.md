# x_sarah_3

**Explication non fiable.** Seuils manqués : suffisance, spécificité, stabilité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « Sarah's brother eats meat daily, but Sarah is vegetarian. »
Question : « Does Sarah eat meat? »

## Réponse

Le modèle répond **oui** : P(oui) = 79,1 %, score m = z_oui − z_non = +2,22.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 35,7 %, score -0,98.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait +3,20, masquage -0,94, vers oui (incertain).
- Question entière : retrait +3,28, masquage +4,56, vers oui (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « Sarah's », « meat », « eat ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « Sarah's » (contexte) : retrait +7,00, masquage +1,76, vers oui (établi).
- « meat » (question) : retrait +3,38, masquage +2,29, vers oui (établi).
- « eat » (question) : retrait +3,34, masquage +3,16, vers oui (établi).
- « Does » (question) : retrait +2,13, masquage +1,55, vers oui (établi).
- « ? » (question) : retrait +1,06, masquage +1,26, vers oui (établi).

Contre la réponse oui :
- « brother » (contexte) : retrait -1,81, masquage -3,59, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Sarah » (question) : retrait -3,57, masquage +0,25, vers non (incertain).
- « vegetarian » (contexte) : retrait +3,56, masquage -1,20, vers oui (incertain).
- « Sarah » (contexte) : retrait +2,92, masquage -0,61, vers oui (incertain).
- « meat » (contexte) : retrait +2,57, masquage -0,07, vers oui (incertain).
- « . » (contexte) : retrait +2,29, masquage -0,20, vers oui (incertain).
- « but » (contexte) : retrait -1,06, masquage +3,58, vers non (incertain).
- « is » (contexte) : retrait -0,97, masquage +2,30, vers non (incertain).
- « eats » (contexte) : retrait -0,69, masquage +0,04, vers non (incertain).
- « , » (contexte) : retrait +0,56, masquage -2,74, vers oui (incertain).
- « daily » (contexte) : retrait +0,17, masquage -1,16, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « Sarah's », la réponse devient non (score -4,78). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : -1,32, seuil > 0,00 : échoue.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 2,15, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,218, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,00, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
