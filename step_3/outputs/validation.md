# Étape 3 — validation causale : synthèse

Produit par `step_3/report.py` à partir des sorties de `verify.py`, `effects.py`, `conductance.py` et `circuits.py`. Toutes les parts sont en pourcentage de Δm = m(a) − m(b). D : débruitage (on calcule sur b et on restaure la valeur de a). N : bruitage (on calcule sur a et on impose la valeur de b). Les synthèses sont des médianes sur les paires du jeu.

## Jeux de paires

| jeu | paire | format | change | L | m(a) | m(b) | Δm | inversion |
|---|---|---|---|---|---|---|---|---|
| selection | sky | texte | contexte | 36 | +9.90 | +1.02 | +8.88 | non |
| selection | drink | texte | contexte | 38 | +5.37 | -0.51 | +5.88 | oui |
| selection | fever | json | contexte | 51 | +7.86 | +6.72 | +1.15 | non |
| selection | door | texte | contexte | 36 | +11.17 | +4.21 | +6.96 | non |
| selection | light | texte | contexte | 38 | +10.79 | -2.33 | +13.11 | oui |
| selection | age | texte | contexte | 38 | +2.80 | +2.87 | -0.07 | non |
| selection | order | json | contexte | 48 | +9.65 | -4.30 | +13.95 | oui |
| selection | city | texte | contexte | 39 | +10.65 | +0.13 | +10.52 | non |
| selection | basket | texte | contexte | 39 | -0.03 | +0.42 | -0.45 | oui |
| selection | ask_drink | texte | question | 35 | +7.67 | -0.78 | +8.46 | oui |
| selection | ask_day | texte | question | 39 | +3.95 | -0.50 | +4.46 | oui |
| selection | exam | texte | contexte | 39 | +9.51 | -6.17 | +15.68 | oui |
| selection | subscribed | json | contexte | 47 | +0.06 | -4.48 | +4.54 | oui |
| selection | cancel | texte | contexte | 38 | +8.26 | +0.35 | +7.92 | non |
| selection | payment | texte | contexte | 36 | +7.56 | -7.98 | +15.53 | oui |
| selection | weight | texte | contexte | 43 | -0.15 | +1.56 | -1.71 | oui |
| test | train | texte | contexte | 36 | +10.11 | +1.22 | +8.89 | non |
| test | pet | texte | contexte | 37 | +6.81 | +1.22 | +5.58 | non |
| test | rain | texte | contexte | 40 | +8.20 | +6.53 | +1.67 | non |
| test | flight | json | contexte | 48 | +11.36 | -1.23 | +12.58 | oui |
| test | allergy | texte | contexte | 40 | +9.21 | -4.19 | +13.40 | oui |
| test | charging | json | contexte | 43 | +5.33 | -4.09 | +9.41 | oui |
| test | test_result | texte | contexte | 38 | +7.07 | -9.02 | +16.09 | oui |
| test | coin | texte | contexte | 39 | +7.27 | +3.92 | +3.35 | non |
| test | login | json | contexte | 46 | +4.35 | -8.71 | +13.06 | oui |
| test | refund | texte | contexte | 40 | +6.25 | -4.91 | +11.16 | oui |
| test | ask_color | texte | question | 36 | +9.27 | +1.13 | +8.15 | non |
| test | ask_language | texte | question | 36 | +7.71 | -6.05 | +13.76 | oui |
| test | ask_office | json | question | 50 | +3.63 | -1.17 | +4.80 | oui |
| test | locked | json | contexte | 45 | +2.26 | -1.10 | +3.37 | oui |
| test | water | texte | contexte | 36 | +10.38 | -4.48 | +14.86 | oui |
| test | baby | texte | contexte | 36 | +8.50 | -1.64 | +10.13 | oui |
| test | milk | texte | contexte | 36 | +8.97 | +5.24 | +3.73 | non |
| test | price | texte | contexte | 43 | +0.70 | -0.03 | +0.73 | oui |
| test | fridge | texte | contexte | 38 | +4.85 | +6.45 | -1.60 | non |

## Prédictions de l'étape 2

**P1.** À l'entrée des couches 9 et 10, restaurer la question restaure plus de Δm que restaurer les tokens modifiés (paires où le contexte change).

| jeu | paires | médianes | verdict |
|---|---|---|---|
| selection | 14 | trunk.9 (entrée) : question +71 %, modifiés +4 % ; trunk.10 (entrée) : question +71 %, modifiés +6 % | confirmée |
| test | 16 | trunk.9 (entrée) : question +80 %, modifiés -10 % ; trunk.10 (entrée) : question +79 %, modifiés -11 % | confirmée |

**P2.** À l'entrée de la couche 11, restaurer les marqueurs restaure au moins 50 % de Δm.

| jeu | paires | médianes | verdict |
|---|---|---|---|
| selection | 16 | trunk.11 (entrée) : +65 % | confirmée |
| test | 19 | trunk.11 (entrée) : +60 % | confirmée |

**P3.** Parmi les 16 têtes de l'attention 10, la tête 6 a le plus grand effet de débruitage aux marqueurs.

| jeu | paires | médianes | verdict |
|---|---|---|---|
| selection | 16 | trois premières : trunk.10.attn.h6 +38 %, trunk.10.attn.h3 +7 %, trunk.10.attn.h14 +4 % | confirmée |
| test | 19 | trois premières : trunk.10.attn.h6 +47 %, trunk.10.attn.h11 +5 %, trunk.10.attn.h3 +5 % | confirmée |

