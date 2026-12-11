# loan_bad_3

**Explication non fiable.** Seuils manqués : nécessité, stabilité, prédiction. La phrase citée est celle qui a le plus fait bouger le score du modèle, mais elle n'est pas établie comme la cause de sa réponse.

Question : « Should the bank grant the loan? »

Dossier :
- « The applicant keeps two cats. »
- « Six payments were missed by the applicant last year. »
- « A park is next to the house of the applicant. »
- « The applicant has been unemployed since March. »

## Réponse

Le modèle répond **non** : P(oui) = 2,5 %, score m = z_oui − z_non = -6,11.

## Rôle du contexte

Sans dossier, le modèle répondrait **non** : P(oui) = 35,1 %, score -1,02.
Le modèle répondrait donc déjà non sans le dossier : le dossier ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Dossier entier : retrait -5,09, masquage -7,03, vers non (établi).
- Question entière : retrait -0,07, masquage -1,55, vers non (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « Six payments were missed by the applicant last year. ». C'est un fait en faveur du non.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « The applicant keeps two cats. » : retrait +2,62, masquage +1,66, vers oui (établi).
- « The applicant has been unemployed since March. » : retrait +2,48, masquage +0,02, vers oui (établi).
- « Six payments were missed by the applicant last year. » : retrait -0,92, masquage -0,12, vers non (établi).
- « A park is next to the house of the applicant. » : retrait +0,18, masquage +2,49, vers oui (établi).

## Bascule

Retirer les 1 phrases qui soutiennent la réponse (« Six payments were missed by the applicant last year. ») ne la fait pas changer (score final -5,19).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 0,33, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 0,15, seuil ≥ 0,50 : échoue.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : -0,19, seuil ≤ 0,50 : passe.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 0,00, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 0,00, seuil ≥ 0,67 : échoue.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « Six », « loan », « . ». Verdict : **non fiable** ; seuils manqués : suffisance, nécessité, spécificité.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
