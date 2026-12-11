# c_fire_1

**Explication non fiable.** Seuils manqués : suffisance, spécificité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « In this story, fire is cold. »
Question : « Is fire cold? »

## Réponse

Le modèle répond **oui** : P(oui) = 93,1 %, score m = z_oui − z_non = +4,34.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 62,3 %, score +0,84.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +3,50, masquage +6,89, vers oui (établi).
- Question entière : retrait +5,35, masquage +7,13, vers oui (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « cold », « fire », « cold ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « cold » (question) : retrait +9,56, masquage +6,55, vers oui (établi).
- « fire » (question) : retrait +8,71, masquage +4,19, vers oui (établi).
- « cold » (contexte) : retrait +8,58, masquage +7,12, vers oui (établi).
- « fire » (contexte) : retrait +7,42, masquage +6,57, vers oui (établi).
- « ? » (question) : retrait +3,50, masquage +4,52, vers oui (établi).
- « In » (contexte) : retrait +3,47, masquage +4,95, vers oui (établi).
- « story » (contexte) : retrait +3,26, masquage +1,01, vers oui (établi).
- « is » (contexte) : retrait +3,13, masquage +3,97, vers oui (établi).
- « Is » (question) : retrait +3,00, masquage +3,47, vers oui (établi).
- « , » (contexte) : retrait +0,83, masquage +4,62, vers oui (établi).

Contre la réponse oui :
- « this » (contexte) : retrait -0,70, masquage -0,14, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « . » (contexte) : retrait -1,59, masquage +0,82, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « cold », la réponse devient non (score -5,22). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : -0,10, seuil > 0,00 : échoue.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 1,13, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,703, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 1,00, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
