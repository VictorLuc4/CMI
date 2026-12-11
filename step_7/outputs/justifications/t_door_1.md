# t_door_1

Contexte : « The door is open. »
Question : « Is the door open? »

## Réponse

Le modèle répond **oui** : P(oui) = 99,9 %, score m = z_oui − z_non = +11,17.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 97,7 %, score +6,22.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +4,94, masquage +8,35, vers oui (établi).
- Question entière : retrait +1,69, masquage +2,74, vers oui (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « door », « open », « open ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « door » (contexte) : retrait +5,34, masquage +5,36, vers oui (établi).
- « open » (contexte) : retrait +4,55, masquage +5,09, vers oui (établi).
- « open » (question) : retrait +4,17, masquage +6,18, vers oui (établi).
- « door » (question) : retrait +2,25, masquage +3,66, vers oui (établi).
- « Is » (question) : retrait +1,84, masquage +1,60, vers oui (établi).
- « is » (contexte) : retrait +0,73, masquage +4,48, vers oui (établi).
- « ? » (question) : retrait +0,18, masquage +2,38, vers oui (établi).
- « . » (contexte) : retrait +0,15, masquage +1,12, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « The » (contexte) : retrait -1,09, masquage +2,45, vers non (incertain).
- « the » (question) : retrait -0,36, masquage +4,17, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « door », « open », « open », la réponse devient non (score -0,65). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 0,66, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 1,06, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,030, seuil ≤ 0,05 : passe.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,50, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
