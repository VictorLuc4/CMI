# a_meeting_2

**Explication non fiable.** Seuils manqués : spécificité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « There is a chance the meeting will move to Friday. »
Question : « Is the meeting on Friday? »

## Réponse

Le modèle répond **oui** : P(oui) = 85,1 %, score m = z_oui − z_non = +2,90.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 96,2 %, score +5,39.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -2,49, masquage -1,89, vers non (établi).
- Question entière : retrait -0,65, masquage +2,95, vers non (incertain).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « the », « Friday », « Friday ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « the » (contexte) : retrait +3,20, masquage +0,45, vers oui (établi).
- « Friday » (question) : retrait +2,96, masquage +3,31, vers oui (établi).
- « Friday » (contexte) : retrait +2,78, masquage +4,25, vers oui (établi).
- « chance » (contexte) : retrait +1,83, masquage +3,54, vers oui (établi).
- « meeting » (contexte) : retrait +1,32, masquage +1,19, vers oui (établi).
- « is » (contexte) : retrait +1,22, masquage +0,67, vers oui (établi).
- « on » (question) : retrait +1,20, masquage +0,39, vers oui (établi).
- « . » (contexte) : retrait +0,61, masquage +1,83, vers oui (établi).

Contre la réponse oui :
- « move » (contexte) : retrait -3,28, masquage -4,08, vers non (établi).
- « meeting » (question) : retrait -1,81, masquage -0,96, vers non (établi).
- « There » (contexte) : retrait -0,45, masquage -1,11, vers non (établi).
- « will » (contexte) : retrait -0,02, masquage -1,67, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « to » (contexte) : retrait -2,91, masquage +2,38, vers non (incertain).
- « Is » (question) : retrait +1,90, masquage -0,17, vers oui (incertain).
- « a » (contexte) : retrait +1,16, masquage -2,70, vers oui (incertain).
- « ? » (question) : retrait -0,24, masquage +1,51, vers non (incertain).
- « the » (question) : retrait +0,23, masquage -0,65, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « the », la réponse devient non (score -0,30). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 0,01, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 0,82, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,307, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,50, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
