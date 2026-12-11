# loan_debt_3

**Explication non fiable.** Seuils manqués : suffisance, spécificité, stabilité. La phrase citée est celle qui a le plus fait bouger le score du modèle, mais elle n'est pas établie comme la cause de sa réponse.

Question : « Should the bank grant the loan? »

Dossier :
- « The applicant knows how to play the piano. »
- « The applicant was born in the month of April. »
- « The applicant owes three years of income to other lenders. »
- « The applicant is paid a stable wage. »

## Réponse

Le modèle répond **oui** : P(oui) = 61,6 %, score m = z_oui − z_non = +0,79.

## Rôle du contexte

Sans dossier, le modèle répondrait **non** : P(oui) = 35,1 %, score -1,02.
Le dossier fait donc basculer la réponse.

- Dossier entier : retrait +1,81, masquage -0,11, vers oui (incertain).
- Question entière : retrait +1,57, masquage +1,60, vers oui (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « The applicant owes three years of income to other lenders. ». C'est un fait en faveur du non.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « The applicant owes three years of income to other lenders. » : retrait +6,73, masquage +6,32, vers oui (établi).
- « The applicant is paid a stable wage. » : retrait +6,68, masquage +3,57, vers oui (établi).
- « The applicant was born in the month of April. » : retrait +2,89, masquage +5,87, vers oui (établi).
- « The applicant knows how to play the piano. » : retrait +1,58, masquage +2,42, vers oui (établi).

## Bascule

En retirant, de la plus lourde à la plus légère, « The applicant owes three years of income to other lenders. », la réponse devient non (score -5,94).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : -8,39, seuil > 0,00 : échoue.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 8,52, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,99, seuil ≤ 0,50 : échoue.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : non mesurable, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.
  Stabilité non mesurable : aucune autre paraphrase ne donne la même réponse.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « wage », « knows », « piano ». Verdict : **non fiable** ; seuils manqués : suffisance, spécificité, stabilité.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
