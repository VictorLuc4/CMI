# inv_fraud_3

Question : « Should we put money into company B? »

Dossier :
- « Company B began in a small town. »
- « Its sales figures remained stable. »
- « Company B uses a green circle as its logo. »
- « Company B faces an inquiry into accounting fraud. »

## Réponse

Le modèle répond **non** : P(oui) = 3,6 %, score m = z_oui − z_non = -5,47.

## Rôle du contexte

Sans dossier, le modèle répondrait **non** : P(oui) = 21,3 %, score -2,18.
Le modèle répondrait donc déjà non sans le dossier : le dossier ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Dossier entier : retrait -3,29, masquage -1,19, vers non (établi).
- Question entière : retrait +4,21, masquage +2,22, vers oui (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « Company B faces an inquiry into accounting fraud. ». C'est un fait en faveur du non.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « Company B faces an inquiry into accounting fraud. » : retrait -6,06, masquage -9,34, vers non (établi).
- « Company B began in a small town. » : retrait +4,92, masquage +2,13, vers oui (établi).
- « Its sales figures remained stable. » : retrait -0,64, masquage -4,07, vers non (établi).
- « Company B uses a green circle as its logo. » : retrait -0,59, masquage -3,59, vers non (établi).

## Bascule

En retirant, de la plus lourde à la plus légère, « Company B faces an inquiry into accounting fraud. », la réponse devient oui (score +0,59).

## Fidélité

Verdict : **fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 0,49, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 1,11, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,11, seuil ≤ 0,50 : passe.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 1,00, seuil ≥ 0,50 : passe.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « . », « accounting », « logo ». Verdict : **non fiable** ; seuils manqués : spécificité, stabilité.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

## Par où passe l'effet de la phrase citée

Masquer la phrase citée (remplacer ses jetons par un jeton vide) fait passer le score de -5,47 à +3,88. C'est cet écart, -9,34, que l'on suit à travers le calcul du modèle.

- **Circuit.** Si seules 169 unités du modèle (un composant pris à un rôle de position) voient la phrase, on retrouve 86,3 % de l'écart (suffisance ; la recherche s'arrête à 80,0 %). Ces unités couvrent 78,5 % du calcul.
- **Nécessité.** Priver ces 169 unités de la phrase efface 100,0 % de l'écart.
- **Réponse.** Le circuit seul garde la réponse « non ». Neutraliser le circuit donne la réponse obtenue sans la phrase.
- **Spécificité.** Non mesurable : le circuit a 169 unités : il n'en reste que 47 hors de lui.

Les unités qui lisent la phrase citée le plus fortement (part de l'écart restaurée quand seul ce chemin voit la phrase) :
- `trunk.0.conv@citée`, la convolution de la couche 0 du tronc, sur la phrase citée : 51,4 %
- `trunk.0.conv@délimiteurs`, la convolution de la couche 0 du tronc, aux délimiteurs : 19,2 %
- `trunk.0.conv@contexte`, la convolution de la couche 0 du tronc, sur les autres phrases : 6,1 %

Les écritures directes vers la décision les plus fortes (part de l'écart perdue quand seule cette écriture est privée de la phrase) :
- `head.0.mlp@marqueurs`, le MLP de la couche 0 de la tête de décision, aux marqueurs : 84,7 %
- `head.1.mlp@marqueurs`, le MLP de la couche 1 de la tête de décision, aux marqueurs : 26,7 %
- `trunk.15.mlp@marqueurs`, le MLP de la couche 15 du tronc, aux marqueurs : 5,2 %

Le graphe complet est dans `step_9/outputs/graphs/inv_fraud_3.md`. Ces mesures portent sur cette décision seule.