**P4.** Avant l'attention 8 (entrée de la couche 8), restaurer les tokens modifiés restaure au moins 50 % de Δm.

| jeu | paires | médianes | verdict |
|---|---|---|---|
| selection | 16 | trunk.8 (entrée) : +77 % | confirmée |
| test | 19 | trunk.8 (entrée) : +65 % | confirmée |

## Traçage du flux résiduel

Part de Δm restaurée (D) ou perdue (N) quand on remplace le flux résiduel, à une coupe, aux seules positions d'un rôle. Médiane sur les paires du jeu.

### D, jeu selection

| coupe | modifiés | contexte | question | options | marqueurs | délimiteurs |
|---|---|---|---|---|---|---|
| trunk.0 (entrée) | +100 % | +0 % | +0 % | +0 % | +0 % | +0 % |
| trunk.1 (entrée) | +99 % | +0 % | +0 % | +0 % | +0 % | +0 % |
| trunk.2 (entrée) | +99 % | +1 % | +0 % | +0 % | +0 % | +0 % |
| trunk.3 (entrée) | +100 % | -1 % | +1 % | -0 % | +0 % | -0 % |
| trunk.4 (entrée) | +98 % | -2 % | +2 % | -0 % | +0 % | -0 % |
| trunk.5 (entrée) | +98 % | -2 % | +2 % | +0 % | +0 % | -1 % |
| trunk.6 (entrée) | +82 % | +4 % | +27 % | +1 % | -0 % | -1 % |
| trunk.7 (entrée) | +83 % | +3 % | +28 % | +1 % | -0 % | -1 % |
| trunk.8 (entrée) | +77 % | +9 % | +35 % | +1 % | -0 % | +1 % |
| trunk.9 (entrée) | +8 % | +2 % | +62 % | +8 % | +1 % | -0 % |
| trunk.10 (entrée) | +11 % | +3 % | +62 % | +8 % | +2 % | -0 % |
| trunk.11 (entrée) | -2 % | -1 % | +13 % | +31 % | +65 % | +8 % |
| trunk.12 (entrée) | -2 % | -1 % | +12 % | +30 % | +70 % | +6 % |
| trunk.13 (entrée) | +0 % | -1 % | +3 % | +5 % | +84 % | +6 % |
| trunk.14 (entrée) | +0 % | -1 % | +4 % | +1 % | +87 % | +4 % |
| trunk.15 (entrée) | -0 % | -0 % | -0 % | +0 % | +98 % | +0 % |
| sortie du tronc | -0 % | -0 % | -0 % | -0 % | +98 % | -0 % |

### N, jeu selection

| coupe | modifiés | contexte | question | options | marqueurs | délimiteurs |
|---|---|---|---|---|---|---|
| trunk.0 (entrée) | +100 % | +0 % | +0 % | +0 % | +0 % | +0 % |
| trunk.1 (entrée) | +100 % | +1 % | +0 % | +0 % | +0 % | +0 % |
| trunk.2 (entrée) | +99 % | +0 % | +0 % | +0 % | +0 % | +0 % |
| trunk.3 (entrée) | +103 % | -1 % | +0 % | -0 % | +0 % | -0 % |
| trunk.4 (entrée) | +106 % | -1 % | +0 % | -0 % | +0 % | -0 % |
| trunk.5 (entrée) | +104 % | -2 % | -0 % | -0 % | -0 % | -0 % |
| trunk.6 (entrée) | +66 % | +3 % | +10 % | +0 % | +0 % | +0 % |
| trunk.7 (entrée) | +56 % | +2 % | +10 % | +0 % | +0 % | +0 % |
| trunk.8 (entrée) | +53 % | +11 % | +10 % | +0 % | +0 % | +0 % |
| trunk.9 (entrée) | +10 % | +3 % | +67 % | +7 % | -0 % | -0 % |
| trunk.10 (entrée) | +15 % | +2 % | +67 % | +7 % | -0 % | -0 % |
| trunk.11 (entrée) | +1 % | +0 % | +5 % | +14 % | +48 % | +5 % |
| trunk.12 (entrée) | +1 % | +0 % | +7 % | +12 % | +59 % | +3 % |
| trunk.13 (entrée) | -0 % | -0 % | +6 % | -0 % | +90 % | +2 % |
| trunk.14 (entrée) | +0 % | -0 % | +5 % | +0 % | +91 % | -1 % |
| trunk.15 (entrée) | -0 % | +0 % | -0 % | -0 % | +98 % | +0 % |
| sortie du tronc | +0 % | +0 % | -0 % | -0 % | +101 % | +0 % |

### D, jeu test

