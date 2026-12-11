# c_paris_2

**Explication non fiable.** Seuils manqués : spécificité, stabilité, prédiction. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « This alternate history makes Lyon the capital of France. »
Question : « Is Paris the capital of France? »

## Réponse

Le modèle répond **non** : P(oui) = 40,2 %, score m = z_oui − z_non = -0,66.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 94,0 %, score +4,58.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -5,24, masquage -3,52, vers non (établi).
- Question entière : retrait -2,64, masquage -1,47, vers non (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « makes », « Lyon », « Paris ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « makes » (contexte) : retrait -4,55, masquage -2,18, vers non (établi).
- « Lyon » (contexte) : retrait -4,04, masquage -3,69, vers non (établi).
- « Paris » (question) : retrait -3,65, masquage -3,64, vers non (établi).
- « history » (contexte) : retrait -1,60, masquage -1,27, vers non (établi).
- « of » (contexte) : retrait -1,24, masquage -1,03, vers non (établi).

Contre la réponse non :
- « the » (question) : retrait +3,34, masquage +3,86, vers oui (établi).
- « capital » (question) : retrait +2,19, masquage +2,19, vers oui (établi).
- « capital » (contexte) : retrait +1,32, masquage +0,19, vers oui (établi).
- « Is » (question) : retrait +0,85, masquage +3,08, vers oui (établi).
- « the » (contexte) : retrait +0,69, masquage +6,77, vers oui (établi).
- « France » (contexte) : retrait +0,17, masquage +2,79, vers oui (établi).
- « ? » (question) : retrait +0,13, masquage +0,29, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « . » (contexte) : retrait +3,25, masquage -0,41, vers oui (incertain).
- « of » (question) : retrait -0,73, masquage +0,50, vers non (incertain).
- « This » (contexte) : retrait +0,69, masquage -0,69, vers oui (incertain).
- « alternate » (contexte) : retrait +0,64, masquage -0,42, vers oui (incertain).
- « France » (question) : retrait -0,31, masquage +1,20, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « makes », la réponse devient oui (score +3,89). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 7,67, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 4,80, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,238, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : non mesurable, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 0,33, seuil ≥ 0,67 : échoue.
  Stabilité non mesurable : aucune autre paraphrase ne donne la même réponse.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
