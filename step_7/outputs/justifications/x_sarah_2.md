# x_sarah_2

**Explication non fiable.** Seuils manqués : spécificité, stabilité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « Sarah never eats meat, unlike her brother who eats it daily. »
Question : « Does Sarah eat meat? »

## Réponse

Le modèle répond **non** : P(oui) = 34,8 %, score m = z_oui − z_non = -1,05.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 35,7 %, score -0,98.
Le modèle répondrait donc déjà non sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -0,07, masquage -4,10, vers non (établi).
- Question entière : retrait -3,82, masquage -1,39, vers non (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « never », « meat », « her ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « never » (contexte) : retrait -5,62, masquage -7,29, vers non (établi).
- « meat » (question) : retrait -0,67, masquage -0,19, vers non (établi).
- « her » (contexte) : retrait -0,56, masquage -1,26, vers non (établi).
- « it » (contexte) : retrait -0,37, masquage -1,02, vers non (établi).

Contre la réponse non :
- « Does » (question) : retrait +3,09, masquage +2,54, vers oui (établi).
- « unlike » (contexte) : retrait +0,35, masquage +0,36, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Sarah » (question) : retrait -4,67, masquage +1,08, vers non (incertain).
- « meat » (contexte) : retrait +2,62, masquage -0,38, vers oui (incertain).
- « Sarah » (contexte) : retrait -1,39, masquage +0,60, vers non (incertain).
- « brother » (contexte) : retrait +0,85, masquage -0,47, vers oui (incertain).
- « eats » (contexte) : retrait -0,69, masquage +0,57, vers non (incertain).
- « daily » (contexte) : retrait +0,64, masquage -2,09, vers oui (incertain).
- « who » (contexte) : retrait +0,63, masquage -1,10, vers oui (incertain).
- « ? » (question) : retrait -0,58, masquage +4,05, vers non (incertain).
- « eat » (question) : retrait -0,38, masquage +0,21, vers non (incertain).
- « , » (contexte) : retrait -0,11, masquage +3,30, vers non (incertain).
- « . » (contexte) : retrait +0,11, masquage -1,24, vers oui (incertain).
- « eats » (contexte) : retrait +0,06, masquage -0,51, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « never », la réponse devient oui (score +4,57). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 2,64, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 4,37, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,149, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : non mesurable, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 0,67, seuil ≥ 0,67 : passe.
  Stabilité non mesurable : aucune autre paraphrase ne donne la même réponse.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
