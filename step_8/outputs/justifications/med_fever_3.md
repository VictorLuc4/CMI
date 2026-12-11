# med_fever_3

**Explication non fiable.** Seuils manqués : nécessité, stabilité. La phrase citée est celle qui a le plus fait bouger le score du modèle, mais elle n'est pas établie comme la cause de sa réponse.

Question : « Does the patient have a fever? »

Dossier :
- « The patient came in a blue coat. »
- « The patient shivers and sweats. »
- « The patient took a taxi to the clinic. »
- « The body temperature of the patient reached 40 degrees Celsius. »

## Réponse

Le modèle répond **oui** : P(oui) = 92,9 %, score m = z_oui − z_non = +4,29.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 92,0 %, score +4,08.
Le modèle répondrait donc déjà oui sans le dossier : le dossier ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Dossier entier : retrait +0,21, masquage +2,80, vers oui (établi).
- Question entière : retrait +4,12, masquage +5,42, vers oui (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « The body temperature of the patient reached 40 degrees Celsius. ». C'est un fait en faveur du oui.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « The patient shivers and sweats. » : retrait -1,89, masquage -0,52, vers non (établi).
- « The body temperature of the patient reached 40 degrees Celsius. » : retrait +0,76, masquage +1,63, vers oui (établi).
- « The patient came in a blue coat. » : retrait -0,55, masquage +1,54, vers non (incertain).
- « The patient took a taxi to the clinic. » : retrait -7,1e-03, masquage +0,83, vers non (incertain).

## Bascule

Retirer les 1 phrases qui soutiennent la réponse (« The body temperature of the patient reached 40 degrees Celsius. ») ne la fait pas changer (score final +3,53).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 1,01, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 0,18, seuil ≥ 0,50 : échoue.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : -0,01, seuil ≤ 0,50 : passe.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 0,00, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « fever », « reached », « Does ». Verdict : **non fiable** ; seuils manqués : suffisance.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
