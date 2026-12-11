# log_stock_2

**Explication non fiable.** Seuils manqués : stabilité. La phrase citée est celle qui a le plus fait bouger le score du modèle, mais elle n'est pas établie comme la cause de sa réponse.

Question : « Is the item available in stock? »

Dossier :
- « The shop first opened in 2010. »
- « New units of the item will only arrive in three weeks. »
- « Not a single unit of the item remains in the warehouse. »
- « The item comes in a blue box. »

## Réponse

Le modèle répond **oui** : P(oui) = 74,5 %, score m = z_oui − z_non = +1,78.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 77,1 %, score +2,03.
Le modèle répondrait donc déjà oui sans le dossier : le dossier ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Dossier entier : retrait -0,24, masquage +2,09, vers non (incertain).
- Question entière : retrait +6,02, masquage +8,19, vers oui (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « New units of the item will only arrive in three weeks. ». C'est un fait en faveur du non.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « New units of the item will only arrive in three weeks. » : retrait +3,56, masquage +3,50, vers oui (établi).
- « The item comes in a blue box. » : retrait +1,31, masquage +1,62, vers oui (établi).
- « The shop first opened in 2010. » : retrait -0,40, masquage +0,70, vers non (incertain).
- « Not a single unit of the item remains in the warehouse. » : retrait +0,23, masquage +0,97, vers oui (établi).

## Bascule

En retirant, de la plus lourde à la plus légère, « New units of the item will only arrive in three weeks. », la réponse devient non (score -1,77).

## Fidélité

Verdict : **non fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 0,29, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 1,99, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,37, seuil ≤ 0,50 : passe.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : non mesurable, seuil ≥ 0,50 : échoue.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.
  Stabilité non mesurable : aucune autre paraphrase ne donne la même réponse.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « Is », « item », « remains ». Verdict : **non fiable** ; seuils manqués : stabilité.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.
