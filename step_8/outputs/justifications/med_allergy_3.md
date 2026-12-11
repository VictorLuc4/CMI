# med_allergy_3

**Explication non fiable.** Seuils manqués : nécessité, spécificité. La phrase citée est celle qui a le plus fait bouger le score du modèle, mais elle n'est pas établie comme la cause de sa réponse.

Question : « Can the patient safely eat peanuts? »

Dossier :
- « The patient is a teacher. »
- « After eating peanuts last year, the patient ended up in hospital. »
- « The patient enjoys listening to jazz. »
- « The patient suffers from a strong allergy to peanuts. »

## Réponse

Le modèle répond **non** : P(oui) = 1,5 %, score m = z_oui − z_non = -6,98.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 69,8 %, score +1,39.
Le dossier fait donc basculer la réponse.

- Dossier entier : retrait -8,37, masquage -5,03, vers non (établi).
- Question entière : retrait -5,68, masquage -2,83, vers non (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « The patient suffers from a strong allergy to peanuts. ». C'est un fait en faveur du non.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « The patient suffers from a strong allergy to peanuts. » : retrait -3,25, masquage -5,11, vers non (établi).
- « After eating peanuts last year, the patient ended up in hospital. » : retrait -3,15, masquage -3,56, vers non (établi).
- « The patient is a teacher. » : retrait +1,19, masquage -2,22, vers oui (incertain).
- « The patient enjoys listening to jazz. » : retrait +1,08, masquage +1,05, vers oui (établi).

## Bascule

Retirer les 2 phrases qui soutiennent la réponse (« The patient suffers from a strong allergy to peanuts. », « After eating peanuts last year, the patient ended up in hospital. ») ne la fait pas changer (score final -3,88).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 0,72, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 0,47, seuil ≥ 0,50 : échoue.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,97, seuil ≤ 0,50 : échoue.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 0,50, seuil ≥ 0,50 : passe.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « safely », « peanuts », « suffers ». Verdict : **non fiable** ; seuils manqués : suffisance.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
