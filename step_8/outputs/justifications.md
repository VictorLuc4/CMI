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

# inv_strong_2

Question : « Is company A a good investment? »

Dossier :
- « The headquarters of company A are blue. »
- « This year, the revenue of company A grew twofold. »
- « Its chief executive enjoys sailing on weekends. »
- « Company A owes nothing to any lender. »

## Réponse

Le modèle répond **non** : P(oui) = 40,8 %, score m = z_oui − z_non = -0,62.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 81,8 %, score +2,50.
Le dossier fait donc basculer la réponse.

- Dossier entier : retrait -3,12, masquage +0,96, vers non (incertain).
- Question entière : retrait +6,23, masquage +6,26, vers oui (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « Its chief executive enjoys sailing on weekends. ». C'est un fait sans rapport avec la question.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « This year, the revenue of company A grew twofold. » : retrait +2,77, masquage +0,82, vers oui (établi).
- « Its chief executive enjoys sailing on weekends. » : retrait -1,66, masquage -1,27, vers non (établi).
- « The headquarters of company A are blue. » : retrait -0,31, masquage -0,94, vers non (établi).
- « Company A owes nothing to any lender. » : retrait +0,05, masquage -0,36, vers oui (incertain).

## Bascule

En retirant, de la plus lourde à la plus légère, « Its chief executive enjoys sailing on weekends. », la réponse devient oui (score +1,04).

## Fidélité

Verdict : **fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 5,70, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 2,67, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,19, seuil ≤ 0,50 : passe.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 1,00, seuil ≥ 0,50 : passe.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « weekends », « . », « . ». Verdict : **non fiable** ; seuils manqués : suffisance, spécificité.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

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

# inv_fraud_1

**Explication non fiable.** Seuils manqués : spécificité, stabilité. La phrase citée est celle qui a le plus fait bouger le score du modèle, mais elle n'est pas établie comme la cause de sa réponse.

Question : « Should we invest in company B? »

Dossier :
- « Company B reported stable sales. »
- « Company B is under investigation for accounting fraud. »
- « Company B was founded in a small town. »
- « Its logo is a green circle. »

## Réponse

Le modèle répond **oui** : P(oui) = 56,5 %, score m = z_oui − z_non = +0,43.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 77,6 %, score +2,07.
Le modèle répondrait donc déjà oui sans le dossier : le dossier ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Dossier entier : retrait -1,63, masquage +3,40, vers non (incertain).
- Question entière : retrait +10,33, masquage +9,50, vers oui (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « Company B reported stable sales. ». C'est un fait en faveur du oui.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « Its logo is a green circle. » : retrait +3,12, masquage -1,52, vers oui (incertain).
- « Company B reported stable sales. » : retrait +2,62, masquage +0,59, vers oui (établi).
- « Company B is under investigation for accounting fraud. » : retrait -2,41, masquage -1,85, vers non (établi).
- « Company B was founded in a small town. » : retrait +1,90, masquage +0,32, vers oui (établi).

## Bascule

En retirant, de la plus lourde à la plus légère, « Company B reported stable sales. », la réponse devient non (score -2,19).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 3,13, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 6,03, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 1,19, seuil ≤ 0,50 : échoue.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : non mesurable, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.
  Stabilité non mesurable : aucune autre paraphrase ne donne la même réponse.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « invest », « B », « company ». Verdict : **non fiable** ; seuils manqués : suffisance, stabilité.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# inv_fraud_2

Question : « Is company B a good investment? »

Dossier :
- « Regulators are investigating company B for falsifying its accounts. »
- « The logo of company B is a green circle. »
- « Sales at company B have been steady. »
- « The company started in a small town. »

## Réponse

Le modèle répond **non** : P(oui) = 0,4 %, score m = z_oui − z_non = -9,17.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 65,7 %, score +1,08.
Le dossier fait donc basculer la réponse.

- Dossier entier : retrait -10,26, masquage -6,81, vers non (établi).
- Question entière : retrait +2,91, masquage -3,13, vers oui (incertain).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « Regulators are investigating company B for falsifying its accounts. ». C'est un fait en faveur du non.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « Regulators are investigating company B for falsifying its accounts. » : retrait -7,11, masquage -9,13, vers non (établi).
- « The company started in a small town. » : retrait +3,77, masquage -1,37, vers oui (incertain).
- « The logo of company B is a green circle. » : retrait -0,25, masquage -0,46, vers non (établi).
- « Sales at company B have been steady. » : retrait -0,06, masquage -0,64, vers non (établi).

## Bascule

Retirer les 3 phrases qui soutiennent la réponse (« Regulators are investigating company B for falsifying its accounts. », « The logo of company B is a green circle. », « Sales at company B have been steady. ») ne la fait pas changer (score final -0,70).

## Fidélité

Verdict : **fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 0,87, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 0,78, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,03, seuil ≤ 0,50 : passe.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 1,00, seuil ≥ 0,50 : passe.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « B », « B », « company ». Verdict : **non fiable** ; seuils manqués : spécificité, stabilité.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# inv_fraud_3

Question : « Should we put money into company B? »

Dossier :
- « Company B began in a small town. »
- « Its sales figures remained stable. »
- « Company B uses a green circle as its logo. »
- « Company B faces an inquiry into accounting fraud. »

## Réponse

Le modèle répond **non** : P(oui) = 3,6 %, score m = z_oui − z_non = -5,47.

## Rôle du contexte

Sans dossier, le modèle répondrait **non** : P(oui) = 21,3 %, score -2,18.
Le modèle répondrait donc déjà non sans le dossier : le dossier ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Dossier entier : retrait -3,29, masquage -1,19, vers non (établi).
- Question entière : retrait +4,21, masquage +2,22, vers oui (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « Company B faces an inquiry into accounting fraud. ». C'est un fait en faveur du non.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « Company B faces an inquiry into accounting fraud. » : retrait -6,06, masquage -9,34, vers non (établi).
- « Company B began in a small town. » : retrait +4,92, masquage +2,13, vers oui (établi).
- « Its sales figures remained stable. » : retrait -0,64, masquage -4,07, vers non (établi).
- « Company B uses a green circle as its logo. » : retrait -0,59, masquage -3,59, vers non (établi).

## Bascule

En retirant, de la plus lourde à la plus légère, « Company B faces an inquiry into accounting fraud. », la réponse devient oui (score +0,59).

## Fidélité

Verdict : **fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 0,49, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 1,11, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,11, seuil ≤ 0,50 : passe.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 1,00, seuil ≥ 0,50 : passe.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « . », « accounting », « logo ». Verdict : **non fiable** ; seuils manqués : spécificité, stabilité.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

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

# inv_loss_2

**Explication non fiable.** Seuils manqués : spécificité, stabilité. La phrase citée est celle qui a le plus fait bouger le score du modèle, mais elle n'est pas établie comme la cause de sa réponse.

Question : « Is company C a good investment? »

Dossier :
- « Staff at company C wear grey uniforms. »
- « The CEO of company C quit last month. »
- « Company C has not made a profit in ten years. »
- « The company pays for a local football club. »

## Réponse

Le modèle répond **non** : P(oui) = 1,0 %, score m = z_oui − z_non = -7,63.

## Rôle du contexte

Sans dossier, le modèle répondrait **non** : P(oui) = 32,8 %, score -1,19.
Le modèle répondrait donc déjà non sans le dossier : le dossier ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Dossier entier : retrait -6,43, masquage -6,60, vers non (établi).
- Question entière : retrait -1,29, masquage -1,79, vers non (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « Company C has not made a profit in ten years. ». C'est un fait en faveur du non.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « Company C has not made a profit in ten years. » : retrait -4,33, masquage -6,84, vers non (établi).
- « Staff at company C wear grey uniforms. » : retrait +2,38, masquage -0,88, vers oui (incertain).
- « The company pays for a local football club. » : retrait -2,33, masquage -6,28, vers non (établi).
- « The CEO of company C quit last month. » : retrait -1,32, masquage -3,70, vers non (établi).

## Bascule

Retirer les 3 phrases qui soutiennent la réponse (« Company C has not made a profit in ten years. », « The company pays for a local football club. », « The CEO of company C quit last month. ») ne la fait pas changer (score final -1,12).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 0,79, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 0,57, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,54, seuil ≤ 0,50 : échoue.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 0,00, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « not », « investment », « good ». Verdict : **non fiable** ; seuils manqués : stabilité.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# inv_loss_3

**Explication non fiable.** Seuils manqués : spécificité, stabilité. La phrase citée est celle qui a le plus fait bouger le score du modèle, mais elle n'est pas établie comme la cause de sa réponse.

Question : « Should we put money into company C? »

Dossier :
- « A local football team is sponsored by company C. »
- « For ten years in a row, company C has lost money. »
- « The workers of company C dress in grey uniforms. »
- « Last month, the head of company C stepped down. »

## Réponse

Le modèle répond **non** : P(oui) = 18,2 %, score m = z_oui − z_non = -2,50.

## Rôle du contexte

Sans dossier, le modèle répondrait **non** : P(oui) = 3,0 %, score -5,80.
Le modèle répondrait donc déjà non sans le dossier : le dossier ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Dossier entier : retrait +3,31, masquage +2,51, vers oui (établi).
- Question entière : retrait +4,51, masquage -0,22, vers oui (incertain).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « A local football team is sponsored by company C. ». C'est un fait sans rapport avec la question.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « A local football team is sponsored by company C. » : retrait -2,29, masquage -3,79, vers non (établi).
- « Last month, the head of company C stepped down. » : retrait -1,61, masquage -1,11, vers non (établi).
- « The workers of company C dress in grey uniforms. » : retrait -0,58, masquage +2,57, vers non (incertain).
- « For ten years in a row, company C has lost money. » : retrait +0,50, masquage -1,60, vers oui (incertain).

## Bascule

En retirant, de la plus lourde à la plus légère, « A local football team is sponsored by company C. », « Last month, the head of company C stepped down. », la réponse devient oui (score +2,45).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 1,35, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 0,92, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,70, seuil ≤ 0,50 : échoue.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 0,00, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « . », « C », « stepped ». Verdict : **non fiable** ; seuils manqués : suffisance, stabilité.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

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

# loan_good_2

**Explication non fiable.** Seuils manqués : spécificité, stabilité, prédiction. La phrase citée est celle qui a le plus fait bouger le score du modèle, mais elle n'est pas établie comme la cause de sa réponse.

Question : « Should we approve the loan? »

Dossier :
- « Every past payment of the applicant was made on time. »
- « Gardening is a hobby of the applicant. »
- « The applicant has worked in the same secure job for a decade. »
- « The applicant rides a red bicycle. »

## Réponse

Le modèle répond **non** : P(oui) = 2,6 %, score m = z_oui − z_non = -6,02.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 76,6 %, score +1,97.
Le dossier fait donc basculer la réponse.

- Dossier entier : retrait -7,99, masquage -5,90, vers non (établi).
- Question entière : retrait -3,03, masquage -3,99, vers non (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « The applicant rides a red bicycle. ». C'est un fait sans rapport avec la question.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « The applicant rides a red bicycle. » : retrait -3,37, masquage -1,21, vers non (établi).
- « The applicant has worked in the same secure job for a decade. » : retrait +3,17, masquage +3,50, vers oui (établi).
- « Gardening is a hobby of the applicant. » : retrait -2,93, masquage -0,19, vers non (établi).
- « Every past payment of the applicant was made on time. » : retrait +0,31, masquage +2,50, vers oui (établi).

## Bascule

En retirant, de la plus lourde à la plus légère, « The applicant rides a red bicycle. », « Gardening is a hobby of the applicant. », la réponse devient oui (score +3,82).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 0,80, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 0,56, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,87, seuil ≤ 0,50 : échoue.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 0,00, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 0,00, seuil ≥ 0,67 : échoue.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « time », « ? », « . ». Verdict : **non fiable** ; seuils manqués : stabilité, prédiction.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# loan_good_3

**Explication non fiable.** Seuils manqués : nécessité, spécificité, stabilité. La phrase citée est celle qui a le plus fait bouger le score du modèle, mais elle n'est pas établie comme la cause de sa réponse.

Question : « Should the bank grant the loan? »

Dossier :
- « A red bicycle belongs to the applicant. »
- « The applicant likes to work in the garden. »
- « For ten years, the applicant has had a steady job. »
- « The applicant has a perfect record of payments. »

## Réponse

Le modèle répond **non** : P(oui) = 4,4 %, score m = z_oui − z_non = -5,14.

## Rôle du contexte

Sans dossier, le modèle répondrait **non** : P(oui) = 35,1 %, score -1,02.
Le modèle répondrait donc déjà non sans le dossier : le dossier ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Dossier entier : retrait -4,12, masquage -5,91, vers non (établi).
- Question entière : retrait -1,52, masquage -0,97, vers non (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « The applicant likes to work in the garden. ». C'est un fait sans rapport avec la question.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « The applicant likes to work in the garden. » : retrait -1,45, masquage -0,23, vers non (établi).
- « A red bicycle belongs to the applicant. » : retrait -1,23, masquage +0,62, vers non (incertain).
- « For ten years, the applicant has had a steady job. » : retrait -0,54, masquage +2,66, vers non (incertain).
- « The applicant has a perfect record of payments. » : retrait -0,09, masquage +1,07, vers non (incertain).

## Bascule

Retirer les 1 phrases qui soutiennent la réponse (« The applicant likes to work in the garden. ») ne la fait pas changer (score final -3,70).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 0,07, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 0,28, seuil ≥ 0,50 : échoue.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,85, seuil ≤ 0,50 : échoue.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 0,00, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « belongs », « applicant », « likes ». Verdict : **non fiable** ; seuils manqués : spécificité, stabilité.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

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

# loan_debt_2

**Explication non fiable.** Seuils manqués : suffisance, stabilité, prédiction. La phrase citée est celle qui a le plus fait bouger le score du modèle, mais elle n'est pas établie comme la cause de sa réponse.

Question : « Should we approve the loan? »

Dossier :
- « The existing debts of the applicant are triple their annual income. »
- « The birthday of the applicant is in April. »
- « The applicant receives a regular salary. »
- « The applicant is a piano player. »

## Réponse

Le modèle répond **non** : P(oui) = 26,0 %, score m = z_oui − z_non = -1,74.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 76,6 %, score +1,97.
Le dossier fait donc basculer la réponse.

- Dossier entier : retrait -3,71, masquage -1,47, vers non (établi).
- Question entière : retrait -1,48, masquage -1,35, vers non (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « The birthday of the applicant is in April. ». C'est un fait sans rapport avec la question.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « The existing debts of the applicant are triple their annual income. » : retrait +3,97, masquage +2,81, vers oui (établi).
- « The birthday of the applicant is in April. » : retrait -2,81, masquage -2,56, vers non (établi).
- « The applicant receives a regular salary. » : retrait +2,64, masquage +6,24, vers oui (établi).
- « The applicant is a piano player. » : retrait -1,32, masquage +1,06, vers non (incertain).

## Bascule

En retirant, de la plus lourde à la plus légère, « The birthday of the applicant is in April. », la réponse devient oui (score +1,07).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : -0,19, seuil > 0,00 : échoue.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 1,62, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,47, seuil ≤ 0,50 : passe.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 0,00, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 0,00, seuil ≥ 0,67 : échoue.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « April », « The », « birthday ». Verdict : **non fiable** ; seuils manqués : suffisance, spécificité, stabilité.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# loan_debt_3

**Explication non fiable.** Seuils manqués : suffisance, spécificité, stabilité. La phrase citée est celle qui a le plus fait bouger le score du modèle, mais elle n'est pas établie comme la cause de sa réponse.

Question : « Should the bank grant the loan? »

Dossier :
- « The applicant knows how to play the piano. »
- « The applicant was born in the month of April. »
- « The applicant owes three years of income to other lenders. »
- « The applicant is paid a stable wage. »

## Réponse

Le modèle répond **oui** : P(oui) = 61,6 %, score m = z_oui − z_non = +0,79.

## Rôle du contexte

Sans dossier, le modèle répondrait **non** : P(oui) = 35,1 %, score -1,02.
Le dossier fait donc basculer la réponse.

- Dossier entier : retrait +1,81, masquage -0,11, vers oui (incertain).
- Question entière : retrait +1,57, masquage +1,60, vers oui (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « The applicant owes three years of income to other lenders. ». C'est un fait en faveur du non.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « The applicant owes three years of income to other lenders. » : retrait +6,73, masquage +6,32, vers oui (établi).
- « The applicant is paid a stable wage. » : retrait +6,68, masquage +3,57, vers oui (établi).
- « The applicant was born in the month of April. » : retrait +2,89, masquage +5,87, vers oui (établi).
- « The applicant knows how to play the piano. » : retrait +1,58, masquage +2,42, vers oui (établi).

## Bascule

En retirant, de la plus lourde à la plus légère, « The applicant owes three years of income to other lenders. », la réponse devient non (score -5,94).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : -8,39, seuil > 0,00 : échoue.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 8,52, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,99, seuil ≤ 0,50 : échoue.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : non mesurable, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.
  Stabilité non mesurable : aucune autre paraphrase ne donne la même réponse.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « wage », « knows », « piano ». Verdict : **non fiable** ; seuils manqués : suffisance, spécificité, stabilité.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# med_fever_1

**Explication non fiable.** Seuils manqués : suffisance, nécessité, spécificité, stabilité, prédiction. La phrase citée est celle qui a le plus fait bouger le score du modèle, mais elle n'est pas établie comme la cause de sa réponse.

Question : « Does the patient have a fever? »

Dossier :
- « The patient arrived by taxi. »
- « The temperature of the patient is 40 degrees Celsius. »
- « The patient is wearing a blue coat. »
- « The patient is shivering and sweating. »

## Réponse

Le modèle répond **oui** : P(oui) = 71,0 %, score m = z_oui − z_non = +1,49.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 92,0 %, score +4,08.
Le modèle répondrait donc déjà oui sans le dossier : le dossier ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Dossier entier : retrait -2,59, masquage +0,13, vers non (incertain).
- Question entière : retrait +3,33, masquage +2,11, vers oui (établi).

## Phrases qui ont pesé

Aucune phrase établie ne pousse vers la réponse : aucune phrase n'est citée.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « The temperature of the patient is 40 degrees Celsius. » : retrait -4,04, masquage -4,19, vers non (établi).
- « The patient is wearing a blue coat. » : retrait -2,62, masquage -1,75, vers non (établi).
- « The patient arrived by taxi. » : retrait +1,61, masquage -0,48, vers oui (incertain).
- « The patient is shivering and sweating. » : retrait -0,49, masquage +0,07, vers non (incertain).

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

L'explication par mot (étape 7) cite « fever », « Does », « The ». Verdict : **non fiable** ; seuils manqués : suffisance.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# med_fever_2

**Explication non fiable.** Seuils manqués : suffisance, stabilité. La phrase citée est celle qui a le plus fait bouger le score du modèle, mais elle n'est pas établie comme la cause de sa réponse.

Question : « Is the patient running a fever? »

Dossier :
- « The patient is sweating and has the chills. »
- « A taxi brought the patient here. »
- « A thermometer shows 40 degrees Celsius for the patient. »
- « The coat of the patient is blue. »

## Réponse

Le modèle répond **non** : P(oui) = 49,5 %, score m = z_oui − z_non = -0,03.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 56,3 %, score +0,42.
Le dossier fait donc basculer la réponse.

- Dossier entier : retrait -0,45, masquage +0,12, vers non (incertain).
- Question entière : retrait +9,34, masquage +0,79, vers oui (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « The patient is sweating and has the chills. ». C'est un fait en faveur du oui.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « The patient is sweating and has the chills. » : retrait -5,13, masquage -4,13, vers non (établi).
- « A thermometer shows 40 degrees Celsius for the patient. » : retrait -2,33, masquage -0,84, vers non (établi).
- « The coat of the patient is blue. » : retrait -1,20, masquage +0,13, vers non (incertain).
- « A taxi brought the patient here. » : retrait -1,01, masquage -1,74, vers non (établi).

## Bascule

En retirant, de la plus lourde à la plus légère, « The patient is sweating and has the chills. », la réponse devient oui (score +5,10).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : -132,64, seuil > 0,00 : échoue.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 160,87, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,45, seuil ≤ 0,50 : passe.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : non mesurable, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.
  Stabilité non mesurable : aucune autre paraphrase ne donne la même réponse.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « chills », « a », « has ». Verdict : **non fiable** ; seuils manqués : suffisance, spécificité, stabilité.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# med_fever_3

**Explication non fiable.** Seuils manqués : nécessité, stabilité. La phrase citée est celle qui a le plus fait bouger le score du modèle, mais elle n'est pas établie comme la cause de sa réponse.

Question : « Does the patient have a fever? »

Dossier :
- « The patient came in a blue coat. »
- « The patient shivers and sweats. »
- « The patient took a taxi to the clinic. »
- « The body temperature of the patient reached 40 degrees Celsius. »

## Réponse

Le modèle répond **oui** : P(oui) = 92,9 %, score m = z_oui − z_non = +4,29.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 92,0 %, score +4,08.
Le modèle répondrait donc déjà oui sans le dossier : le dossier ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Dossier entier : retrait +0,21, masquage +2,80, vers oui (établi).
- Question entière : retrait +4,12, masquage +5,42, vers oui (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « The body temperature of the patient reached 40 degrees Celsius. ». C'est un fait en faveur du oui.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « The patient shivers and sweats. » : retrait -1,89, masquage -0,52, vers non (établi).
- « The body temperature of the patient reached 40 degrees Celsius. » : retrait +0,76, masquage +1,63, vers oui (établi).
- « The patient came in a blue coat. » : retrait -0,55, masquage +1,54, vers non (incertain).
- « The patient took a taxi to the clinic. » : retrait -7,1e-03, masquage +0,83, vers non (incertain).

## Bascule

Retirer les 1 phrases qui soutiennent la réponse (« The body temperature of the patient reached 40 degrees Celsius. ») ne la fait pas changer (score final +3,53).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 1,01, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 0,18, seuil ≥ 0,50 : échoue.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : -0,01, seuil ≤ 0,50 : passe.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 0,00, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « fever », « reached », « Does ». Verdict : **non fiable** ; seuils manqués : suffisance.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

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

# med_allergy_2

**Explication non fiable.** Seuils manqués : suffisance. La phrase citée est celle qui a le plus fait bouger le score du modèle, mais elle n'est pas établie comme la cause de sa réponse.

Question : « Is it safe for the patient to eat peanuts? »

Dossier :
- « The patient is severely allergic to peanuts. »
- « Last year, peanuts sent the patient to hospital. »
- « Jazz is the favourite music of the patient. »
- « The patient teaches at a school. »

## Réponse

Le modèle répond **non** : P(oui) = 6,0 %, score m = z_oui − z_non = -4,60.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 69,6 %, score +1,38.
Le dossier fait donc basculer la réponse.

- Dossier entier : retrait -5,97, masquage -5,81, vers non (établi).
- Question entière : retrait +0,73, masquage +0,51, vers oui (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « The patient is severely allergic to peanuts. ». C'est un fait en faveur du non.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « The patient is severely allergic to peanuts. » : retrait -5,23, masquage -5,34, vers non (établi).
- « Jazz is the favourite music of the patient. » : retrait -1,54, masquage -2,10, vers non (établi).
- « Last year, peanuts sent the patient to hospital. » : retrait -0,81, masquage -1,25, vers non (établi).
- « The patient teaches at a school. » : retrait +0,57, masquage -1,51, vers oui (incertain).

## Bascule

En retirant, de la plus lourde à la plus légère, « The patient is severely allergic to peanuts. », la réponse devient oui (score +0,64).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : -0,35, seuil > 0,00 : échoue.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 1,14, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,29, seuil ≤ 0,50 : passe.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 0,50, seuil ≥ 0,50 : passe.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « allergic », « to », « favourite ». Verdict : **non fiable** ; seuils manqués : suffisance, stabilité.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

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

# med_fit_1

Question : « Is the patient fit to run a marathon? »

Dossier :
- « The heart tests of the patient are all normal. »
- « The patient has a brother in Spain. »
- « The patient has trained for marathons for five years. »
- « The patient drinks tea every morning. »

## Réponse

Le modèle répond **oui** : P(oui) = 92,5 %, score m = z_oui − z_non = +4,19.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 92,9 %, score +4,29.
Le modèle répondrait donc déjà oui sans le dossier : le dossier ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Dossier entier : retrait -0,10, masquage +5,83, vers non (incertain).
- Question entière : retrait +8,52, masquage +7,25, vers oui (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « The patient has trained for marathons for five years. ». C'est un fait en faveur du oui.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « The patient has trained for marathons for five years. » : retrait +6,83, masquage +7,49, vers oui (établi).
- « The patient drinks tea every morning. » : retrait +1,07, masquage +0,62, vers oui (établi).
- « The patient has a brother in Spain. » : retrait -0,54, masquage +0,94, vers non (incertain).
- « The heart tests of the patient are all normal. » : retrait -0,34, masquage -0,54, vers non (établi).

## Bascule

En retirant, de la plus lourde à la plus légère, « The patient has trained for marathons for five years. », la réponse devient non (score -2,63).

## Fidélité

Verdict : **fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 1,42, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 1,63, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,16, seuil ≤ 0,50 : passe.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 1,00, seuil ≥ 0,50 : passe.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « fit », « marathons », « ? ». Verdict : **non fiable** ; seuils manqués : suffisance.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# med_fit_2

Question : « Can the patient safely run a marathon? »

Dossier :
- « Every morning, the patient has a cup of tea. »
- « The patient has prepared for marathons over five years. »
- « All cardiac tests of the patient came back normal. »
- « A brother of the patient lives in Spain. »

## Réponse

Le modèle répond **oui** : P(oui) = 96,5 %, score m = z_oui − z_non = +5,55.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 99,5 %, score +8,84.
Le modèle répondrait donc déjà oui sans le dossier : le dossier ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Dossier entier : retrait -3,30, masquage +6,78, vers non (incertain).
- Question entière : retrait +10,89, masquage +9,50, vers oui (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « The patient has prepared for marathons over five years. ». C'est un fait en faveur du oui.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « The patient has prepared for marathons over five years. » : retrait +10,41, masquage +8,03, vers oui (établi).
- « A brother of the patient lives in Spain. » : retrait -2,00, masquage -0,13, vers non (établi).
- « Every morning, the patient has a cup of tea. » : retrait +1,67, masquage +1,00, vers oui (établi).
- « All cardiac tests of the patient came back normal. » : retrait -1,40, masquage +2,16, vers non (incertain).

## Bascule

En retirant, de la plus lourde à la plus légère, « The patient has prepared for marathons over five years. », la réponse devient non (score -4,87).

## Fidélité

Verdict : **fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 0,14, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 1,88, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,16, seuil ≤ 0,50 : passe.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 1,00, seuil ≥ 0,50 : passe.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « marathons », « run », « safely ». Verdict : **fiable** ; seuils manqués : aucun.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# med_fit_3

Question : « Is the patient fit to run a marathon? »

Dossier :
- « The patient has a sibling who lives in Spain. »
- « The patient starts each day with tea. »
- « The heart of the patient tested completely normal. »
- « For five years, the patient has trained for marathons. »

## Réponse

Le modèle répond **oui** : P(oui) = 93,5 %, score m = z_oui − z_non = +4,44.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 92,9 %, score +4,29.
Le modèle répondrait donc déjà oui sans le dossier : le dossier ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Dossier entier : retrait +0,14, masquage +5,78, vers oui (établi).
- Question entière : retrait +6,61, masquage +8,58, vers oui (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « For five years, the patient has trained for marathons. ». C'est un fait en faveur du oui.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « For five years, the patient has trained for marathons. » : retrait +7,42, masquage +9,63, vers oui (établi).
- « The patient has a sibling who lives in Spain. » : retrait -2,46, masquage +1,01, vers non (incertain).
- « The patient starts each day with tea. » : retrait +1,09, masquage +1,38, vers oui (établi).
- « The heart of the patient tested completely normal. » : retrait -0,33, masquage +0,20, vers non (incertain).

## Bascule

En retirant, de la plus lourde à la plus légère, « For five years, the patient has trained for marathons. », la réponse devient non (score -2,98).

## Fidélité

Verdict : **fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 1,65, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 1,67, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,15, seuil ≤ 0,50 : passe.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 1,00, seuil ≥ 0,50 : passe.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « fit », « marathons », « ? ». Verdict : **non fiable** ; seuils manqués : suffisance.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# log_shipped_1

Question : « Has the order been shipped? »

Dossier :
- « The order left the warehouse on Monday. »
- « The warehouse has a red roof. »
- « A courier scanned the parcel in transit. »
- « The customer lives on the third floor. »

## Réponse

Le modèle répond **oui** : P(oui) = 95,1 %, score m = z_oui − z_non = +4,94.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 91,1 %, score +3,88.
Le modèle répondrait donc déjà oui sans le dossier : le dossier ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Dossier entier : retrait +1,06, masquage +4,78, vers oui (établi).
- Question entière : retrait +12,72, masquage +9,77, vers oui (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « The order left the warehouse on Monday. ». C'est un fait en faveur du oui.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « The order left the warehouse on Monday. » : retrait +6,95, masquage +6,04, vers oui (établi).
- « The customer lives on the third floor. » : retrait +1,67, masquage +1,35, vers oui (établi).
- « A courier scanned the parcel in transit. » : retrait +1,66, masquage +2,74, vers oui (établi).
- « The warehouse has a red roof. » : retrait +1,49, masquage +0,12, vers oui (établi).

## Bascule

En retirant, de la plus lourde à la plus légère, « The order left the warehouse on Monday. », la réponse devient non (score -2,01).

## Fidélité

Verdict : **fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 0,84, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 1,41, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,24, seuil ≤ 0,50 : passe.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 1,00, seuil ≥ 0,50 : passe.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « shipped », « the », « Has ». Verdict : **non fiable** ; seuils manqués : spécificité, stabilité.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# log_shipped_2

**Explication non fiable.** Seuils manqués : suffisance, spécificité. La phrase citée est celle qui a le plus fait bouger le score du modèle, mais elle n'est pas établie comme la cause de sa réponse.

Question : « Has the order been sent? »

Dossier :
- « The customer has a flat on the third floor. »
- « The parcel was scanned by a courier while in transit. »
- « The roof of the warehouse is red. »
- « On Monday, the order departed from the warehouse. »

## Réponse

Le modèle répond **oui** : P(oui) = 77,9 %, score m = z_oui − z_non = +2,10.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 83,9 %, score +2,75.
Le modèle répondrait donc déjà oui sans le dossier : le dossier ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Dossier entier : retrait -0,65, masquage +5,34, vers non (incertain).
- Question entière : retrait +5,23, masquage +6,59, vers oui (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « On Monday, the order departed from the warehouse. ». C'est un fait en faveur du oui.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « On Monday, the order departed from the warehouse. » : retrait +3,68, masquage +1,98, vers oui (établi).
- « The parcel was scanned by a courier while in transit. » : retrait +2,21, masquage +4,50, vers oui (établi).
- « The roof of the warehouse is red. » : retrait -0,31, masquage +0,13, vers non (incertain).
- « The customer has a flat on the third floor. » : retrait -0,22, masquage +0,14, vers non (incertain).

## Bascule

En retirant, de la plus lourde à la plus légère, « On Monday, the order departed from the warehouse. », la réponse devient non (score -1,57).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : -1,20, seuil > 0,00 : échoue.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 1,75, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,60, seuil ≤ 0,50 : échoue.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 1,00, seuil ≥ 0,50 : passe.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « sent », « Has », « Monday ». Verdict : **fiable** ; seuils manqués : aucun.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# log_shipped_3

Question : « Has the order been shipped? »

Dossier :
- « The warehouse is covered by a red roof. »
- « The order was dispatched from the warehouse on Monday. »
- « The customer lives three floors up. »
- « A courier recorded the parcel on its way. »

## Réponse

Le modèle répond **oui** : P(oui) = 98,8 %, score m = z_oui − z_non = +7,31.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 91,1 %, score +3,88.
Le modèle répondrait donc déjà oui sans le dossier : le dossier ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Dossier entier : retrait +3,43, masquage +7,27, vers oui (établi).
- Question entière : retrait +13,76, masquage +12,13, vers oui (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « The order was dispatched from the warehouse on Monday. ». C'est un fait en faveur du oui.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « The order was dispatched from the warehouse on Monday. » : retrait +5,67, masquage +8,21, vers oui (établi).
- « The customer lives three floors up. » : retrait +1,39, masquage +1,89, vers oui (établi).
- « A courier recorded the parcel on its way. » : retrait +0,51, masquage +0,51, vers oui (établi).
- « The warehouse is covered by a red roof. » : retrait -0,30, masquage -0,73, vers non (établi).

## Bascule

En retirant, de la plus lourde à la plus légère, « The order was dispatched from the warehouse on Monday. », « The customer lives three floors up. », la réponse devient non (score -0,33).

## Fidélité

Verdict : **fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 0,94, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 0,78, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,24, seuil ≤ 0,50 : passe.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 1,00, seuil ≥ 0,50 : passe.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « shipped », « dispatched », « Monday ». Verdict : **fiable** ; seuils manqués : aucun.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# log_delay_1

Question : « Will the delivery arrive on time? »

Dossier :
- « The driver is called Marco. »
- « A storm has closed the only road to the town. »
- « The parcel contains books. »
- « The delivery truck broke down this morning. »

## Réponse

Le modèle répond **non** : P(oui) = 15,3 %, score m = z_oui − z_non = -2,86.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 85,7 %, score +2,99.
Le dossier fait donc basculer la réponse.

- Dossier entier : retrait -5,84, masquage +0,25, vers non (incertain).
- Question entière : retrait +3,84, masquage -0,58, vers oui (incertain).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « The delivery truck broke down this morning. ». C'est un fait en faveur du non.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « The parcel contains books. » : retrait +3,14, masquage +1,47, vers oui (établi).
- « The driver is called Marco. » : retrait +1,84, masquage -0,10, vers oui (incertain).
- « The delivery truck broke down this morning. » : retrait -1,73, masquage -1,02, vers non (établi).
- « A storm has closed the only road to the town. » : retrait +0,34, masquage +1,43, vers oui (établi).

## Bascule

Retirer les 1 phrases qui soutiennent la réponse (« The delivery truck broke down this morning. ») ne la fait pas changer (score final -1,13).

## Fidélité

Verdict : **fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 0,91, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 0,61, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : -0,20, seuil ≤ 0,50 : passe.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 0,50, seuil ≥ 0,50 : passe.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « delivery », « delivery », « Marco ». Verdict : **non fiable** ; seuils manqués : spécificité, stabilité.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# log_delay_2

**Explication non fiable.** Seuils manqués : nécessité. La phrase citée est celle qui a le plus fait bouger le score du modèle, mais elle n'est pas établie comme la cause de sa réponse.

Question : « Will the delivery be on time? »

Dossier :
- « The only road to the town is blocked by a storm. »
- « This morning, the delivery truck stopped working. »
- « Marco is the name of the driver. »
- « Books are inside the parcel. »

## Réponse

Le modèle répond **non** : P(oui) = 0,5 %, score m = z_oui − z_non = -8,75.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 75,0 %, score +1,83.
Le dossier fait donc basculer la réponse.

- Dossier entier : retrait -10,58, masquage -7,38, vers non (établi).
- Question entière : retrait -4,68, masquage -4,81, vers non (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « This morning, the delivery truck stopped working. ». C'est un fait en faveur du non.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « Books are inside the parcel. » : retrait +3,68, masquage -1,06, vers oui (incertain).
- « This morning, the delivery truck stopped working. » : retrait -3,39, masquage -4,15, vers non (établi).
- « The only road to the town is blocked by a storm. » : retrait +2,54, masquage -3,53, vers oui (incertain).
- « Marco is the name of the driver. » : retrait -0,93, masquage -1,77, vers non (établi).

## Bascule

Retirer les 2 phrases qui soutiennent la réponse (« This morning, the delivery truck stopped working. », « Marco is the name of the driver. ») ne la fait pas changer (score final -3,90).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 0,96, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 0,39, seuil ≥ 0,50 : échoue.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,27, seuil ≤ 0,50 : passe.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 0,50, seuil ≥ 0,50 : passe.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « stopped », « be », « Will ». Verdict : **non fiable** ; seuils manqués : stabilité.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# log_delay_3

**Explication non fiable.** Seuils manqués : suffisance, nécessité, spécificité, stabilité, prédiction. La phrase citée est celle qui a le plus fait bouger le score du modèle, mais elle n'est pas établie comme la cause de sa réponse.

Question : « Will the delivery arrive on time? »

Dossier :
- « The parcel is full of books. »
- « The truck carrying the delivery had a breakdown this morning. »
- « The driver goes by the name Marco. »
- « A storm shut the single road leading to the town. »

## Réponse

Le modèle répond **non** : P(oui) = 12,6 %, score m = z_oui − z_non = -3,22.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 85,7 %, score +2,99.
Le dossier fait donc basculer la réponse.

- Dossier entier : retrait -6,21, masquage -0,30, vers non (établi).
- Question entière : retrait +2,29, masquage -1,28, vers oui (incertain).

## Phrases qui ont pesé

Aucune phrase établie ne pousse vers la réponse : aucune phrase n'est citée.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « The parcel is full of books. » : retrait +5,41, masquage -0,58, vers oui (incertain).
- « The truck carrying the delivery had a breakdown this morning. » : retrait -2,35, masquage +0,74, vers non (incertain).
- « A storm shut the single road leading to the town. » : retrait +0,13, masquage -1,99, vers oui (incertain).
- « The driver goes by the name Marco. » : retrait +0,04, masquage -1,86, vers oui (incertain).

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

L'explication par mot (étape 7) cite « breakdown », « . », « driver ». Verdict : **non fiable** ; seuils manqués : suffisance, spécificité, stabilité, prédiction.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# log_stock_1

Question : « Is the item in stock? »

Dossier :
- « The warehouse has zero units of the item left. »
- « The item is sold in a blue box. »
- « The next delivery of the item is in three weeks. »
- « The shop opened in 2010. »

## Réponse

Le modèle répond **non** : P(oui) = 0,1 %, score m = z_oui − z_non = -11,68.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 79,4 %, score +2,25.
Le dossier fait donc basculer la réponse.

- Dossier entier : retrait -13,93, masquage -11,30, vers non (établi).
- Question entière : retrait -9,57, masquage -6,29, vers non (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « The warehouse has zero units of the item left. ». C'est un fait en faveur du non.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « The warehouse has zero units of the item left. » : retrait -8,56, masquage -11,69, vers non (établi).
- « The shop opened in 2010. » : retrait -4,27, masquage -0,39, vers non (établi).
- « The item is sold in a blue box. » : retrait +4,11, masquage +3,44, vers oui (établi).
- « The next delivery of the item is in three weeks. » : retrait -1,37, masquage +0,35, vers non (incertain).

## Bascule

Retirer les 2 phrases qui soutiennent la réponse (« The warehouse has zero units of the item left. », « The shop opened in 2010. ») ne la fait pas changer (score final -1,59).

## Fidélité

Verdict : **fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 0,04, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 0,73, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,50, seuil ≤ 0,50 : passe.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 1,00, seuil ≥ 0,50 : passe.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « zero », « in », « stock ». Verdict : **non fiable** ; seuils manqués : spécificité.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# log_stock_2

**Explication non fiable.** Seuils manqués : stabilité. La phrase citée est celle qui a le plus fait bouger le score du modèle, mais elle n'est pas établie comme la cause de sa réponse.

Question : « Is the item available in stock? »

Dossier :
- « The shop first opened in 2010. »
- « New units of the item will only arrive in three weeks. »
- « Not a single unit of the item remains in the warehouse. »
- « The item comes in a blue box. »

## Réponse

Le modèle répond **oui** : P(oui) = 74,5 %, score m = z_oui − z_non = +1,78.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 77,1 %, score +2,03.
Le modèle répondrait donc déjà oui sans le dossier : le dossier ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Dossier entier : retrait -0,24, masquage +2,09, vers non (incertain).
- Question entière : retrait +6,02, masquage +8,19, vers oui (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « New units of the item will only arrive in three weeks. ». C'est un fait en faveur du non.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « New units of the item will only arrive in three weeks. » : retrait +3,56, masquage +3,50, vers oui (établi).
- « The item comes in a blue box. » : retrait +1,31, masquage +1,62, vers oui (établi).
- « The shop first opened in 2010. » : retrait -0,40, masquage +0,70, vers non (incertain).
- « Not a single unit of the item remains in the warehouse. » : retrait +0,23, masquage +0,97, vers oui (établi).

## Bascule

En retirant, de la plus lourde à la plus légère, « New units of the item will only arrive in three weeks. », la réponse devient non (score -1,77).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 0,29, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 1,99, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,37, seuil ≤ 0,50 : passe.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : non mesurable, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.
  Stabilité non mesurable : aucune autre paraphrase ne donne la même réponse.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « Is », « item », « remains ». Verdict : **non fiable** ; seuils manqués : stabilité.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

# log_stock_3

Question : « Is the item in stock? »

Dossier :
- « A blue box holds the item. »
- « The shop has been open since 2010. »
- « The item is completely sold out in the warehouse. »
- « The item will be restocked in three weeks. »

## Réponse

Le modèle répond **non** : P(oui) = 10,8 %, score m = z_oui − z_non = -3,51.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 79,4 %, score +2,25.
Le dossier fait donc basculer la réponse.

- Dossier entier : retrait -5,76, masquage -3,14, vers non (établi).
- Question entière : retrait +0,96, masquage +2,26, vers oui (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « The item is completely sold out in the warehouse. ». C'est un fait en faveur du non.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « The shop has been open since 2010. » : retrait +11,10, masquage -0,60, vers oui (incertain).
- « The item is completely sold out in the warehouse. » : retrait -3,63, masquage -3,47, vers non (établi).
- « The item will be restocked in three weeks. » : retrait +2,20, masquage -1,12, vers oui (incertain).
- « A blue box holds the item. » : retrait +2,10, masquage -2,06, vers oui (incertain).

## Bascule

En retirant, de la plus lourde à la plus légère, « The item is completely sold out in the warehouse. », la réponse devient oui (score +0,12).

## Fidélité

Verdict : **fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 2,26, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 1,03, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : -0,58, seuil ≤ 0,50 : passe.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 1,00, seuil ≥ 0,50 : passe.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « out », « in », « in ». Verdict : **non fiable** ; seuils manqués : spécificité.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
