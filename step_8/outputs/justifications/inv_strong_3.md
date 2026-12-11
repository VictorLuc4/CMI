# inv_strong_3

**Explication non fiable.** Seuils manqués : nécessité. La phrase citée est celle qui a le plus fait bouger le score du modèle, mais elle n'est pas établie comme la cause de sa réponse.

Question : « Should we put money into company A? »

Dossier :
- « The boss of company A is a keen sailor. »
- « Company A carries zero debt. »
- « The offices of the company are painted blue. »
- « Sales at company A doubled over the past year. »

## Réponse

Le modèle répond **non** : P(oui) = 23,8 %, score m = z_oui − z_non = -1,93.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 94,9 %, score +4,87.
Le dossier fait donc basculer la réponse.

- Dossier entier : retrait -6,81, masquage -0,42, vers non (établi).
- Question entière : retrait +5,45, masquage +5,58, vers oui (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « The boss of company A is a keen sailor. ». C'est un fait sans rapport avec la question.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « Sales at company A doubled over the past year. » : retrait +3,34, masquage -0,43, vers oui (incertain).
- « The offices of the company are painted blue. » : retrait +2,90, masquage +3,79, vers oui (établi).
- « Company A carries zero debt. » : retrait +2,19, masquage +2,41, vers oui (établi).
- « The boss of company A is a keen sailor. » : retrait -0,41, masquage -3,09, vers non (établi).

## Bascule

Retirer les 1 phrases qui soutiennent la réponse (« The boss of company A is a keen sailor. ») ne la fait pas changer (score final -1,53).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 2,59, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 0,21, seuil ≥ 0,50 : échoue.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : -5,37, seuil ≤ 0,50 : passe.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 1,00, seuil ≥ 0,50 : passe.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « . », « sailor », « . ». Verdict : **non fiable** ; seuils manqués : suffisance, spécificité.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
