# med_fever_2

**Explication non fiable.** Seuils manqués : suffisance, stabilité. La phrase citée est celle qui a le plus fait bouger le score du modèle, mais elle n'est pas établie comme la cause de sa réponse.

Question : « Is the patient running a fever? »

Dossier :
- « The patient is sweating and has the chills. »
- « A taxi brought the patient here. »
- « A thermometer shows 40 degrees Celsius for the patient. »
- « The coat of the patient is blue. »

## Réponse

Le modèle répond **non** : P(oui) = 49,5 %, score m = z_oui − z_non = -0,03.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 56,3 %, score +0,42.
Le dossier fait donc basculer la réponse.

- Dossier entier : retrait -0,45, masquage +0,12, vers non (incertain).
- Question entière : retrait +9,34, masquage +0,79, vers oui (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « The patient is sweating and has the chills. ». C'est un fait en faveur du oui.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « The patient is sweating and has the chills. » : retrait -5,13, masquage -4,13, vers non (établi).
- « A thermometer shows 40 degrees Celsius for the patient. » : retrait -2,33, masquage -0,84, vers non (établi).
- « The coat of the patient is blue. » : retrait -1,20, masquage +0,13, vers non (incertain).
- « A taxi brought the patient here. » : retrait -1,01, masquage -1,74, vers non (établi).

## Bascule

En retirant, de la plus lourde à la plus légère, « The patient is sweating and has the chills. », la réponse devient oui (score +5,10).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : -132,64, seuil > 0,00 : échoue.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 160,87, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,45, seuil ≤ 0,50 : passe.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : non mesurable, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.
  Stabilité non mesurable : aucune autre paraphrase ne donne la même réponse.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « chills », « a », « has ». Verdict : **non fiable** ; seuils manqués : suffisance, spécificité, stabilité.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
