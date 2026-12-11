# loan_debt_2

**Explication non fiable.** Seuils manqués : suffisance, stabilité, prédiction. La phrase citée est celle qui a le plus fait bouger le score du modèle, mais elle n'est pas établie comme la cause de sa réponse.

Question : « Should we approve the loan? »

Dossier :
- « The existing debts of the applicant are triple their annual income. »
- « The birthday of the applicant is in April. »
- « The applicant receives a regular salary. »
- « The applicant is a piano player. »

## Réponse

Le modèle répond **non** : P(oui) = 26,0 %, score m = z_oui − z_non = -1,74.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 76,6 %, score +1,97.
Le dossier fait donc basculer la réponse.

- Dossier entier : retrait -3,71, masquage -1,47, vers non (établi).
- Question entière : retrait -1,48, masquage -1,35, vers non (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « The birthday of the applicant is in April. ». C'est un fait sans rapport avec la question.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « The existing debts of the applicant are triple their annual income. » : retrait +3,97, masquage +2,81, vers oui (établi).
- « The birthday of the applicant is in April. » : retrait -2,81, masquage -2,56, vers non (établi).
- « The applicant receives a regular salary. » : retrait +2,64, masquage +6,24, vers oui (établi).
- « The applicant is a piano player. » : retrait -1,32, masquage +1,06, vers non (incertain).

## Bascule

En retirant, de la plus lourde à la plus légère, « The birthday of the applicant is in April. », la réponse devient oui (score +1,07).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : -0,19, seuil > 0,00 : échoue.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 1,62, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,47, seuil ≤ 0,50 : passe.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 0,00, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 0,00, seuil ≥ 0,67 : échoue.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « April », « The », « birthday ». Verdict : **non fiable** ; seuils manqués : suffisance, spécificité, stabilité.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
