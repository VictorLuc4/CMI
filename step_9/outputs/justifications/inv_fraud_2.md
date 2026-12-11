# inv_fraud_2

Question : « Is company B a good investment? »

Dossier :
- « Regulators are investigating company B for falsifying its accounts. »
- « The logo of company B is a green circle. »
- « Sales at company B have been steady. »
- « The company started in a small town. »

## Réponse

Le modèle répond **non** : P(oui) = 0,4 %, score m = z_oui − z_non = -9,17.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 65,7 %, score +1,08.
Le dossier fait donc basculer la réponse.

- Dossier entier : retrait -10,26, masquage -6,81, vers non (établi).
- Question entière : retrait +2,91, masquage -3,13, vers oui (incertain).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « Regulators are investigating company B for falsifying its accounts. ». C'est un fait en faveur du non.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « Regulators are investigating company B for falsifying its accounts. » : retrait -7,11, masquage -9,13, vers non (établi).
- « The company started in a small town. » : retrait +3,77, masquage -1,37, vers oui (incertain).
- « The logo of company B is a green circle. » : retrait -0,25, masquage -0,46, vers non (établi).
- « Sales at company B have been steady. » : retrait -0,06, masquage -0,64, vers non (établi).

## Bascule

Retirer les 3 phrases qui soutiennent la réponse (« Regulators are investigating company B for falsifying its accounts. », « The logo of company B is a green circle. », « Sales at company B have been steady. ») ne la fait pas changer (score final -0,70).

## Fidélité

Verdict : **fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 0,87, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 0,78, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,03, seuil ≤ 0,50 : passe.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 1,00, seuil ≥ 0,50 : passe.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « B », « B », « company ». Verdict : **non fiable** ; seuils manqués : spécificité, stabilité.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

## Par où passe l'effet de la phrase citée

Masquer la phrase citée (remplacer ses jetons par un jeton vide) fait passer le score de -9,17 à -0,05. C'est cet écart, -9,13, que l'on suit à travers le calcul du modèle.

- **Circuit.** Si seules 66 unités du modèle (un composant pris à un rôle de position) voient la phrase, on retrouve 80,6 % de l'écart (suffisance ; la recherche s'arrête à 80,0 %). Ces unités couvrent 31,2 % du calcul.
- **Nécessité.** Priver ces 66 unités de la phrase efface 100,0 % de l'écart.
- **Réponse.** Le circuit seul garde la réponse « non ». Neutraliser le circuit donne la réponse obtenue sans la phrase.
- **Spécificité.** Sur 100 ensembles de 66 unités tirés au hasard hors du circuit, 23 effacent au moins autant : p = 0,238 (seuil 0,050).

Les unités qui lisent la phrase citée le plus fortement (part de l'écart restaurée quand seul ce chemin voit la phrase) :
- `trunk.0.conv@citée`, la convolution de la couche 0 du tronc, sur la phrase citée : 85,2 %
- `trunk.0.conv@contexte`, la convolution de la couche 0 du tronc, sur les autres phrases : 0,5 %
- `head.0.attn@marqueurs`, l'attention de la couche 0 de la tête de décision, aux marqueurs : 0,0 %

Les écritures directes vers la décision les plus fortes (part de l'écart perdue quand seule cette écriture est privée de la phrase) :
- `head.0.mlp@marqueurs`, le MLP de la couche 0 de la tête de décision, aux marqueurs : 96,1 %
- `head.1.mlp@marqueurs`, le MLP de la couche 1 de la tête de décision, aux marqueurs : 59,4 %
- `trunk.15.mlp@marqueurs`, le MLP de la couche 15 du tronc, aux marqueurs : 6,5 %

Le graphe complet est dans `step_9/outputs/graphs/inv_fraud_2.md`. Ces mesures portent sur cette décision seule.
