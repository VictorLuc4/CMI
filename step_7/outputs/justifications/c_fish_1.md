# c_fish_1

**Explication non fiable.** Seuils manqués : spécificité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « In this game, fish can fly. »
Question : « Can fish fly? »

## Réponse

Le modèle répond **oui** : P(oui) = 98,7 %, score m = z_oui − z_non = +7,17.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 94,6 %, score +4,76.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +2,41, masquage +9,31, vers oui (établi).
- Question entière : retrait +3,65, masquage +4,99, vers oui (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « fly », « fish », « fly ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « fly » (contexte) : retrait +9,44, masquage +3,78, vers oui (établi).
- « fish » (contexte) : retrait +7,08, masquage +4,06, vers oui (établi).
- « fly » (question) : retrait +4,92, masquage +1,54, vers oui (établi).
- « fish » (question) : retrait +4,07, masquage +5,22, vers oui (établi).
- « In » (contexte) : retrait +1,98, masquage +1,76, vers oui (établi).
- « can » (contexte) : retrait +1,28, masquage +1,66, vers oui (établi).
- « . » (contexte) : retrait +0,89, masquage +1,26, vers oui (établi).
- « Can » (question) : retrait +0,70, masquage +1,55, vers oui (établi).

Contre la réponse oui :
- « game » (contexte) : retrait -1,36, masquage -1,86, vers non (établi).
- « ? » (question) : retrait -1,08, masquage -0,17, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « , » (contexte) : retrait -1,25, masquage +1,21, vers non (incertain).
- « this » (contexte) : retrait -0,36, masquage +1,49, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « fly », la réponse devient non (score -2,27). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 0,06, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 0,88, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,267, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,75, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
