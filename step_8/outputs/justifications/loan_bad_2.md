# loan_bad_2

**Explication non fiable.** Seuils manqués : nécessité, spécificité, stabilité, prédiction. La phrase citée est celle qui a le plus fait bouger le score du modèle, mais elle n'est pas établie comme la cause de sa réponse.

Question : « Should we approve the loan? »

Dossier :
- « The home of the applicant is close to a park. »
- « In March, the applicant was dismissed from their job. »
- « Last year, the applicant failed to make six payments. »
- « Two cats live with the applicant. »

## Réponse

Le modèle répond **non** : P(oui) = 1,7 %, score m = z_oui − z_non = -6,75.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 76,6 %, score +1,97.
Le dossier fait donc basculer la réponse.

- Dossier entier : retrait -8,73, masquage -6,64, vers non (établi).
- Question entière : retrait -3,22, masquage -2,13, vers non (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « Two cats live with the applicant. ». C'est un fait sans rapport avec la question.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « The home of the applicant is close to a park. » : retrait +3,05, masquage +4,45, vers oui (établi).
- « Two cats live with the applicant. » : retrait -1,36, masquage -0,79, vers non (établi).
- « In March, the applicant was dismissed from their job. » : retrait +1,24, masquage +1,78, vers oui (établi).
- « Last year, the applicant failed to make six payments. » : retrait -1,09, masquage +5,85, vers non (incertain).

## Bascule

Retirer les 1 phrases qui soutiennent la réponse (« Two cats live with the applicant. ») ne la fait pas changer (score final -5,39).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 0,68, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 0,20, seuil ≥ 0,50 : échoue.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,80, seuil ≤ 0,50 : échoue.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 0,00, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 0,00, seuil ≥ 0,67 : échoue.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « loan », « is », « . ». Verdict : **fiable** ; seuils manqués : aucun.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
