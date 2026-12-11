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
