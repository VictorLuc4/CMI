# med_fit_1

Question : « Is the patient fit to run a marathon? »

Dossier :
- « The heart tests of the patient are all normal. »
- « The patient has a brother in Spain. »
- « The patient has trained for marathons for five years. »
- « The patient drinks tea every morning. »

## Réponse

Le modèle répond **oui** : P(oui) = 92,5 %, score m = z_oui − z_non = +4,19.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 92,9 %, score +4,29.
Le modèle répondrait donc déjà oui sans le dossier : le dossier ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Dossier entier : retrait -0,10, masquage +5,83, vers non (incertain).
- Question entière : retrait +8,52, masquage +7,25, vers oui (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « The patient has trained for marathons for five years. ». C'est un fait en faveur du oui.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « The patient has trained for marathons for five years. » : retrait +6,83, masquage +7,49, vers oui (établi).
- « The patient drinks tea every morning. » : retrait +1,07, masquage +0,62, vers oui (établi).
- « The patient has a brother in Spain. » : retrait -0,54, masquage +0,94, vers non (incertain).
- « The heart tests of the patient are all normal. » : retrait -0,34, masquage -0,54, vers non (établi).

## Bascule

En retirant, de la plus lourde à la plus légère, « The patient has trained for marathons for five years. », la réponse devient non (score -2,63).

## Fidélité

Verdict : **fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 1,42, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 1,63, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,16, seuil ≤ 0,50 : passe.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 1,00, seuil ≥ 0,50 : passe.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « fit », « marathons », « ? ». Verdict : **non fiable** ; seuils manqués : suffisance.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
