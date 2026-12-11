# a_meeting_1

**Explication non fiable.** Seuils manqués : nécessité, spécificité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « The meeting may be moved to Friday. »
Question : « Is the meeting on Friday? »

## Réponse

Le modèle répond **oui** : P(oui) = 81,9 %, score m = z_oui − z_non = +2,52.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 96,2 %, score +5,39.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -2,87, masquage -2,65, vers non (établi).
- Question entière : retrait -1,10, masquage +2,20, vers non (incertain).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « meeting », « Friday », « be ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « meeting » (contexte) : retrait +2,40, masquage +1,86, vers oui (établi).
- « Friday » (contexte) : retrait +2,36, masquage +1,28, vers oui (établi).
- « be » (contexte) : retrait +2,21, masquage +1,27, vers oui (établi).
- « The » (contexte) : retrait +1,06, masquage +0,69, vers oui (établi).
- « on » (question) : retrait +0,81, masquage +1,42, vers oui (établi).
- « Friday » (question) : retrait +0,68, masquage +2,34, vers oui (établi).
- « . » (contexte) : retrait +0,66, masquage +0,21, vers oui (établi).
- « Is » (question) : retrait +0,57, masquage +9,1e-03, vers oui (établi).
- « may » (contexte) : retrait +0,36, masquage +0,86, vers oui (établi).

Contre la réponse oui :
- « moved » (contexte) : retrait -2,51, masquage -1,42, vers non (établi).
- « meeting » (question) : retrait -1,39, masquage -0,75, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « ? » (question) : retrait -1,50, masquage +1,22, vers non (incertain).
- « to » (contexte) : retrait -0,09, masquage +0,57, vers non (incertain).
- « the » (question) : retrait +8,3e-03, masquage -3,6e-03, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « meeting », « Friday », « be », « The », la réponse devient non (score -1,09). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 1,44, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 0,39, seuil ≥ 0,50 : échoue.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,465, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,58, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
