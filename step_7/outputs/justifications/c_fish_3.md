# c_fish_3

**Explication non fiable.** Seuils manqués : spécificité. Les facteurs ci-dessous sont ce qui a fait bouger le score du modèle, mais ils ne sont pas établis comme les causes de sa réponse.

Contexte : « This game lets fish fly. »
Question : « Can fish fly in this game? »

## Réponse

Le modèle répond **oui** : P(oui) = 97,2 %, score m = z_oui − z_non = +5,93.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 58,2 %, score +0,55.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +5,38, masquage +9,61, vers oui (établi).
- Question entière : retrait +5,20, masquage +6,68, vers oui (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « fish », « Can », « fish ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « fish » (contexte) : retrait +10,61, masquage +5,04, vers oui (établi).
- « Can » (question) : retrait +5,09, masquage +5,38, vers oui (établi).
- « fish » (question) : retrait +4,84, masquage +3,10, vers oui (établi).
- « lets » (contexte) : retrait +2,26, masquage +3,69, vers oui (établi).
- « in » (question) : retrait +1,23, masquage +1,50, vers oui (établi).
- « . » (contexte) : retrait +0,69, masquage +1,76, vers oui (établi).
- « fly » (question) : retrait +0,59, masquage +0,73, vers oui (établi).
- « This » (contexte) : retrait +0,45, masquage +3,93, vers oui (établi).
- « game » (contexte) : retrait +0,43, masquage +1,82, vers oui (établi).
- « this » (question) : retrait +0,12, masquage +0,86, vers oui (établi).

Contre la réponse oui :
- aucun mot.

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « fly » (contexte) : retrait +8,51, masquage -0,39, vers oui (incertain).
- « game » (question) : retrait -0,77, masquage +0,41, vers non (incertain).
- « ? » (question) : retrait +0,35, masquage -0,36, vers oui (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « fish », la réponse devient non (score -4,68). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 0,99, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 0,52, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,614, seuil ≤ 0,05 : échoue.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,50, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
