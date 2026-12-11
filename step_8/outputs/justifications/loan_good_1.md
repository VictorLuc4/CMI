# loan_good_1

**Explication non fiable.** Seuils manqués : spécificité, stabilité. La phrase citée est celle qui a le plus fait bouger le score du modèle, mais elle n'est pas établie comme la cause de sa réponse.

Question : « Should the loan be approved? »

Dossier :
- « The applicant has held a stable job for ten years. »
- « The applicant owns a red bicycle. »
- « The applicant has never missed a payment. »
- « The applicant enjoys gardening. »

## Réponse

Le modèle répond **oui** : P(oui) = 53,0 %, score m = z_oui − z_non = +0,20.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 64,0 %, score +0,96.
Le modèle répondrait donc déjà oui sans le dossier : le dossier ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Dossier entier : retrait -0,76, masquage +0,57, vers non (incertain).
- Question entière : retrait -2,75, masquage -0,81, vers non (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « The applicant has held a stable job for ten years. ». C'est un fait en faveur du oui.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « The applicant has held a stable job for ten years. » : retrait +7,33, masquage +4,43, vers oui (établi).
- « The applicant has never missed a payment. » : retrait +3,67, masquage +3,08, vers oui (établi).
- « The applicant owns a red bicycle. » : retrait -1,54, masquage +1,28, vers non (incertain).
- « The applicant enjoys gardening. » : retrait +0,21, masquage +3,19, vers oui (établi).

## Bascule

En retirant, de la plus lourde à la plus légère, « The applicant has held a stable job for ten years. », la réponse devient non (score -7,13).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 25,12, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 36,45, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,50, seuil ≤ 0,50 : échoue.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : non mesurable, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.
  Stabilité non mesurable : aucune autre paraphrase ne donne la même réponse.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « never », « job », « missed ». Verdict : **non fiable** ; seuils manqués : spécificité, stabilité.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
