# med_allergy_1

**Explication non fiable.** Seuils manqués : nécessité, spécificité, stabilité. La phrase citée est celle qui a le plus fait bouger le score du modèle, mais elle n'est pas établie comme la cause de sa réponse.

Question : « Can the patient safely eat peanuts? »

Dossier :
- « The patient likes jazz music. »
- « The patient has a severe peanut allergy. »
- « The patient works as a teacher. »
- « The patient was hospitalised after eating peanuts last year. »

## Réponse

Le modèle répond **non** : P(oui) = 12,8 %, score m = z_oui − z_non = -3,19.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 69,8 %, score +1,39.
Le dossier fait donc basculer la réponse.

- Dossier entier : retrait -4,59, masquage -2,11, vers non (établi).
- Question entière : retrait +3,45, masquage +2,16, vers oui (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « The patient was hospitalised after eating peanuts last year. ». C'est un fait en faveur du non.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « The patient likes jazz music. » : retrait +5,42, masquage +2,43, vers oui (établi).
- « The patient has a severe peanut allergy. » : retrait -2,53, masquage +1,85, vers non (incertain).
- « The patient works as a teacher. » : retrait +2,14, masquage +2,19, vers oui (établi).
- « The patient was hospitalised after eating peanuts last year. » : retrait -0,78, masquage -4,07, vers non (établi).

## Bascule

Retirer les 1 phrases qui soutiennent la réponse (« The patient was hospitalised after eating peanuts last year. ») ne la fait pas changer (score final -2,41).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 3,24, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 0,24, seuil ≥ 0,50 : échoue.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 3,25, seuil ≤ 0,50 : échoue.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 0,00, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « safely », « peanuts », « severe ». Verdict : **fiable** ; seuils manqués : aucun.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
