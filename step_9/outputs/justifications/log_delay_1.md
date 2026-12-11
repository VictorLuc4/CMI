# log_delay_1

Question : « Will the delivery arrive on time? »

Dossier :
- « The driver is called Marco. »
- « A storm has closed the only road to the town. »
- « The parcel contains books. »
- « The delivery truck broke down this morning. »

## Réponse

Le modèle répond **non** : P(oui) = 15,3 %, score m = z_oui − z_non = -2,86.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 85,7 %, score +2,99.
Le dossier fait donc basculer la réponse.

- Dossier entier : retrait -5,84, masquage +0,25, vers non (incertain).
- Question entière : retrait +3,84, masquage -0,58, vers oui (incertain).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « The delivery truck broke down this morning. ». C'est un fait en faveur du non.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « The parcel contains books. » : retrait +3,14, masquage +1,47, vers oui (établi).
- « The driver is called Marco. » : retrait +1,84, masquage -0,10, vers oui (incertain).
- « The delivery truck broke down this morning. » : retrait -1,73, masquage -1,02, vers non (établi).
- « A storm has closed the only road to the town. » : retrait +0,34, masquage +1,43, vers oui (établi).

## Bascule

Retirer les 1 phrases qui soutiennent la réponse (« The delivery truck broke down this morning. ») ne la fait pas changer (score final -1,13).

## Fidélité

Verdict : **fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 0,91, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 0,61, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : -0,20, seuil ≤ 0,50 : passe.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 0,50, seuil ≥ 0,50 : passe.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « delivery », « delivery », « Marco ». Verdict : **non fiable** ; seuils manqués : spécificité, stabilité.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

## Par où passe l'effet de la phrase citée

Masquer la phrase citée (remplacer ses jetons par un jeton vide) fait passer le score de -2,86 à -1,84. C'est cet écart, -1,02, que l'on suit à travers le calcul du modèle.

- **Circuit.** Si seules 28 unités du modèle (un composant pris à un rôle de position) voient la phrase, on retrouve 84,2 % de l'écart (suffisance ; la recherche s'arrête à 80,0 %). Ces unités couvrent 7,6 % du calcul.
- **Nécessité.** Priver ces 28 unités de la phrase efface 99,3 % de l'écart.
- **Réponse.** Le circuit seul garde la réponse « non ». Neutraliser le circuit donne la réponse obtenue sans la phrase.
- **Spécificité.** Sur 100 ensembles de 28 unités tirés au hasard hors du circuit, 41 effacent au moins autant : p = 0,416 (seuil 0,050).

Les unités qui lisent la phrase citée le plus fortement (part de l'écart restaurée quand seul ce chemin voit la phrase) :
- `trunk.0.conv@délimiteurs`, la convolution de la couche 0 du tronc, aux délimiteurs : 41,1 %
- `trunk.6.mlp@citée`, le MLP de la couche 6 du tronc, sur la phrase citée : 11,0 %
- `trunk.5.mlp@contexte`, le MLP de la couche 5 du tronc, sur les autres phrases : 10,1 %

Les écritures directes vers la décision les plus fortes (part de l'écart perdue quand seule cette écriture est privée de la phrase) :
- `head.0.mlp@marqueurs`, le MLP de la couche 0 de la tête de décision, aux marqueurs : 72,1 %
- `head.1.mlp@marqueurs`, le MLP de la couche 1 de la tête de décision, aux marqueurs : 57,1 %
- `trunk.14.mlp@marqueurs`, le MLP de la couche 14 du tronc, aux marqueurs : 4,3 %

Le graphe complet est dans `step_9/outputs/graphs/log_delay_1.md`. Ces mesures portent sur cette décision seule.
