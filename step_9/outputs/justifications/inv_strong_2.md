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

## Par où passe l'effet de la phrase citée

Masquer la phrase citée (remplacer ses jetons par un jeton vide) fait passer le score de -0,62 à +0,65. C'est cet écart, -1,27, que l'on suit à travers le calcul du modèle.

- **Circuit.** Si seules 24 unités du modèle (un composant pris à un rôle de position) voient la phrase, on retrouve 81,7 % de l'écart (suffisance ; la recherche s'arrête à 80,0 %). Ces unités couvrent 4,6 % du calcul.
- **Nécessité.** Priver ces 24 unités de la phrase efface 99,7 % de l'écart.
- **Réponse.** Le circuit seul garde la réponse « non ». Neutraliser le circuit donne la réponse obtenue sans la phrase.
- **Spécificité.** Sur 100 ensembles de 24 unités tirés au hasard hors du circuit, 21 effacent au moins autant : p = 0,218 (seuil 0,050).

Les unités qui lisent la phrase citée le plus fortement (part de l'écart restaurée quand seul ce chemin voit la phrase) :
- `trunk.0.conv@citée`, la convolution de la couche 0 du tronc, sur la phrase citée : 148,3 %
- `trunk.0.mlp@citée`, le MLP de la couche 0 du tronc, sur la phrase citée : 5,5 %
- `trunk.12.attn@marqueurs`, l'attention de la couche 12 du tronc, aux marqueurs : 1,1 %

Les écritures directes vers la décision les plus fortes (part de l'écart perdue quand seule cette écriture est privée de la phrase) :
- `head.0.mlp@marqueurs`, le MLP de la couche 0 de la tête de décision, aux marqueurs : 73,0 %
- `head.1.mlp@marqueurs`, le MLP de la couche 1 de la tête de décision, aux marqueurs : 21,8 %
- `trunk.15.mlp@marqueurs`, le MLP de la couche 15 du tronc, aux marqueurs : 4,7 %

Le graphe complet est dans `step_9/outputs/graphs/inv_strong_2.md`. Ces mesures portent sur cette décision seule.
