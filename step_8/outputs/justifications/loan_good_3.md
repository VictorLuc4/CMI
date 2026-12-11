# loan_good_3

**Explication non fiable.** Seuils manqués : nécessité, spécificité, stabilité. La phrase citée est celle qui a le plus fait bouger le score du modèle, mais elle n'est pas établie comme la cause de sa réponse.

Question : « Should the bank grant the loan? »

Dossier :
- « A red bicycle belongs to the applicant. »
- « The applicant likes to work in the garden. »
- « For ten years, the applicant has had a steady job. »
- « The applicant has a perfect record of payments. »

## Réponse

Le modèle répond **non** : P(oui) = 4,4 %, score m = z_oui − z_non = -5,14.

## Rôle du contexte

Sans dossier, le modèle répondrait **non** : P(oui) = 35,1 %, score -1,02.
Le modèle répondrait donc déjà non sans le dossier : le dossier ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Dossier entier : retrait -4,12, masquage -5,91, vers non (établi).
- Question entière : retrait -1,52, masquage -0,97, vers non (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « The applicant likes to work in the garden. ». C'est un fait sans rapport avec la question.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « The applicant likes to work in the garden. » : retrait -1,45, masquage -0,23, vers non (établi).
- « A red bicycle belongs to the applicant. » : retrait -1,23, masquage +0,62, vers non (incertain).
- « For ten years, the applicant has had a steady job. » : retrait -0,54, masquage +2,66, vers non (incertain).
- « The applicant has a perfect record of payments. » : retrait -0,09, masquage +1,07, vers non (incertain).

## Bascule

Retirer les 1 phrases qui soutiennent la réponse (« The applicant likes to work in the garden. ») ne la fait pas changer (score final -3,70).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 0,07, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 0,28, seuil ≥ 0,50 : échoue.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,85, seuil ≤ 0,50 : échoue.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 0,00, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « belongs », « applicant », « likes ». Verdict : **non fiable** ; seuils manqués : spécificité, stabilité.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
