# loan_good_2

**Explication non fiable.** Seuils manqués : spécificité, stabilité, prédiction. La phrase citée est celle qui a le plus fait bouger le score du modèle, mais elle n'est pas établie comme la cause de sa réponse.

Question : « Should we approve the loan? »

Dossier :
- « Every past payment of the applicant was made on time. »
- « Gardening is a hobby of the applicant. »
- « The applicant has worked in the same secure job for a decade. »
- « The applicant rides a red bicycle. »

## Réponse

Le modèle répond **non** : P(oui) = 2,6 %, score m = z_oui − z_non = -6,02.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 76,6 %, score +1,97.
Le dossier fait donc basculer la réponse.

- Dossier entier : retrait -7,99, masquage -5,90, vers non (établi).
- Question entière : retrait -3,03, masquage -3,99, vers non (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « The applicant rides a red bicycle. ». C'est un fait sans rapport avec la question.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « The applicant rides a red bicycle. » : retrait -3,37, masquage -1,21, vers non (établi).
- « The applicant has worked in the same secure job for a decade. » : retrait +3,17, masquage +3,50, vers oui (établi).
- « Gardening is a hobby of the applicant. » : retrait -2,93, masquage -0,19, vers non (établi).
- « Every past payment of the applicant was made on time. » : retrait +0,31, masquage +2,50, vers oui (établi).

## Bascule

En retirant, de la plus lourde à la plus légère, « The applicant rides a red bicycle. », « Gardening is a hobby of the applicant. », la réponse devient oui (score +3,82).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 0,80, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 0,56, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,87, seuil ≤ 0,50 : échoue.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 0,00, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 0,00, seuil ≥ 0,67 : échoue.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « time », « ? », « . ». Verdict : **non fiable** ; seuils manqués : stabilité, prédiction.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
