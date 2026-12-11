# a_sky_2

**Explication non fiable.** Seuils manqués : suffisance, spécificité, stabilité, prédiction. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « It is possible that the sky turns blue later. »
Question : « Is the sky blue now? »

## Réponse

Le modèle répond **non** : P(oui) = 43,9 %, score m = z_oui − z_non = -0,41.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 95,9 %, score +5,26.
Le contexte fait donc basculer la réponse.

- Contexte entier : retrait -5,67, masquage +0,62, vers non (incertain).
- Question entière : retrait -5,51, masquage +0,79, vers non (incertain).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « turns », « now », « sky ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « turns » (contexte) : retrait -5,00, masquage -3,85, vers non (établi).
- « now » (question) : retrait -3,39, masquage -4,92, vers non (établi).
- « sky » (contexte) : retrait -2,62, masquage -3,35, vers non (établi).
- « sky » (question) : retrait -0,34, masquage -4,48, vers non (établi).
- « blue » (question) : retrait -0,16, masquage -1,46, vers non (établi).

Contre la réponse non :
- « possible » (contexte) : retrait +4,64, masquage +2,66, vers oui (établi).
- « . » (contexte) : retrait +1,71, masquage +0,54, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « the » (question) : retrait -4,26, masquage +0,63, vers non (incertain).
- « later » (contexte) : retrait +2,16, masquage -5,49, vers oui (incertain).
- « blue » (contexte) : retrait +1,68, masquage -1,70, vers oui (incertain).
- « the » (contexte) : retrait +1,63, masquage -0,79, vers oui (incertain).
- « ? » (question) : retrait -1,58, masquage +3,76, vers non (incertain).
- « is » (contexte) : retrait -1,58, masquage +2,76, vers non (incertain).
- « that » (contexte) : retrait -0,47, masquage +0,09, vers non (incertain).
- « It » (contexte) : retrait +0,20, masquage -3,20, vers oui (incertain).
- « Is » (question) : retrait -0,10, masquage +1,12, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « turns », la réponse devient oui (score +4,59). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : -0,66, seuil > 0,00 : échoue.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 4,06, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,455, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : non mesurable, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 0,33, seuil ≥ 0,67 : échoue.
  Stabilité non mesurable : aucune autre paraphrase ne donne la même réponse.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
