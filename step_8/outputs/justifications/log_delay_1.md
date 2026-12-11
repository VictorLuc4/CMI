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
