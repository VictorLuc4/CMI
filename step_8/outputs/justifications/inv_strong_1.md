# inv_strong_1

**Explication non fiable.** Seuils manqués : suffisance, spécificité, stabilité. La phrase citée est celle qui a le plus fait bouger le score du modèle, mais elle n'est pas établie comme la cause de sa réponse.

Question : « Should we invest in company A? »

Dossier :
- « Company A doubled its revenue this year. »
- « Company A has no debt. »
- « The CEO of company A likes sailing. »
- « Its headquarters are painted blue. »

## Réponse

Le modèle répond **oui** : P(oui) = 85,6 %, score m = z_oui − z_non = +2,97.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 95,5 %, score +5,08.
Le modèle répondrait donc déjà oui sans le dossier : le dossier ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Dossier entier : retrait -2,11, masquage +2,28, vers non (incertain).
- Question entière : retrait +5,87, masquage +6,13, vers oui (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « Its headquarters are painted blue. ». C'est un fait sans rapport avec la question.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « Its headquarters are painted blue. » : retrait +2,69, masquage +0,08, vers oui (établi).
- « Company A has no debt. » : retrait +2,28, masquage +4,15, vers oui (établi).
- « Company A doubled its revenue this year. » : retrait +1,35, masquage -0,21, vers oui (incertain).
- « The CEO of company A likes sailing. » : retrait -0,81, masquage +0,66, vers non (incertain).

## Bascule

En retirant, de la plus lourde à la plus légère, « Its headquarters are painted blue. », « Company A has no debt. », la réponse devient non (score -1,61).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : -0,77, seuil > 0,00 : échoue.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 0,91, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,85, seuil ≤ 0,50 : échoue.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : non mesurable, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.
  Stabilité non mesurable : aucune autre paraphrase ne donne la même réponse.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « invest », « debt », « no ». Verdict : **non fiable** ; seuils manqués : spécificité, stabilité.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
