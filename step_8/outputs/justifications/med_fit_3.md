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