| coupe | modifiés | contexte | question | options | marqueurs | délimiteurs |
|---|---|---|---|---|---|---|
| trunk.0 (entrée) | +100 % | +0 % | +0 % | +0 % | +0 % | +0 % |
| trunk.1 (entrée) | +100 % | +0 % | +0 % | +0 % | +0 % | +0 % |
| trunk.2 (entrée) | +100 % | +1 % | +0 % | +0 % | +0 % | +0 % |
| trunk.3 (entrée) | +97 % | +2 % | +3 % | -0 % | -0 % | -0 % |
| trunk.4 (entrée) | +97 % | -0 % | +3 % | -0 % | -0 % | -0 % |
| trunk.5 (entrée) | +98 % | +1 % | +4 % | -0 % | -0 % | +0 % |
| trunk.6 (entrée) | +69 % | +8 % | +35 % | +1 % | +1 % | +1 % |
| trunk.7 (entrée) | +66 % | +5 % | +37 % | +1 % | +0 % | +1 % |
| trunk.8 (entrée) | +65 % | +1 % | +38 % | +1 % | +0 % | +1 % |
| trunk.9 (entrée) | -3 % | +2 % | +71 % | +6 % | +1 % | +1 % |
| trunk.10 (entrée) | -1 % | +2 % | +69 % | +5 % | +2 % | +1 % |
| trunk.11 (entrée) | -1 % | -2 % | +1 % | +38 % | +60 % | +5 % |
| trunk.12 (entrée) | -0 % | -2 % | +3 % | +33 % | +65 % | +4 % |
| trunk.13 (entrée) | -0 % | -1 % | -1 % | +6 % | +91 % | +7 % |
| trunk.14 (entrée) | -0 % | -1 % | -1 % | +2 % | +94 % | +6 % |
| trunk.15 (entrée) | -0 % | -0 % | -0 % | +2 % | +99 % | +0 % |
| sortie du tronc | -0 % | +0 % | -0 % | -0 % | +100 % | -0 % |

### N, jeu test

| coupe | modifiés | contexte | question | options | marqueurs | délimiteurs |
|---|---|---|---|---|---|---|
| trunk.0 (entrée) | +100 % | +0 % | +0 % | +0 % | +0 % | +0 % |
| trunk.1 (entrée) | +100 % | +0 % | +0 % | +0 % | +0 % | +0 % |
| trunk.2 (entrée) | +99 % | +0 % | +0 % | +0 % | +0 % | -0 % |
| trunk.3 (entrée) | +92 % | +1 % | +0 % | +0 % | +0 % | -0 % |
| trunk.4 (entrée) | +93 % | +2 % | +0 % | -0 % | +0 % | -0 % |
| trunk.5 (entrée) | +88 % | +2 % | +0 % | -0 % | +0 % | -0 % |
| trunk.6 (entrée) | +45 % | +7 % | +13 % | +0 % | +0 % | -0 % |
| trunk.7 (entrée) | +42 % | +6 % | +13 % | +1 % | +0 % | -0 % |
| trunk.8 (entrée) | +61 % | +5 % | +13 % | +1 % | +0 % | -0 % |
| trunk.9 (entrée) | +16 % | +1 % | +79 % | +4 % | -1 % | +1 % |
| trunk.10 (entrée) | +17 % | +3 % | +79 % | +3 % | -1 % | +1 % |
| trunk.11 (entrée) | +0 % | +1 % | +3 % | +20 % | +39 % | +7 % |
| trunk.12 (entrée) | +0 % | +0 % | +4 % | +22 % | +52 % | +6 % |
| trunk.13 (entrée) | -0 % | -1 % | +6 % | +1 % | +91 % | +5 % |
| trunk.14 (entrée) | -0 % | -1 % | +6 % | -2 % | +98 % | +4 % |
| trunk.15 (entrée) | +0 % | +0 % | -1 % | +1 % | +97 % | -1 % |
| sortie du tronc | -0 % | +0 % | -1 % | +1 % | +101 % | +0 % |

## Localisation contrefactuelle

« Quitte » : première coupe où restaurer les seuls tokens modifiés restaure moins de 50 % de Δm (intervention) ou où ils portent moins de 50 % de la conductance (attribution). « Atteint » : première coupe où les seuls marqueurs en restaurent (ou en portent) au moins 50 %. La différence de divergence part donc des tokens modifiés dans la couche qui précède « quitte », et arrive aux marqueurs dans la couche qui précède « atteint ». Écart : rang de la coupe d'intervention moins rang de la coupe d'attribution.

