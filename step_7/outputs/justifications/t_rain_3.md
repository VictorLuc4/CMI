# t_rain_3

**Explication non fiable.** Seuils manqués : spécificité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « Oslo is having a rainy day. »
Question : « Is it raining in Oslo today? »

## Réponse

Le modèle répond **oui** : P(oui) = 99,3 %, score m = z_oui − z_non = +8,32.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 96,7 %, score +5,62.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +2,70, masquage +4,67, vers oui (établi).
- Question entière : retrait +3,86, masquage +5,43, vers oui (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « rainy », « raining », « having ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « rainy » (contexte) : retrait +14,62, masquage +11,57, vers oui (établi).
- « raining » (question) : retrait +5,41, masquage +4,53, vers oui (établi).
- « having » (contexte) : retrait +3,01, masquage +5,07, vers oui (établi).
- « in » (question) : retrait +2,71, masquage +2,30, vers oui (établi).
- « Oslo » (question) : retrait +2,62, masquage +3,17, vers oui (établi).
- « today » (question) : retrait +0,92, masquage +3,32, vers oui (établi).
- « Is » (question) : retrait +0,66, masquage +1,87, vers oui (établi).
- « is » (contexte) : retrait +0,59, masquage +1,84, vers oui (établi).
- « day » (contexte) : retrait +0,30, masquage +2,05, vers oui (établi).
- « . » (contexte) : retrait +0,21, masquage +0,69, vers oui (établi).
- « Oslo » (contexte) : retrait +0,16, masquage +2,27, vers oui (établi).
- « it » (question) : retrait +0,11, masquage +2,42, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « ? » (question) : retrait -0,90, masquage +1,03, vers non (incertain).
- « a » (contexte) : retrait -0,60, masquage +5,99, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « rainy », la réponse devient non (score -6,30). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 0,15, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 0,71, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,396, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,50, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
