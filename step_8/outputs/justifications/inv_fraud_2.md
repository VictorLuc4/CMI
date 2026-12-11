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