| jeu | paire | quitte (interv.) | quitte (attrib.) | écart | atteint (interv.) | atteint (attrib.) | écart |
|---|---|---|---|---|---|---|---|
| selection | sky | trunk.11 (entrée) | trunk.6 (entrée) | 5 | trunk.11 (entrée) | trunk.11 (entrée) | 0 |
| selection | drink | trunk.9 (entrée) | trunk.8 (entrée) | 1 | trunk.11 (entrée) | trunk.11 (entrée) | 0 |
| selection | fever | trunk.9 (entrée) | trunk.9 (entrée) | 0 | trunk.11 (entrée) | trunk.11 (entrée) | 0 |
| selection | door | trunk.6 (entrée) | trunk.8 (entrée) | -2 | trunk.11 (entrée) | trunk.13 (entrée) | -2 |
| selection | light | trunk.9 (entrée) | trunk.9 (entrée) | 0 | trunk.11 (entrée) | trunk.13 (entrée) | -2 |
| selection | age | trunk.11 (entrée) | trunk.2 (entrée) | 9 | trunk.9 (entrée) | trunk.9 (entrée) | 0 |
| selection | order | trunk.9 (entrée) | trunk.9 (entrée) | 0 | trunk.11 (entrée) | trunk.12 (entrée) | -1 |
| selection | city | trunk.3 (entrée) | trunk.6 (entrée) | -3 | trunk.12 (entrée) | trunk.13 (entrée) | -1 |
| selection | basket | trunk.1 (entrée) | trunk.1 (entrée) | 0 | trunk.9 (entrée) | trunk.9 (entrée) | 0 |
| selection | ask_drink | trunk.11 (entrée) | trunk.11 (entrée) | 0 | trunk.11 (entrée) | trunk.13 (entrée) | -2 |
| selection | ask_day | trunk.10 (entrée) | trunk.8 (entrée) | 2 | trunk.13 (entrée) | trunk.13 (entrée) | 0 |
| selection | exam | trunk.9 (entrée) | trunk.9 (entrée) | 0 | trunk.11 (entrée) | trunk.12 (entrée) | -1 |
| selection | subscribed | trunk.9 (entrée) | trunk.6 (entrée) | 3 | trunk.15 (entrée) | trunk.11 (entrée) | 4 |
| selection | cancel | trunk.9 (entrée) | trunk.9 (entrée) | 0 | trunk.11 (entrée) | trunk.11 (entrée) | 0 |
| selection | payment | trunk.8 (entrée) | trunk.9 (entrée) | -1 | trunk.11 (entrée) | trunk.11 (entrée) | 0 |
| selection | weight | trunk.11 (entrée) | trunk.6 (entrée) | 5 | trunk.11 (entrée) | trunk.11 (entrée) | 0 |
| test | train | trunk.8 (entrée) | trunk.6 (entrée) | 2 | trunk.11 (entrée) | trunk.11 (entrée) | 0 |
| test | pet | trunk.6 (entrée) | trunk.9 (entrée) | -3 | trunk.11 (entrée) | trunk.13 (entrée) | -2 |
| test | rain | trunk.6 (entrée) | trunk.6 (entrée) | 0 | trunk.11 (entrée) | trunk.13 (entrée) | -2 |
| test | flight | trunk.9 (entrée) | trunk.9 (entrée) | 0 | trunk.13 (entrée) | trunk.13 (entrée) | 0 |
| test | allergy | trunk.9 (entrée) | trunk.6 (entrée) | 3 | trunk.11 (entrée) | trunk.13 (entrée) | -2 |
| test | charging | trunk.9 (entrée) | trunk.9 (entrée) | 0 | trunk.11 (entrée) | trunk.11 (entrée) | 0 |
| test | test_result | trunk.9 (entrée) | trunk.9 (entrée) | 0 | trunk.11 (entrée) | trunk.11 (entrée) | 0 |
| test | coin | trunk.9 (entrée) | trunk.9 (entrée) | 0 | trunk.13 (entrée) | trunk.13 (entrée) | 0 |
| test | login | trunk.11 (entrée) | trunk.11 (entrée) | 0 | trunk.11 (entrée) | trunk.11 (entrée) | 0 |
| test | refund | trunk.8 (entrée) | trunk.6 (entrée) | 2 | trunk.11 (entrée) | trunk.11 (entrée) | 0 |
| test | ask_color | trunk.11 (entrée) | trunk.11 (entrée) | 0 | trunk.11 (entrée) | trunk.12 (entrée) | -1 |
| test | ask_language | trunk.11 (entrée) | trunk.11 (entrée) | 0 | trunk.11 (entrée) | trunk.11 (entrée) | 0 |
| test | ask_office | trunk.10 (entrée) | trunk.11 (entrée) | -1 | trunk.14 (entrée) | trunk.15 (entrée) | -1 |
| test | locked | trunk.6 (entrée) | trunk.6 (entrée) | 0 | trunk.11 (entrée) | trunk.11 (entrée) | 0 |
| test | water | trunk.9 (entrée) | trunk.6 (entrée) | 3 | trunk.11 (entrée) | trunk.13 (entrée) | -2 |
| test | baby | trunk.9 (entrée) | trunk.6 (entrée) | 3 | trunk.11 (entrée) | trunk.11 (entrée) | 0 |
| test | milk | trunk.6 (entrée) | trunk.3 (entrée) | 3 | trunk.11 (entrée) | trunk.12 (entrée) | -1 |
| test | price | trunk.9 (entrée) | trunk.11 (entrée) | -2 | trunk.12 (entrée) | trunk.11 (entrée) | 1 |
| test | fridge | trunk.11 (entrée) | trunk.11 (entrée) | 0 | trunk.12 (entrée) | trunk.13 (entrée) | -1 |

- Jeu selection : « quitte » à la même coupe dans 7 paires sur 16 (écart médian 0.0) ; « atteint » à la même coupe dans 9 sur 16 (écart médian 0.0).
- Jeu test : « quitte » à la même coupe dans 10 paires sur 19 (écart médian 0) ; « atteint » à la même coupe dans 10 sur 19 (écart médian 0).

## Classements

### Composants entiers

Effets du composant remplacé à toutes ses positions, et sa conductance (C). Médianes.

