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
