# loan_debt_1

**Explication non fiable.** Seuils manqués : suffisance, nécessité, spécificité, stabilité, prédiction. La phrase citée est celle qui a le plus fait bouger le score du modèle, mais elle n'est pas établie comme la cause de sa réponse.

Question : « Should the loan be approved? »

Dossier :
- « The applicant earns a steady salary. »
- « The applicant already owes three times their yearly income. »
- « The applicant plays the piano. »
- « The applicant was born in April. »

## Réponse

Le modèle répond **non** : P(oui) = 19,7 %, score m = z_oui − z_non = -2,35.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 64,0 %, score +0,96.
Le dossier fait donc basculer la réponse.

- Dossier entier : retrait -3,30, masquage -1,95, vers non (établi).
- Question entière : retrait +3,49, masquage +1,38, vers oui (établi).

## Phrases qui ont pesé

Aucune phrase établie ne pousse vers la réponse : aucune phrase n'est citée.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « The applicant already owes three times their yearly income. » : retrait +7,54, masquage +1,64, vers oui (établi).
- « The applicant was born in April. » : retrait +7,05, masquage +2,05, vers oui (établi).
- « The applicant earns a steady salary. » : retrait +4,57, masquage -1,23, vers oui (incertain).
- « The applicant plays the piano. » : retrait -1,83, masquage +0,28, vers non (incertain).

## Bascule

Aucune phrase établie ne soutient la réponse : la recherche de bascule n'a rien à retirer.

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : non mesurable, seuil > 0,00 : échoue.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : non mesurable, seuil ≥ 0,50 : échoue.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : non mesurable, seuil ≤ 0,50 : échoue.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : non mesurable, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : non mesurable, seuil ≥ 0,67 : échoue.
  Stabilité non mesurable : aucune phrase citée.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « earns », « plays », « applicant ». Verdict : **non fiable** ; seuils manqués : nécessité, spécificité, stabilité.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
