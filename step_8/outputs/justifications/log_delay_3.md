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
