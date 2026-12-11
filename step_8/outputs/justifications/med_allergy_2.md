# med_allergy_2

**Explication non fiable.** Seuils manqués : suffisance. La phrase citée est celle qui a le plus fait bouger le score du modèle, mais elle n'est pas établie comme la cause de sa réponse.

Question : « Is it safe for the patient to eat peanuts? »

Dossier :
- « The patient is severely allergic to peanuts. »
- « Last year, peanuts sent the patient to hospital. »
- « Jazz is the favourite music of the patient. »
- « The patient teaches at a school. »

## Réponse

Le modèle répond **non** : P(oui) = 6,0 %, score m = z_oui − z_non = -4,60.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 69,6 %, score +1,38.
Le dossier fait donc basculer la réponse.

- Dossier entier : retrait -5,97, masquage -5,81, vers non (établi).
- Question entière : retrait +0,73, masquage +0,51, vers oui (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « The patient is severely allergic to peanuts. ». C'est un fait en faveur du non.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « The patient is severely allergic to peanuts. » : retrait -5,23, masquage -5,34, vers non (établi).
- « Jazz is the favourite music of the patient. » : retrait -1,54, masquage -2,10, vers non (établi).
- « Last year, peanuts sent the patient to hospital. » : retrait -0,81, masquage -1,25, vers non (établi).
- « The patient teaches at a school. » : retrait +0,57, masquage -1,51, vers oui (incertain).

## Bascule

En retirant, de la plus lourde à la plus légère, « The patient is severely allergic to peanuts. », la réponse devient oui (score +0,64).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : -0,35, seuil > 0,00 : échoue.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 1,14, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,29, seuil ≤ 0,50 : passe.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 0,50, seuil ≥ 0,50 : passe.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « allergic », « to », « favourite ». Verdict : **non fiable** ; seuils manqués : suffisance, stabilité.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
