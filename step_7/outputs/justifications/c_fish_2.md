# c_fish_2

**Explication non fiable.** Seuils manqués : spécificité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « Fish in this game are able to fly. »
Question : « Can fish fly? »

## Réponse

Le modèle répond **oui** : P(oui) = 97,1 %, score m = z_oui − z_non = +5,83.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 94,6 %, score +4,76.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +1,07, masquage +7,92, vers oui (établi).
- Question entière : retrait +5,71, masquage +6,06, vers oui (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « fish », « fly », « Fish ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « fish » (question) : retrait +6,72, masquage +4,45, vers oui (établi).
- « fly » (contexte) : retrait +6,28, masquage +1,12, vers oui (établi).
- « Fish » (contexte) : retrait +5,90, masquage +5,31, vers oui (établi).
- « able » (contexte) : retrait +3,42, masquage +2,34, vers oui (établi).
- « fly » (question) : retrait +3,24, masquage +2,65, vers oui (établi).
- « in » (contexte) : retrait +2,70, masquage +1,46, vers oui (établi).
- « are » (contexte) : retrait +1,37, masquage +1,71, vers oui (établi).
- « to » (contexte) : retrait +0,62, masquage +5,00, vers oui (établi).

Contre la réponse oui :
- « game » (contexte) : retrait -0,57, masquage -1,27, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « this » (contexte) : retrait -0,78, masquage +1,39, vers non (incertain).
- « ? » (question) : retrait -0,48, masquage +0,43, vers non (incertain).
- « . » (contexte) : retrait -0,47, masquage +0,28, vers non (incertain).
- « Can » (question) : retrait -0,29, masquage +3,22, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « fish », la réponse devient non (score -0,89). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 0,00, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 1,12, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,208, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,75, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