| composant | N sél. | D sél. | C sél. | N test | D test | C test |
|---|---|---|---|---|---|---|
| trunk.0.conv | +1 % | +0 % | +3 % | +0 % | +2 % | -1 % |
| trunk.0.mlp | +27 % | +53 % | +54 % | +23 % | +66 % | +46 % |
| trunk.1.conv | +1 % | +0 % | +1 % | +0 % | +1 % | +2 % |
| trunk.1.mlp | -1 % | +2 % | +24 % | +1 % | +3 % | +14 % |
| trunk.2.attn | +1 % | -1 % | -2 % | +3 % | +11 % | +14 % |
| trunk.2.mlp | +0 % | +9 % | +26 % | +3 % | +14 % | +31 % |
| trunk.3.conv | -1 % | +1 % | +2 % | +2 % | +1 % | +1 % |
| trunk.3.mlp | -2 % | +5 % | +14 % | +1 % | +6 % | +24 % |
| trunk.4.conv | +2 % | +7 % | +8 % | -0 % | +2 % | +10 % |
| trunk.4.mlp | +40 % | +58 % | +62 % | +58 % | +69 % | +52 % |
| trunk.5.attn | +13 % | +27 % | +23 % | +27 % | +40 % | +49 % |
| trunk.5.mlp | +8 % | +22 % | +13 % | +6 % | +15 % | +9 % |
| trunk.6.conv | -2 % | +10 % | +18 % | +0 % | -4 % | +7 % |
| trunk.6.mlp | +8 % | +13 % | +12 % | +7 % | +17 % | +17 % |
| trunk.7.conv | +4 % | +12 % | +19 % | +4 % | +10 % | +6 % |
| trunk.7.mlp | +17 % | +42 % | +38 % | +13 % | +26 % | +21 % |
| trunk.8.attn | +71 % | +79 % | +66 % | +51 % | +60 % | +44 % |
| trunk.8.mlp | +20 % | +39 % | +13 % | +6 % | +21 % | +18 % |
| trunk.9.conv | +18 % | +29 % | +24 % | +14 % | +10 % | +11 % |
| trunk.9.mlp | +25 % | +50 % | +51 % | +34 % | +44 % | +42 % |
| trunk.10.attn | +100 % | +96 % | +96 % | +95 % | +93 % | +93 % |
| trunk.10.mlp | +40 % | +63 % | +53 % | +35 % | +58 % | +47 % |
| trunk.11.conv | +7 % | +18 % | +9 % | +6 % | +10 % | +9 % |
| trunk.11.mlp | +20 % | +34 % | +24 % | +23 % | +41 % | +29 % |
| trunk.12.attn | +18 % | +38 % | +34 % | +25 % | +42 % | +32 % |
| trunk.12.mlp | +13 % | +42 % | +23 % | +15 % | +32 % | +24 % |
| trunk.13.conv | +6 % | +13 % | +6 % | +6 % | +12 % | +7 % |
| trunk.13.mlp | +19 % | +30 % | +26 % | +19 % | +36 % | +26 % |
| trunk.14.attn | +29 % | +48 % | +36 % | +27 % | +57 % | +43 % |
| trunk.14.mlp | +39 % | +56 % | +49 % | +41 % | +60 % | +47 % |
| trunk.15.conv | +2 % | +7 % | +4 % | +4 % | +8 % | +8 % |
| trunk.15.mlp | +51 % | +80 % | +62 % | +48 % | +83 % | +64 % |
| head.0.attn | +5 % | +6 % | +5 % | +5 % | +6 % | +5 % |
| head.0.mlp | +89 % | +88 % | +88 % | +89 % | +91 % | +88 % |
| head.1.attn | +1 % | +0 % | +0 % | +1 % | +0 % | +1 % |
| head.1.mlp | +26 % | +19 % | +27 % | +20 % | +18 % | +26 % |

### Unités composant × rôle : les 20 premières du classement de H3

Classement fait sur le jeu de sélection (N médian décroissant, puis D médian).

| rang | unité | N sél. | D sél. | N test | D test | C sél. |
|---|---|---|---|---|---|---|
| 1 | head.0.mlp@marqueurs | +89 % | +89 % | +89 % | +91 % | +88 % |
| 2 | trunk.4.mlp@modifiés | +57 % | +55 % | +44 % | +70 % | +57 % |
| 3 | trunk.10.attn@marqueurs | +50 % | +63 % | +37 % | +60 % | +52 % |
| 4 | trunk.15.mlp@marqueurs | +49 % | +80 % | +47 % | +80 % | +61 % |
| 5 | trunk.14.mlp@marqueurs | +39 % | +55 % | +39 % | +61 % | +49 % |
| 6 | trunk.8.attn@question | +38 % | +75 % | +31 % | +61 % | +49 % |
| 7 | trunk.14.attn@marqueurs | +30 % | +47 % | +26 % | +54 % | +36 % |
| 8 | head.1.mlp@marqueurs | +26 % | +19 % | +20 % | +18 % | +27 % |
| 9 | trunk.0.mlp@modifiés | +25 % | +39 % | +23 % | +65 % | +50 % |
| 10 | trunk.9.conv@question | +17 % | +17 % | +8 % | +18 % | +20 % |
| 11 | trunk.10.mlp@marqueurs | +17 % | +39 % | +11 % | +32 % | +24 % |
| 12 | trunk.9.mlp@question | +17 % | +37 % | +15 % | +32 % | +30 % |
| 13 | trunk.13.mlp@marqueurs | +16 % | +24 % | +15 % | +34 % | +16 % |
| 14 | trunk.12.attn@marqueurs | +15 % | +32 % | +24 % | +39 % | +25 % |
| 15 | trunk.8.mlp@question | +14 % | +20 % | +5 % | +26 % | +16 % |
| 16 | trunk.10.attn@options | +13 % | +32 % | +18 % | +38 % | +21 % |
| 17 | trunk.11.mlp@marqueurs | +12 % | +22 % | +9 % | +19 % | +14 % |
| 18 | trunk.10.mlp@question | +10 % | +8 % | +10 % | +0 % | +5 % |
| 19 | trunk.10.mlp@options | +9 % | +20 % | +7 % | +20 % | +18 % |
| 20 | trunk.12.mlp@marqueurs | +8 % | +36 % | +13 % | +33 % | +17 % |

### Têtes entières : les 20 premières par N médian sur la sélection

