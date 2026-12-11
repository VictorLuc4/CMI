# log_shipped_3

Question : « Has the order been shipped? »

Dossier :
- « The warehouse is covered by a red roof. »
- « The order was dispatched from the warehouse on Monday. »
- « The customer lives three floors up. »
- « A courier recorded the parcel on its way. »

## Réponse

Le modèle répond **oui** : P(oui) = 98,8 %, score m = z_oui − z_non = +7,31.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 91,1 %, score +3,88.
Le modèle répondrait donc déjà oui sans le dossier : le dossier ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Dossier entier : retrait +3,43, masquage +7,27, vers oui (établi).
- Question entière : retrait +13,76, masquage +12,13, vers oui (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « The order was dispatched from the warehouse on Monday. ». C'est un fait en faveur du oui.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « The order was dispatched from the warehouse on Monday. » : retrait +5,67, masquage +8,21, vers oui (établi).
- « The customer lives three floors up. » : retrait +1,39, masquage +1,89, vers oui (établi).
- « A courier recorded the parcel on its way. » : retrait +0,51, masquage +0,51, vers oui (établi).
- « The warehouse is covered by a red roof. » : retrait -0,30, masquage -0,73, vers non (établi).

## Bascule

En retirant, de la plus lourde à la plus légère, « The order was dispatched from the warehouse on Monday. », « The customer lives three floors up. », la réponse devient non (score -0,33).

## Fidélité

Verdict : **fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 0,94, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 0,78, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,24, seuil ≤ 0,50 : passe.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 1,00, seuil ≥ 0,50 : passe.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « shipped », « dispatched », « Monday ». Verdict : **fiable** ; seuils manqués : aucun.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

## Par où passe l'effet de la phrase citée

Masquer la phrase citée (remplacer ses jetons par un jeton vide) fait passer le score de +7,31 à -0,89. C'est cet écart, +8,21, que l'on suit à travers le calcul du modèle.

- **Circuit.** Si seules 32 unités du modèle (un composant pris à un rôle de position) voient la phrase, on retrouve 81,3 % de l'écart (suffisance ; la recherche s'arrête à 80,0 %). Ces unités couvrent 15,1 % du calcul.
- **Nécessité.** Priver ces 32 unités de la phrase efface 100,0 % de l'écart.
- **Réponse.** Le circuit seul garde la réponse « oui ». Neutraliser le circuit donne la réponse obtenue sans la phrase.
- **Spécificité.** Sur 100 ensembles de 32 unités tirés au hasard hors du circuit, 31 effacent au moins autant : p = 0,317 (seuil 0,050).

Les unités qui lisent la phrase citée le plus fortement (part de l'écart restaurée quand seul ce chemin voit la phrase) :
- `trunk.0.conv@citée`, la convolution de la couche 0 du tronc, sur la phrase citée : 110,1 %
- `trunk.0.mlp@citée`, le MLP de la couche 0 du tronc, sur la phrase citée : 4,9 %
- `trunk.1.conv@citée`, la convolution de la couche 1 du tronc, sur la phrase citée : 3,7 %

Les écritures directes vers la décision les plus fortes (part de l'écart perdue quand seule cette écriture est privée de la phrase) :
- `head.0.mlp@marqueurs`, le MLP de la couche 0 de la tête de décision, aux marqueurs : 64,5 %
- `head.1.mlp@marqueurs`, le MLP de la couche 1 de la tête de décision, aux marqueurs : 30,7 %
- `trunk.15.mlp@marqueurs`, le MLP de la couche 15 du tronc, aux marqueurs : 4,3 %

Le graphe complet est dans `step_9/outputs/graphs/log_shipped_3.md`. Ces mesures portent sur cette décision seule.
