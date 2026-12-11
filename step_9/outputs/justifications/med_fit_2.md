# med_fit_2

Question : « Can the patient safely run a marathon? »

Dossier :
- « Every morning, the patient has a cup of tea. »
- « The patient has prepared for marathons over five years. »
- « All cardiac tests of the patient came back normal. »
- « A brother of the patient lives in Spain. »

## Réponse

Le modèle répond **oui** : P(oui) = 96,5 %, score m = z_oui − z_non = +5,55.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 99,5 %, score +8,84.
Le modèle répondrait donc déjà oui sans le dossier : le dossier ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Dossier entier : retrait -3,30, masquage +6,78, vers non (incertain).
- Question entière : retrait +10,89, masquage +9,50, vers oui (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « The patient has prepared for marathons over five years. ». C'est un fait en faveur du oui.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « The patient has prepared for marathons over five years. » : retrait +10,41, masquage +8,03, vers oui (établi).
- « A brother of the patient lives in Spain. » : retrait -2,00, masquage -0,13, vers non (établi).
- « Every morning, the patient has a cup of tea. » : retrait +1,67, masquage +1,00, vers oui (établi).
- « All cardiac tests of the patient came back normal. » : retrait -1,40, masquage +2,16, vers non (incertain).

## Bascule

En retirant, de la plus lourde à la plus légère, « The patient has prepared for marathons over five years. », la réponse devient non (score -4,87).

## Fidélité

Verdict : **fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 0,14, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 1,88, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,16, seuil ≤ 0,50 : passe.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 1,00, seuil ≥ 0,50 : passe.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « marathons », « run », « safely ». Verdict : **fiable** ; seuils manqués : aucun.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

## Par où passe l'effet de la phrase citée

Masquer la phrase citée (remplacer ses jetons par un jeton vide) fait passer le score de +5,55 à -2,48. C'est cet écart, +8,03, que l'on suit à travers le calcul du modèle.

- **Circuit.** Si seules 83 unités du modèle (un composant pris à un rôle de position) voient la phrase, on retrouve 89,1 % de l'écart (suffisance ; la recherche s'arrête à 80,0 %). Ces unités couvrent 35,7 % du calcul.
- **Nécessité.** Priver ces 83 unités de la phrase efface 100,0 % de l'écart.
- **Réponse.** Le circuit seul garde la réponse « oui ». Neutraliser le circuit donne la réponse obtenue sans la phrase.
- **Spécificité.** Sur 100 ensembles de 83 unités tirés au hasard hors du circuit, aucun n'efface au moins autant : p = 0,010 (seuil 0,050).

Les unités qui lisent la phrase citée le plus fortement (part de l'écart restaurée quand seul ce chemin voit la phrase) :
- `trunk.0.conv@citée`, la convolution de la couche 0 du tronc, sur la phrase citée : 127,3 %
- `trunk.4.conv@citée`, la convolution de la couche 4 du tronc, sur la phrase citée : 0,8 %
- `trunk.4.mlp@contexte`, le MLP de la couche 4 du tronc, sur les autres phrases : 0,7 %

Les écritures directes vers la décision les plus fortes (part de l'écart perdue quand seule cette écriture est privée de la phrase) :
- `head.0.mlp@marqueurs`, le MLP de la couche 0 de la tête de décision, aux marqueurs : 98,5 %
- `head.1.mlp@marqueurs`, le MLP de la couche 1 de la tête de décision, aux marqueurs : 32,7 %
- `head.1.attn@marqueurs`, l'attention de la couche 1 de la tête de décision, aux marqueurs : 4,5 %

Le graphe complet est dans `step_9/outputs/graphs/med_fit_2.md`. Ces mesures portent sur cette décision seule.
