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
