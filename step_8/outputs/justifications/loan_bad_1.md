# loan_bad_1

**Explication non fiable.** Seuils manqués : suffisance, nécessité, stabilité. La phrase citée est celle qui a le plus fait bouger le score du modèle, mais elle n'est pas établie comme la cause de sa réponse.

Question : « Should the loan be approved? »

Dossier :
- « The applicant missed six payments last year. »
- « The applicant has two cats. »
- « The applicant lost their job in March. »
- « The applicant lives near a park. »

## Réponse

Le modèle répond **non** : P(oui) = 2,5 %, score m = z_oui − z_non = -6,11.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 64,0 %, score +0,96.
Le dossier fait donc basculer la réponse.

- Dossier entier : retrait -7,07, masquage -5,70, vers non (établi).
- Question entière : retrait +0,67, masquage -3,20, vers oui (incertain).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « The applicant lost their job in March. ». C'est un fait en faveur du non.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « The applicant has two cats. » : retrait +4,67, masquage +2,48, vers oui (établi).
- « The applicant missed six payments last year. » : retrait +3,81, masquage +1,86, vers oui (établi).
- « The applicant lives near a park. » : retrait +3,45, masquage -0,11, vers oui (incertain).
- « The applicant lost their job in March. » : retrait -2,43, masquage -0,65, vers non (établi).

## Bascule

Retirer les 1 phrases qui soutiennent la réponse (« The applicant lost their job in March. ») ne la fait pas changer (score final -3,68).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : -0,76, seuil > 0,00 : échoue.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 0,40, seuil ≥ 0,50 : échoue.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : -1,42, seuil ≤ 0,50 : passe.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 0,00, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « . », « ? », « applicant ». Verdict : **non fiable** ; seuils manqués : stabilité.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
