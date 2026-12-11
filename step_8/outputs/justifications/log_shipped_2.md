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
