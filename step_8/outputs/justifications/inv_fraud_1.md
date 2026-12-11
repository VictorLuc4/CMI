# inv_fraud_1

**Explication non fiable.** Seuils manqués : spécificité, stabilité. La phrase citée est celle qui a le plus fait bouger le score du modèle, mais elle n'est pas établie comme la cause de sa réponse.

Question : « Should we invest in company B? »

Dossier :
- « Company B reported stable sales. »
- « Company B is under investigation for accounting fraud. »
- « Company B was founded in a small town. »
- « Its logo is a green circle. »

## Réponse

Le modèle répond **oui** : P(oui) = 56,5 %, score m = z_oui − z_non = +0,43.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 77,6 %, score +2,07.
Le modèle répondrait donc déjà oui sans le dossier : le dossier ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Dossier entier : retrait -1,63, masquage +3,40, vers non (incertain).
- Question entière : retrait +10,33, masquage +9,50, vers oui (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « Company B reported stable sales. ». C'est un fait en faveur du oui.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « Its logo is a green circle. » : retrait +3,12, masquage -1,52, vers oui (incertain).
- « Company B reported stable sales. » : retrait +2,62, masquage +0,59, vers oui (établi).
- « Company B is under investigation for accounting fraud. » : retrait -2,41, masquage -1,85, vers non (établi).
- « Company B was founded in a small town. » : retrait +1,90, masquage +0,32, vers oui (établi).

## Bascule

En retirant, de la plus lourde à la plus légère, « Company B reported stable sales. », la réponse devient non (score -2,19).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 3,13, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 6,03, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 1,19, seuil ≤ 0,50 : échoue.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : non mesurable, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.
  Stabilité non mesurable : aucune autre paraphrase ne donne la même réponse.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « invest », « B », « company ». Verdict : **non fiable** ; seuils manqués : suffisance, stabilité.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
