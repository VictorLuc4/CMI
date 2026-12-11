# inv_loss_1

**Explication non fiable.** Seuils manqués : suffisance, stabilité. La phrase citée est celle qui a le plus fait bouger le score du modèle, mais elle n'est pas établie comme la cause de sa réponse.

Question : « Should we invest in company C? »

Dossier :
- « Company C has lost money every year for a decade. »
- « Company C sponsors a local football team. »
- « Its chief executive resigned last month. »
- « Its employees wear grey uniforms. »

## Réponse

Le modèle répond **oui** : P(oui) = 81,6 %, score m = z_oui − z_non = +2,49.

## Rôle du contexte

Sans dossier, le modèle répondrait **non** : P(oui) = 16,1 %, score -2,75.
Le dossier fait donc basculer la réponse.

- Dossier entier : retrait +5,24, masquage +5,80, vers oui (établi).
- Question entière : retrait +4,34, masquage +4,97, vers oui (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « Its employees wear grey uniforms. ». C'est un fait sans rapport avec la question.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « Its employees wear grey uniforms. » : retrait +1,76, masquage +0,56, vers oui (établi).
- « Its chief executive resigned last month. » : retrait +0,87, masquage +1,86, vers oui (établi).
- « Company C has lost money every year for a decade. » : retrait -0,58, masquage +1,20, vers non (incertain).
- « Company C sponsors a local football team. » : retrait +0,12, masquage +3,12, vers oui (établi).

## Bascule

En retirant, de la plus lourde à la plus légère, « Its employees wear grey uniforms. », « Its chief executive resigned last month. », la réponse devient non (score -1,63).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : -1,93, seuil > 0,00 : échoue.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 0,71, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,49, seuil ≤ 0,50 : passe.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : non mesurable, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.
  Stabilité non mesurable : aucune autre paraphrase ne donne la même réponse.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « company », « C », « ? ». Verdict : **non fiable** ; seuils manqués : suffisance, stabilité.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
