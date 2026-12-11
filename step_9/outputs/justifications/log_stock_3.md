# log_stock_3

Question : « Is the item in stock? »

Dossier :
- « A blue box holds the item. »
- « The shop has been open since 2010. »
- « The item is completely sold out in the warehouse. »
- « The item will be restocked in three weeks. »

## Réponse

Le modèle répond **non** : P(oui) = 10,8 %, score m = z_oui − z_non = -3,51.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 79,4 %, score +2,25.
Le dossier fait donc basculer la réponse.

- Dossier entier : retrait -5,76, masquage -3,14, vers non (établi).
- Question entière : retrait +0,96, masquage +2,26, vers oui (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « The item is completely sold out in the warehouse. ». C'est un fait en faveur du non.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « The shop has been open since 2010. » : retrait +11,10, masquage -0,60, vers oui (incertain).
- « The item is completely sold out in the warehouse. » : retrait -3,63, masquage -3,47, vers non (établi).
- « The item will be restocked in three weeks. » : retrait +2,20, masquage -1,12, vers oui (incertain).
- « A blue box holds the item. » : retrait +2,10, masquage -2,06, vers oui (incertain).

## Bascule

En retirant, de la plus lourde à la plus légère, « The item is completely sold out in the warehouse. », la réponse devient oui (score +0,12).

## Fidélité

Verdict : **fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 2,26, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 1,03, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : -0,58, seuil ≤ 0,50 : passe.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 1,00, seuil ≥ 0,50 : passe.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « out », « in », « in ». Verdict : **non fiable** ; seuils manqués : spécificité.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

## Par où passe l'effet de la phrase citée

Masquer la phrase citée (remplacer ses jetons par un jeton vide) fait passer le score de -3,51 à -0,04. C'est cet écart, -3,47, que l'on suit à travers le calcul du modèle.

- **Circuit.** Si seules 56 unités du modèle (un composant pris à un rôle de position) voient la phrase, on retrouve 83,5 % de l'écart (suffisance ; la recherche s'arrête à 80,0 %). Ces unités couvrent 27,8 % du calcul.
- **Nécessité.** Priver ces 56 unités de la phrase efface 100,0 % de l'écart.
- **Réponse.** Le circuit seul garde la réponse « non ». Neutraliser le circuit donne la réponse obtenue sans la phrase.
- **Spécificité.** Sur 100 ensembles de 56 unités tirés au hasard hors du circuit, 30 effacent au moins autant : p = 0,307 (seuil 0,050).

Les unités qui lisent la phrase citée le plus fortement (part de l'écart restaurée quand seul ce chemin voit la phrase) :
- `trunk.0.conv@citée`, la convolution de la couche 0 du tronc, sur la phrase citée : 43,6 %
- `trunk.0.conv@contexte`, la convolution de la couche 0 du tronc, sur les autres phrases : 8,4 %
- `trunk.2.attn@contexte`, l'attention de la couche 2 du tronc, sur les autres phrases : 1,9 %

Les écritures directes vers la décision les plus fortes (part de l'écart perdue quand seule cette écriture est privée de la phrase) :
- `head.0.mlp@marqueurs`, le MLP de la couche 0 de la tête de décision, aux marqueurs : 90,5 %
- `head.1.mlp@marqueurs`, le MLP de la couche 1 de la tête de décision, aux marqueurs : 33,1 %
- `trunk.15.mlp@marqueurs`, le MLP de la couche 15 du tronc, aux marqueurs : 10,9 %

Le graphe complet est dans `step_9/outputs/graphs/log_stock_3.md`. Ces mesures portent sur cette décision seule.
