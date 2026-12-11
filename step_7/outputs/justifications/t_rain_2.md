# t_rain_2

**Explication non fiable.** Seuils manqués : suffisance, spécificité, stabilité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « Rain is falling in Oslo right now. »
Question : « Is it raining in Oslo? »

## Réponse

Le modèle répond **oui** : P(oui) = 99,4 %, score m = z_oui − z_non = +8,63.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 91,9 %, score +4,06.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +4,57, masquage +7,08, vers oui (établi).
- Question entière : retrait +1,95, masquage +7,68, vers oui (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « Rain », « in », « Is ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « Rain » (contexte) : retrait +3,78, masquage +3,87, vers oui (établi).
- « in » (question) : retrait +3,26, masquage +2,52, vers oui (établi).
- « Is » (question) : retrait +2,08, masquage +1,75, vers oui (établi).
- « Oslo » (contexte) : retrait +1,69, masquage +2,04, vers oui (établi).
- « Oslo » (question) : retrait +0,63, masquage +2,40, vers oui (établi).
- « raining » (question) : retrait +0,27, masquage +3,15, vers oui (établi).
- « is » (contexte) : retrait +0,24, masquage +1,50, vers oui (établi).
- « in » (contexte) : retrait +0,18, masquage +0,70, vers oui (établi).
- « it » (question) : retrait +0,15, masquage +2,81, vers oui (établi).

Contre la réponse oui :
- « right » (contexte) : retrait -0,37, masquage -0,27, vers non (établi).
- « . » (contexte) : retrait -0,06, masquage -1,35, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « ? » (question) : retrait -0,43, masquage +2,85, vers non (incertain).
- « falling » (contexte) : retrait -0,36, masquage +1,32, vers non (incertain).
- « now » (contexte) : retrait +0,15, masquage -1,21, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « Rain », « in », « Is », « Oslo », « Oslo », « raining », la réponse devient non (score -2,70). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : -0,05, seuil > 0,00 : échoue.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 0,58, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,149, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,25, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
