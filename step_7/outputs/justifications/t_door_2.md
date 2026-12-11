# t_door_2

**Explication non fiable.** Seuils manqués : suffisance, spécificité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « The front door has been left open. »
Question : « Is the door open? »

## Réponse

Le modèle répond **oui** : P(oui) = 98,1 %, score m = z_oui − z_non = +6,53.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 97,7 %, score +6,22.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +0,31, masquage +3,97, vers oui (établi).
- Question entière : retrait -0,72, masquage -0,58, vers non (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « open », « been », « open ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « open » (contexte) : retrait +6,99, masquage +4,47, vers oui (établi).
- « been » (contexte) : retrait +2,86, masquage +2,74, vers oui (établi).
- « open » (question) : retrait +2,16, masquage +0,61, vers oui (établi).
- « door » (contexte) : retrait +1,70, masquage +3,20, vers oui (établi).
- « front » (contexte) : retrait +1,45, masquage +0,08, vers oui (établi).
- « has » (contexte) : retrait +1,36, masquage +1,67, vers oui (établi).
- « The » (contexte) : retrait +1,10, masquage +0,17, vers oui (établi).
- « ? » (question) : retrait +0,75, masquage +0,49, vers oui (établi).

Contre la réponse oui :
- « left » (contexte) : retrait -2,33, masquage -0,19, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « Is » (question) : retrait +1,73, masquage -0,64, vers oui (incertain).
- « the » (question) : retrait -1,53, masquage +0,31, vers non (incertain).
- « . » (contexte) : retrait -0,36, masquage +0,41, vers non (incertain).
- « door » (question) : retrait +0,23, masquage -1,08, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « open », la réponse devient non (score -0,46). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : -0,27, seuil > 0,00 : échoue.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 0,84, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,139, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 1,00, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
