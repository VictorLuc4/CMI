# med_fit_1

Question : « Is the patient fit to run a marathon? »

Dossier :
- « The heart tests of the patient are all normal. »
- « The patient has a brother in Spain. »
- « The patient has trained for marathons for five years. »
- « The patient drinks tea every morning. »

## Réponse

Le modèle répond **oui** : P(oui) = 92,5 %, score m = z_oui − z_non = +4,19.

## Rôle du contexte

Sans dossier, le modèle répondrait **oui** : P(oui) = 92,9 %, score +4,29.
Le modèle répondrait donc déjà oui sans le dossier : le dossier ne fait pas basculer la réponse, il la renforce ou l'affaiblit.

- Dossier entier : retrait -0,10, masquage +5,83, vers non (incertain).
- Question entière : retrait +8,52, masquage +7,25, vers oui (établi).

## Phrases qui ont pesé

Phrase citée (la plus lourde parmi celles qui poussent vers la réponse, avec les deux références d'accord) : « The patient has trained for marathons for five years. ». C'est un fait en faveur du oui.

Toutes les phrases, de la plus lourde à la plus légère (poids par retrait). Un poids positif poussait vers oui, un poids négatif vers non.
- « The patient has trained for marathons for five years. » : retrait +6,83, masquage +7,49, vers oui (établi).
- « The patient drinks tea every morning. » : retrait +1,07, masquage +0,62, vers oui (établi).
- « The patient has a brother in Spain. » : retrait -0,54, masquage +0,94, vers non (incertain).
- « The heart tests of the patient are all normal. » : retrait -0,34, masquage -0,54, vers non (établi).

## Bascule

En retirant, de la plus lourde à la plus légère, « The patient has trained for marathons for five years. », la réponse devient non (score -2,63).

## Fidélité

Verdict : **fiable** (une explication est fiable si elle passe les cinq seuils).

- Suffisance — le dossier réduit à la phrase citée redonne-t-il la même réponse ? (part du score retrouvée) : 1,42, seuil > 0,00 : passe.
- Nécessité — retirer la phrase citée efface-t-il le score ? (part du score effacée) : 1,63, seuil ≥ 0,50 : passe.
- Spécificité — la meilleure autre phrase pèse-t-elle bien moins ? (son recul rapporté à celui de la phrase citée) : 0,16, seuil ≤ 0,50 : passe.
- Stabilité — les paraphrases du dossier citent-elles le même fait ? (part des paraphrases) : 1,00, seuil ≥ 0,50 : passe.
- Prédiction — remplacer la phrase citée par une phrase sans rapport éloigne-t-il de la réponse ? (1 oui, 0 non) : 1,00, seuil ≥ 0,67 : passe.

## Comparaison avec l'explication par mot

L'explication par mot (étape 7) cite « fit », « marathons », « ? ». Verdict : **non fiable** ; seuils manqués : suffisance.

## Limite

Ces poids décrivent le calcul du modèle sur ce dossier : ce qui a fait bouger son score. Ils ne disent pas si la réponse est juste, ni si le raisonnement serait valable pour un humain.

## Par où passe l'effet de la phrase citée

Masquer la phrase citée (remplacer ses jetons par un jeton vide) fait passer le score de +4,19 à -3,30. C'est cet écart, +7,49, que l'on suit à travers le calcul du modèle.

- **Circuit.** Si seules 168 unités du modèle (un composant pris à un rôle de position) voient la phrase, on retrouve 80,3 % de l'écart (suffisance ; la recherche s'arrête à 80,0 %). Ces unités couvrent 74,6 % du calcul.
- **Nécessité.** Priver ces 168 unités de la phrase efface 100,0 % de l'écart.
- **Réponse.** Le circuit seul garde la réponse « oui ». Neutraliser le circuit donne la réponse obtenue sans la phrase.
- **Spécificité.** Non mesurable : le circuit a 168 unités : il n'en reste que 48 hors de lui.

Les unités qui lisent la phrase citée le plus fortement (part de l'écart restaurée quand seul ce chemin voit la phrase) :
- `trunk.0.conv@citée`, la convolution de la couche 0 du tronc, sur la phrase citée : 83,9 %
- `trunk.4.mlp@contexte`, le MLP de la couche 4 du tronc, sur les autres phrases : 4,1 %
- `trunk.4.mlp@options`, le MLP de la couche 4 du tronc, sur le texte des options : 4,1 %

Les écritures directes vers la décision les plus fortes (part de l'écart perdue quand seule cette écriture est privée de la phrase) :
- `head.0.mlp@marqueurs`, le MLP de la couche 0 de la tête de décision, aux marqueurs : 84,3 %
- `head.1.mlp@marqueurs`, le MLP de la couche 1 de la tête de décision, aux marqueurs : 31,6 %
- `head.1.attn@marqueurs`, l'attention de la couche 1 de la tête de décision, aux marqueurs : 3,3 %

Le graphe complet est dans `step_9/outputs/graphs/med_fit_1.md`. Ces mesures portent sur cette décision seule.