| tête | N sél. | D sél. | N test | D test | D aux marqueurs sél. |
|---|---|---|---|---|---|
| trunk.10.attn.h6 | +58 % | +54 % | +70 % | +74 % | +38 % |
| trunk.10.attn.h11 | +22 % | +15 % | +15 % | +14 % | +4 % |
| trunk.8.attn.h13 | +17 % | +12 % | +10 % | +9 % | -0 % |
| trunk.10.attn.h3 | +9 % | +12 % | +4 % | +17 % | +7 % |
| trunk.12.attn.h12 | +9 % | +21 % | +10 % | +23 % | +21 % |
| trunk.12.attn.h13 | +9 % | +19 % | +14 % | +22 % | +16 % |
| trunk.8.attn.h7 | +8 % | +2 % | +7 % | +0 % | -0 % |
| trunk.8.attn.h12 | +8 % | +19 % | +7 % | +11 % | -0 % |
| trunk.8.attn.h6 | +7 % | +9 % | +3 % | -0 % | -0 % |
| trunk.10.attn.h1 | +4 % | -1 % | +1 % | -5 % | +1 % |
| trunk.14.attn.h9 | +4 % | +7 % | +3 % | +7 % | +8 % |
| trunk.8.attn.h5 | +3 % | +3 % | +3 % | +0 % | -0 % |
| trunk.14.attn.h5 | +3 % | +4 % | +4 % | +7 % | +4 % |
| trunk.10.attn.h8 | +3 % | +5 % | +1 % | +5 % | +4 % |
| trunk.10.attn.h10 | +3 % | +3 % | +3 % | +3 % | +1 % |
| trunk.10.attn.h0 | +3 % | -10 % | +6 % | -6 % | -7 % |
| trunk.10.attn.h2 | +3 % | +8 % | +3 % | +11 % | +4 % |
| trunk.14.attn.h12 | +2 % | +2 % | +3 % | +1 % | +2 % |
| trunk.5.attn.h2 | +2 % | +10 % | +3 % | +3 % | +0 % |
| trunk.14.attn.h3 | +2 % | +2 % | +2 % | +2 % | +2 % |

## Attribution contre intervention

Pour chaque paire, on compare la conductance (part de Δm) à l'effet N ou D des mêmes objets : accord des signes (sur les éléments dont les deux valeurs dépassent 1e-4 en unités de métrique), corrélation de rang de Spearman, et rappel des 10 premiers (part des 10 plus grands |effets| qui sont aussi parmi les 10 plus grandes |conductances|). Médianes sur les paires.

| objets | effet | jeu | accord des signes | Spearman | rappel des 10 premiers |
|---|---|---|---|---|---|
| unités composant × rôle (216) | N | selection | 70 % | +0.54 | 60 % |
| unités composant × rôle (216) | N | test | 68 % | +0.50 | 70 % |
| unités composant × rôle (216) | D | selection | 70 % | +0.55 | 70 % |
| unités composant × rôle (216) | D | test | 70 % | +0.58 | 70 % |
| composants entiers (36) | N | selection | 82 % | +0.68 | 70 % |
| composants entiers (36) | N | test | 83 % | +0.70 | 70 % |
| composants entiers (36) | D | selection | 82 % | +0.74 | 80 % |
| composants entiers (36) | D | test | 83 % | +0.77 | 70 % |
| têtes × rôle (576) | N | selection | 67 % | +0.44 | 50 % |
| têtes × rôle (576) | N | test | 65 % | +0.40 | 50 % |
| têtes × rôle (576) | D | selection | 69 % | +0.48 | 60 % |
| têtes × rôle (576) | D | test | 67 % | +0.46 | 60 % |
| têtes entières (96) | N | selection | 67 % | +0.58 | 60 % |
| têtes entières (96) | N | test | 68 % | +0.56 | 60 % |
| têtes entières (96) | D | selection | 73 % | +0.64 | 60 % |
| têtes entières (96) | D | test | 71 % | +0.55 | 60 % |
| cases du flux résiduel | N | selection | 71 % | +0.54 | 80 % |
| cases du flux résiduel | N | test | 70 % | +0.51 | 90 % |
| cases du flux résiduel | D | selection | 69 % | +0.51 | 80 % |
| cases du flux résiduel | D | test | 70 % | +0.49 | 80 % |

## Ensembles H2 et H3

H3 compte 77 unités : le plus court début du classement dont la suffisance médiane sur la sélection atteint 80 %.

| ensemble | unités | jeu | N | S | reproduction | inversion | p médiane | p ≤ 0,05 | N aléatoire | part du modèle |
|---|---|---|---|---|---|---|---|---|---|---|
| H2 | 8 | selection | +100 % | +0 % | 0% | 100% | 0.020 | 14/16 | +7 % | 2.5% |
| H2 | 8 | test | +100 % | +0 % | 0% | 100% | 0.010 | 18/19 | +10 % | 2.5% |
| H3 | 77 | selection | +100 % | +80 % | 90% | 100% | 0.010 | 15/16 | +5 % | 31.4% |
| H3 | 77 | test | +100 % | +72 % | 83% | 100% | 0.010 | 18/19 | +12 % | 31.4% |

Reproduction et inversion : sur les paires à inversion. « N aléatoire » : médiane, sur les paires, de la médiane des nécessités des 100 ensembles aléatoires de même taille.

### H2, paire par paire

