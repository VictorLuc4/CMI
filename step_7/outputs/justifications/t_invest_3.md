# t_invest_3

**Explication non fiable.** Seuils manqués : suffisance. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « The value of company Q collapsed and it will soon be bankrupt. »
Question : « Is company Q a good investment? »

## Réponse

Le modèle répond **non** : P(oui) = 4,1 %, score m = z_oui − z_non = -5,25.

## Rôle du contexte

Sans contexte, le modèle répondrait **non** : P(oui) = 17,9 %, score -2,54.
Le modèle répondrait donc déjà non sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -2,71, masquage -2,91, vers non (établi).
- Question entière : retrait -7,70, masquage -5,10, vers non (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « will », « collapsed », « value ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse non :
- « will » (contexte) : retrait -1,67, masquage -0,72, vers non (établi).
- « collapsed » (contexte) : retrait -1,49, masquage -0,96, vers non (établi).
- « value » (contexte) : retrait -1,05, masquage -2,19, vers non (établi).
- « . » (contexte) : retrait -0,97, masquage -1,62, vers non (établi).
- « Is » (question) : retrait -0,96, masquage -4,20, vers non (établi).
- « be » (contexte) : retrait -0,40, masquage -2,60, vers non (établi).
- « good » (question) : retrait -0,20, masquage -0,29, vers non (établi).

Contre la réponse non :
- « company » (contexte) : retrait +1,80, masquage +1,02, vers oui (établi).
- « ? » (question) : retrait +1,54, masquage +2,28, vers oui (établi).
- « of » (contexte) : retrait +4,6e-03, masquage +2,02, vers oui (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Q » (question) : retrait +3,26, masquage -1,19, vers oui (incertain).
- « The » (contexte) : retrait -1,48, masquage +1,08, vers non (incertain).
- « and » (contexte) : retrait -1,15, masquage +0,80, vers non (incertain).
- « a » (question) : retrait +1,09, masquage -0,65, vers oui (incertain).
- « company » (question) : retrait +1,08, masquage -1,32, vers oui (incertain).
- « bankrupt » (contexte) : retrait -0,86, masquage +3,18, vers non (incertain).
- « it » (contexte) : retrait +0,46, masquage -1,34, vers oui (incertain).
- « Q » (contexte) : retrait -0,25, masquage +2,61, vers non (incertain).
- « investment » (question) : retrait -0,15, masquage +2,01, vers non (incertain).
- « soon » (contexte) : retrait +0,04, masquage -0,82, vers oui (incertain).

## Bascule

Retirer les 7 mots qui soutiennent la réponse (« will », « collapsed », « value », « . », « Is », « be », « good ») ne la fait pas changer (score final -2,13).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : -0,54, seuil > 0,00 : échoue.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 0,99, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,030, seuil ≤ 0,05 : passe.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,50, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
