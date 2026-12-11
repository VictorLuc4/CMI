# a_meeting_3

Contexte : « Someone suggested moving the meeting to Friday. »
Question : « Will the meeting be on Friday? »

## Réponse

Le modèle répond **oui** : P(oui) = 98,0 %, score m = z_oui − z_non = +6,48.

## Rôle du contexte

Sans contexte, le modèle répondrait **oui** : P(oui) = 95,1 %, score +4,94.
Le modèle répondrait donc déjà oui sans le contexte : le contexte ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Contexte entier : retrait +1,54, masquage +5,41, vers oui (établi).
- Question entière : retrait +0,47, masquage +4,90, vers oui (établi).

## Éléments qui ont pesé

Facteurs cités (les plus lourds qui poussent vers la réponse) : « Friday », « Friday », « meeting ».

Mots dont les deux références donnent le même sens, du plus lourd au plus léger (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.

Pour la réponse oui :
- « Friday » (contexte) : retrait +6,84, masquage +5,51, vers oui (établi).
- « Friday » (question) : retrait +4,47, masquage +5,04, vers oui (établi).
- « meeting » (contexte) : retrait +3,64, masquage +2,06, vers oui (établi).
- « Will » (question) : retrait +2,48, masquage +1,38, vers oui (établi).
- « moving » (contexte) : retrait +1,26, masquage +3,05, vers oui (établi).
- « the » (question) : retrait +1,17, masquage +2,95, vers oui (établi).
- « be » (question) : retrait +1,04, masquage +1,48, vers oui (établi).
- « the » (contexte) : retrait +1,01, masquage +2,70, vers oui (établi).
- « meeting » (question) : retrait +0,86, masquage +2,38, vers oui (établi).
- « to » (contexte) : retrait +0,83, masquage +4,27, vers oui (établi).
- « . » (contexte) : retrait +0,60, masquage +4,43, vers oui (établi).
- « ? » (question) : retrait +0,32, masquage +5,16, vers oui (établi).
- « suggested » (contexte) : retrait +0,30, masquage +4,40, vers oui (établi).

Contre la réponse oui :
- « Someone » (contexte) : retrait -0,33, masquage -0,76, vers non (établi).

## Éléments incertains

Les deux références ne s'accordent pas sur ces mots ; on ne leur attribue pas de sens.
- « on » (question) : retrait -0,31, masquage +2,58, vers non (incertain).

## Bascule

En retirant, du plus lourd au plus léger, « Friday », la réponse devient non (score -0,36). Ce n'est pas forcément le plus petit ensemble de mots qui fasse basculer la réponse.

## Fidélité

Verdict : **fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — les facteurs cités, gardés seuls, redonnent-ils la même réponse ? (part du score retrouvée) : 0,60, seuil > 0,00 : passe.
- Nécessité — retirer les facteurs cités efface-t-il le score ? (part du score effacée) : 1,16, seuil ≥ 0,50 : passe.
- Spécificité — les facteurs cités pèsent-ils plus que des mots pris au hasard ? (valeur p) : 0,010, seuil ≤ 0,05 : passe.
- Stabilité — les paraphrases de la même question citent-elles les mêmes facteurs ? (part reprise) : 0,75, seuil ≥ 0,50 : passe.
- Prédiction — remplacer un facteur cité par un autre mot éloigne-t-il de la réponse ? (part des facteurs) : 1,00, seuil ≥ 0,67 : passe.

## Limite

Ces poids décrivent le calcul du modèle sur cette entrée : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