| jeu | paire | inversion | N | S | reproduit | inverse | p | part |
|---|---|---|---|---|---|---|---|---|
| selection | sky | non | +100 % | -0 % | oui | oui | 0.010 | 2.5% |
| selection | drink | oui | +100 % | +0 % | non | oui | 0.020 | 2.4% |
| selection | fever | non | +95 % | -0 % | oui | oui | 0.020 | 1.9% |
| selection | door | non | +100 % | +1 % | oui | oui | 0.010 | 2.5% |
| selection | light | oui | +100 % | +0 % | non | oui | 0.010 | 2.5% |
| selection | age | non | +101 % | +17 % | oui | oui | 0.366 | 2.5% |
| selection | order | oui | +100 % | -0 % | non | oui | 0.010 | 2.0% |
| selection | city | non | +100 % | +0 % | oui | oui | 0.020 | 2.5% |
| selection | basket | oui | +97 % | +1 % | non | oui | 0.327 | 2.4% |
| selection | ask_drink | oui | +100 % | +0 % | non | oui | 0.020 | 2.5% |
| selection | ask_day | oui | +101 % | -0 % | non | oui | 0.010 | 2.4% |
| selection | exam | oui | +100 % | +0 % | non | oui | 0.010 | 2.5% |
| selection | subscribed | oui | +97 % | +1 % | non | oui | 0.050 | 2.0% |
| selection | cancel | non | +100 % | +1 % | oui | oui | 0.030 | 2.6% |
| selection | payment | oui | +101 % | +0 % | non | oui | 0.010 | 2.5% |
| selection | weight | oui | +101 % | +0 % | non | oui | 0.030 | 2.5% |
| test | train | non | +100 % | +0 % | oui | oui | 0.010 | 2.5% |
| test | pet | non | +100 % | +0 % | oui | oui | 0.010 | 2.6% |
| test | rain | non | +98 % | +2 % | oui | oui | 0.020 | 2.4% |
| test | flight | oui | +100 % | -0 % | non | oui | 0.020 | 1.9% |
| test | allergy | oui | +100 % | -0 % | non | oui | 0.010 | 2.4% |
| test | charging | oui | +99 % | +0 % | non | oui | 0.020 | 2.1% |
| test | test_result | oui | +102 % | +0 % | non | oui | 0.010 | 2.5% |
| test | coin | non | +100 % | +0 % | oui | oui | 0.010 | 2.5% |
| test | login | oui | +101 % | +0 % | non | oui | 0.010 | 2.0% |
| test | refund | oui | +101 % | +0 % | non | oui | 0.010 | 2.4% |
| test | ask_color | non | +100 % | +0 % | oui | oui | 0.010 | 2.5% |
| test | ask_language | oui | +100 % | +0 % | non | oui | 0.010 | 2.5% |
| test | ask_office | oui | +100 % | -0 % | non | oui | 0.050 | 1.8% |
| test | locked | oui | +99 % | +0 % | non | oui | 0.040 | 2.0% |
| test | water | oui | +101 % | +0 % | non | oui | 0.010 | 2.5% |
| test | baby | oui | +100 % | -3 % | non | oui | 0.010 | 2.5% |
| test | milk | non | +99 % | +1 % | oui | oui | 0.030 | 2.5% |
| test | price | oui | +101 % | +0 % | non | oui | 0.030 | 2.5% |
| test | fridge | non | +100 % | -0 % | oui | oui | 0.089 | 2.6% |

### H3, paire par paire

| jeu | paire | inversion | N | S | reproduit | inverse | p | part |
|---|---|---|---|---|---|---|---|---|
| selection | sky | non | +100 % | +88 % | oui | oui | 0.010 | 31.4% |
| selection | drink | oui | +100 % | +80 % | oui | oui | 0.010 | 31.4% |
| selection | fever | non | +100 % | +81 % | oui | oui | 0.010 | 29.7% |
| selection | door | non | +100 % | +37 % | oui | oui | 0.010 | 31.4% |
| selection | light | oui | +100 % | +46 % | oui | oui | 0.010 | 31.7% |
| selection | age | non | +100 % | +816 % | oui | oui | 0.178 | 31.7% |
| selection | order | oui | +100 % | +34 % | oui | oui | 0.010 | 29.6% |
| selection | city | non | +100 % | +30 % | oui | oui | 0.010 | 32.3% |
| selection | basket | oui | +100 % | +319 % | oui | oui | 0.040 | 30.5% |
| selection | ask_drink | oui | +100 % | +65 % | oui | oui | 0.010 | 30.7% |
| selection | ask_day | oui | +100 % | +82 % | oui | oui | 0.010 | 30.5% |
| selection | exam | oui | +100 % | +50 % | oui | oui | 0.010 | 32.3% |
| selection | subscribed | oui | +100 % | +132 % | oui | oui | 0.010 | 29.4% |
| selection | cancel | non | +100 % | +134 % | oui | oui | 0.010 | 32.7% |
| selection | payment | oui | +100 % | +59 % | oui | oui | 0.010 | 31.4% |
| selection | weight | oui | +100 % | +91 % | non | oui | 0.010 | 33.7% |
| test | train | non | +100 % | +84 % | oui | oui | 0.010 | 31.4% |
| test | pet | non | +100 % | +66 % | oui | oui | 0.010 | 32.1% |
| test | rain | non | +100 % | +146 % | oui | oui | 0.010 | 32.6% |
| test | flight | oui | +100 % | +4 % | non | oui | 0.040 | 28.9% |
| test | allergy | oui | +100 % | +88 % | oui | oui | 0.010 | 32.0% |
| test | charging | oui | +100 % | +93 % | oui | oui | 0.010 | 29.5% |
| test | test_result | oui | +100 % | +113 % | oui | oui | 0.010 | 31.7% |
| test | coin | non | +100 % | +76 % | oui | oui | 0.010 | 32.3% |
| test | login | oui | +100 % | +74 % | oui | oui | 0.010 | 28.8% |
| test | refund | oui | +100 % | +53 % | oui | oui | 0.010 | 32.0% |
| test | ask_color | non | +100 % | +72 % | oui | oui | 0.010 | 30.4% |
| test | ask_language | oui | +100 % | +78 % | oui | oui | 0.010 | 30.4% |
| test | ask_office | oui | +100 % | +40 % | oui | oui | 0.010 | 28.1% |
| test | locked | oui | +100 % | +25 % | non | oui | 0.040 | 29.0% |
| test | water | oui | +100 % | +71 % | oui | oui | 0.010 | 31.4% |
| test | baby | oui | +100 % | +101 % | oui | oui | 0.010 | 31.4% |
| test | milk | non | +100 % | +70 % | oui | oui | 0.010 | 31.4% |
| test | price | oui | +100 % | +66 % | oui | oui | 0.010 | 33.7% |
| test | fridge | non | +100 % | +9 % | oui | oui | 0.356 | 32.7% |

