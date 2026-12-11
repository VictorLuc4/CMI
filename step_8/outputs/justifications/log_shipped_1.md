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
