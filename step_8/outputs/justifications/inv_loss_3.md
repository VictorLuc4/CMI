# inv_loss_3

**Explication non fiable.** Seuils manqués : spécificité, stabilité. La phrase citée est celle qui a le plus fait bouger le score du modèle, mais elle n'est pas établie comme la cause de sa réponse.

Question : « Should we put money into company C? »

Dossier :
- « A local football team is sponsored by company C. »
- « For ten years in a row, company C has lost money. »
- « The workers of company C dress in grey uniforms. »
- « Last month, the head of company C stepped down. »

## Réponse

Le modèle répond **non** : P(oui) = 18,2 %, score m = z_oui − z_non = -2,50.

## Rôle du contexte

Sans dossier, le modèle répondrait **non** : P(oui) = 3,0 %, score -5,80.
Le modèle répondrait donc déjà non sans le dossier : le dossier ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Dossier entier : retrait +3,31, masquage +2,51, vers oui (établi).
- Question entière : retrait +4,51, masquage -0,22, vers oui (incertain).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « A local football team is sponsored by company C. ». C'est un fait sans rapport avec la question.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « A local football team is sponsored by company C. » : retrait -2,29, masquage -3,79, vers non (établi).
- « Last month, the head of company C stepped down. » : retrait -1,61, masquage -1,11, vers non (établi).
- « The workers of company C dress in grey uniforms. » : retrait -0,58, masquage +2,57, vers non (incertain).
- « For ten years in a row, company C has lost money. » : retrait +0,50, masquage -1,60, vers oui (incertain).

## Bascule

En retirant, de la plus lourde à la plus légère, « A local football team is sponsored by company C. », « Last month, the head of company C stepped down. », la réponse devient oui (score +2,45).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 1,35, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 0,92, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,70, seuil ≤ 0,50 : échoue.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 0,00, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « . », « C », « stepped ». Verdict : **non fiable** ; seuils manqués : suffisance, stabilité.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
