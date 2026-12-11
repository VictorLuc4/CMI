# t_door_3

**Explication non fiable.** Seuils manqués : nécessité, spécificité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « Someone left the door open. »
Question : « Is the door open right now? »

## Réponse

Le modèle répond **oui** : P(oui) = 96,7 %, score m = z_oui − z_non = +5,62.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 98,8 %, score +7,39.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait -1,76, masquage +6,45, vers non (incertain).
- Question entière : retrait -0,27, masquage +2,01, vers non (incertain).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « open », « ? », « now ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « open » (question) : retrait +2,75, masquage +1,33, vers oui (établi).
- « ? » (question) : retrait +0,75, masquage +0,60, vers oui (établi).
- « now » (question) : retrait +0,67, masquage +0,20, vers oui (établi).
- « left » (contexte) : retrait +0,59, masquage +0,17, vers oui (établi).
- « door » (contexte) : retrait +0,17, masquage +1,23, vers oui (établi).

Contre la réponse oui :
- « Is » (question) : retrait -0,67, masquage -1,01, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « right » (question) : retrait +2,08, masquage -0,14, vers oui (incertain).
- « open » (contexte) : retrait +1,36, masquage -2,26, vers oui (incertain).
- « the » (question) : retrait -1,35, masquage +0,64, vers non (incertain).
- « door » (question) : retrait +0,80, masquage -0,62, vers oui (incertain).
- « Someone » (contexte) : retrait +0,63, masquage -0,04, vers oui (incertain).
- « . » (contexte) : retrait +0,50, masquage -0,78, vers oui (incertain).
- « the » (contexte) : retrait -0,14, masquage +0,77, vers non (incertain).

## Bascule

Retirer les 5 mots qui soutiennent la réponse (« open », « ? », « now », « left », « door ») ne la fait pas changer (score final +1,04).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 0,03, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 0,42, seuil ≥ 0,50 : échoue.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,356, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,50, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
