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
