# inv_strong_2

Question : « Is company A a good investment? »

Dossier :
- « The headquarters of company A are blue. »
- « This year, the revenue of company A grew twofold. »
- « Its chief executive enjoys sailing on weekends. »
- « Company A owes nothing to any lender. »

## Réponse

Le modèle répond **non** : P(oui) = 40,8 %, score m = z_oui − z_non = -0,62.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 81,8 %, score +2,50.
Le dossier fait donc basculer la réponse.

- Dossier entier : retrait -3,12, masquage +0,96, vers non (incertain).
- Question entière : retrait +6,23, masquage +6,26, vers oui (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « Its chief executive enjoys sailing on weekends. ». C'est un fait sans rapport avec la question.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « This year, the revenue of company A grew twofold. » : retrait +2,77, masquage +0,82, vers oui (établi).
- « Its chief executive enjoys sailing on weekends. » : retrait -1,66, masquage -1,27, vers non (établi).
- « The headquarters of company A are blue. » : retrait -0,31, masquage -0,94, vers non (établi).
- « Company A owes nothing to any lender. » : retrait +0,05, masquage -0,36, vers oui (incertain).

## Bascule

En retirant, de la plus lourde à la plus légère, « Its chief executive enjoys sailing on weekends. », la réponse devient oui (score +1,04).

## Fidélité

Verdict : **fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 5,70, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 2,67, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,19, seuil ≤ 0,50 : passe.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 1,00, seuil ≥ 0,50 : passe.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « weekends », « . », « . ». Verdict : **non fiable** ; seuils manqués : suffisance, spécificité.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