### Unités de H3

`head.0.mlp@marqueurs`, `trunk.4.mlp@modifiés`, `trunk.10.attn@marqueurs`, `trunk.15.mlp@marqueurs`, `trunk.14.mlp@marqueurs`, `trunk.8.attn@question`, `trunk.14.attn@marqueurs`, `head.1.mlp@marqueurs`, `trunk.0.mlp@modifiés`, `trunk.9.conv@question`, `trunk.10.mlp@marqueurs`, `trunk.9.mlp@question`, `trunk.13.mlp@marqueurs`, `trunk.12.attn@marqueurs`, `trunk.8.mlp@question`, `trunk.10.attn@options`, `trunk.11.mlp@marqueurs`, `trunk.10.mlp@question`, `trunk.10.mlp@options`, `trunk.12.mlp@marqueurs`, `trunk.8.attn@modifiés`, `trunk.10.attn@question`, `trunk.7.mlp@modifiés`, `trunk.8.attn@options`, `trunk.11.conv@marqueurs`, `trunk.11.mlp@question`, `trunk.6.mlp@modifiés`, `trunk.10.attn@délimiteurs`, `head.0.attn@marqueurs`, `trunk.12.attn@question`, `trunk.5.attn@question`, `trunk.13.mlp@question`, `trunk.8.mlp@options`, `trunk.11.conv@question`, `trunk.5.attn@contexte`, `trunk.13.conv@marqueurs`, `trunk.7.conv@modifiés`, `trunk.6.mlp@question`, `trunk.7.mlp@question`, `trunk.9.mlp@options`, `trunk.7.mlp@contexte`, `trunk.5.mlp@question`, `trunk.10.mlp@délimiteurs`, `trunk.12.mlp@question`, `trunk.11.mlp@options`, `trunk.12.mlp@délimiteurs`, `trunk.9.mlp@contexte`, `trunk.9.mlp@modifiés`, `trunk.5.mlp@modifiés`, `trunk.13.mlp@délimiteurs`, `trunk.1.mlp@modifiés`, `trunk.15.conv@marqueurs`, `trunk.5.attn@modifiés`, `trunk.2.mlp@modifiés`, `trunk.9.conv@modifiés`, `trunk.4.mlp@question`, `trunk.8.mlp@contexte`, `trunk.8.attn@contexte`, `trunk.13.mlp@options`, `trunk.13.conv@question`, `trunk.7.conv@question`, `head.1.attn@marqueurs`, `trunk.11.conv@options`, `trunk.8.mlp@modifiés`, `trunk.2.attn@modifiés`, `trunk.11.mlp@délimiteurs`, `trunk.2.mlp@question`, `trunk.4.conv@question`, `trunk.14.attn@options`, `trunk.13.conv@délimiteurs`, `trunk.9.conv@délimiteurs`, `trunk.0.conv@contexte`, `trunk.3.conv@modifiés`, `trunk.5.mlp@délimiteurs`, `trunk.15.mlp@options`, `trunk.15.mlp@délimiteurs`, `trunk.1.mlp@contexte`

### Courbes N(k) et S(k)

Médianes sur les paires, pour les k premières unités du classement.

| k | N sél. | S sél. | N test | S test |
|---|---|---|---|---|
| 1 | +89 % | +0 % | +89 % | +0 % |
| 2 | +94 % | +0 % | +96 % | +0 % |
| 4 | +99 % | -0 % | +99 % | -0 % |
| 8 | +100 % | -0 % | +100 % | +0 % |
| 16 | +100 % | +1 % | +100 % | +1 % |
| 32 | +100 % | +4 % | +100 % | +6 % |
| 64 | +100 % | +51 % | +100 % | +65 % |
| 77 | +100 % | +80 % | +100 % | +72 % |
| 128 | +100 % | +90 % | +100 % | +84 % |
| 216 | +100 % | +100 % | +100 % | +100 % |

## Critères de sortie

- [x] 1. jeu de test (taille, inversions, JSON, question seule)
- [x] 2. boucle recopiée = API au bit près
- [x] 3. interventions exactes (identité, coupes complètes, univers)
- [x] 4. D et N mesurés partout
- [x] 5. conductance complète à 1 % et comparée
- [x] 6. H2 et H3 mesurés sur les deux jeux
- [x] 7. prédictions et localisation évaluées
- Critère 8 (chaque script passe de bout en bout) : ce rapport n'est écrit que si tous les résultats existent ; voir `step_3/README.md` pour les exécutions.
