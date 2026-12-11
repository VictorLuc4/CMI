# c_fire_2

**Explication non fiable.** Seuils manqués : spécificité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « In the tale, fire feels cold to the touch. »
Question : « Is fire cold? »

## Réponse

Le modèle répond **oui** : P(oui) = 98,0 %, score m = z_oui − z_non = +6,46.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 62,3 %, score +0,84.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +5,62, masquage +9,59, vers oui (établi).
- Question entière : retrait +7,86, masquage +9,76, vers oui (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « cold », « fire », « fire ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « cold » (contexte) : retrait +13,91, masquage +17,15, vers oui (établi).
- « fire » (contexte) : retrait +9,06, masquage +5,94, vers oui (établi).
- « fire » (question) : retrait +7,48, masquage +6,59, vers oui (établi).
- « cold » (question) : retrait +5,16, masquage +8,17, vers oui (établi).
- « feels » (contexte) : retrait +4,99, masquage +8,83, vers oui (établi).
- « ? » (question) : retrait +2,15, masquage +4,88, vers oui (établi).
- « Is » (question) : retrait +2,11, masquage +1,35, vers oui (établi).

Contre la réponse oui :
- « In » (contexte) : retrait -2,26, masquage -2,73, vers non (établi).
- « touch » (contexte) : retrait -1,58, masquage -2,29, vers non (établi).
- « tale » (contexte) : retrait -1,42, masquage -0,42, vers non (établi).
- « the » (contexte) : retrait -0,95, masquage -1,92, vers non (établi).
- « . » (contexte) : retrait -0,83, masquage -2,47, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « , » (contexte) : retrait -1,61, masquage +0,04, vers non (incertain).
- « to » (contexte) : retrait -0,38, masquage +2,00, vers non (incertain).
- « the » (contexte) : retrait +0,20, masquage -0,78, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « cold », la réponse devient non (score -7,45). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 0,14, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 1,08, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,297, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 1,00, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
