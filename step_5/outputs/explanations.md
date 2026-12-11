# Justifications

Sur les 11 paires où l'écriture directe a été mesurée, la plus forte est chaque fois head.0.mlp@marqueurs.

# sky

Jeu : selection.

On compare deux contextes qui posent la même question : « Is the sky blue? ». Le premier : « The sky is blue. ». Le second : « The sky is green. ».

Le modèle ne répond pas par une phrase. Il donne un score : le poids de oui, moins le poids de non. Un score positif veut dire que oui l'emporte.

Sur le premier texte, le score vaut +9,9. Sur le second, il vaut +1,0. L'écart, premier moins second, vaut +8,9. Les deux scores sont positifs : le modèle penche vers oui dans les deux textes.

Les deux entrées diffèrent par les morceaux relevés par la mesure : « blue » contre « green » (les morceaux qui changent d'un texte à l'autre). Ce sont les endroits d'où la différence entre les deux textes entre dans le calcul.

Si, pendant le calcul du premier texte, on remplace ce qu'écrivent les 200 composants testés par ce qu'ils écrivent sur le second, le score devient +1,0. L'écart perd +100,0 %. Ce score a le signe du second texte.

Ces 200 composants couvrent 95,7 % des cases du modèle sur ce texte. Ce n'est pas un petit groupe tenu pour responsable de la réponse : la mesure dit quelle part de l'écart ces composants portent, elle ne dit pas qu'ils sont le plus petit mécanisme.

Si on ne garde que leurs écritures et qu'on remplace tout le reste par les écritures du second texte, le score devient +8,4. Il reste +82,5 % de l'écart. C'est au moins le seuil utilisé pour constituer l'ensemble. L'ensemble plus petit de 77 composants, mesuré à part sur la même paire, en garde +87,6 %.

On n'a pas comparé ces 200 composants à d'autres groupes de même taille : il n'en reste pas assez en dehors. Pour les 77 composants, la comparaison a été faite. Aucun des 100 groupes tirés au hasard ne fait au moins aussi bien (p = 0,010). C'est plus rare que 5 groupes sur 100.

On a aussi mesuré ce qu'un composant écrit seul, en figeant tout le calcul après lui. Parmi les 77 composants de l'ensemble plus petit, l'écriture directe la plus forte est le premier bloc qui écrit là où oui et non sont lus (head.0.mlp@marqueurs). Remplacer cette écriture par celle de l'autre texte retire +61,7 % de l'écart. L'écrire dans l'autre texte en restaure +69,8 %. Le suivant est le second bloc qui écrit là où oui et non sont lus (head.1.mlp@marqueurs) : il en retire +21,9 %.

Rien ici n'explique un texte pris seul. Les deux textes sont nécessaires à la comparaison.

# drink

Jeu : selection.

On compare deux contextes qui posent la même question : « Did Anna order coffee? ». Le premier : « Anna ordered coffee, not tea. ». Le second : « Anna ordered tea, not coffee. ».

Le modèle ne répond pas par une phrase. Il donne un score : le poids de oui, moins le poids de non. Un score positif veut dire que oui l'emporte.

Sur le premier texte, le score vaut +5,4. Sur le second, il vaut -0,5. L'écart, premier moins second, vaut +5,9. Les deux scores ne penchent pas du même côté.

Les deux entrées diffèrent par les morceaux relevés par la mesure : « coffee » contre « tea » (les morceaux qui changent d'un texte à l'autre) ; « tea » contre « coffee » (les morceaux qui changent d'un texte à l'autre). Ce sont les endroits d'où la différence entre les deux textes entre dans le calcul.

Si, pendant le calcul du premier texte, on remplace ce qu'écrivent les 200 composants testés par ce qu'ils écrivent sur le second, le score devient -0,5. L'écart perd +100,0 %. Ce score a le signe du second texte.

Ces 200 composants couvrent 95,0 % des cases du modèle sur ce texte. Ce n'est pas un petit groupe tenu pour responsable de la réponse : la mesure dit quelle part de l'écart ces composants portent, elle ne dit pas qu'ils sont le plus petit mécanisme.

Si on ne garde que leurs écritures et qu'on remplace tout le reste par les écritures du second texte, le score devient +4,4. Il reste +82,9 % de l'écart. C'est au moins le seuil utilisé pour constituer l'ensemble. L'ensemble plus petit de 77 composants, mesuré à part sur la même paire, en garde +79,6 %.

On n'a pas comparé ces 200 composants à d'autres groupes de même taille : il n'en reste pas assez en dehors. Pour les 77 composants, la comparaison a été faite. Aucun des 100 groupes tirés au hasard ne fait au moins aussi bien (p = 0,010). C'est plus rare que 5 groupes sur 100.

On a aussi mesuré ce qu'un composant écrit seul, en figeant tout le calcul après lui. Parmi les 77 composants de l'ensemble plus petit, l'écriture directe la plus forte est le premier bloc qui écrit là où oui et non sont lus (head.0.mlp@marqueurs). Remplacer cette écriture par celle de l'autre texte retire +68,6 % de l'écart. L'écrire dans l'autre texte en restaure +62,7 %. Le suivant est le second bloc qui écrit là où oui et non sont lus (head.1.mlp@marqueurs) : il en retire +29,1 %.

Rien ici n'explique un texte pris seul. Les deux textes sont nécessaires à la comparaison.

# fever

Jeu : selection.

On compare deux contextes qui posent la même question : « Does the patient have a fever? ». Le premier : « {"patient": "P-102", "temperature_c": 39.2} ». Le second : « {"patient": "P-102", "temperature_c": 36.8} ».

Le modèle ne répond pas par une phrase. Il donne un score : le poids de oui, moins le poids de non. Un score positif veut dire que oui l'emporte.

Sur le premier texte, le score vaut +7,9. Sur le second, il vaut +6,7. L'écart, premier moins second, vaut +1,1. Les deux scores sont positifs : le modèle penche vers oui dans les deux textes.

Les deux entrées diffèrent par les morceaux relevés par la mesure : « 39 » contre « 36 » (les morceaux qui changent d'un texte à l'autre) ; « 2 » contre « 8 » (les morceaux qui changent d'un texte à l'autre). Ce sont les endroits d'où la différence entre les deux textes entre dans le calcul.

Si, pendant le calcul du premier texte, on remplace ce qu'écrivent les 200 composants testés par ce qu'ils écrivent sur le second, le score devient +6,7. L'écart perd +100,0 %. Ce score a le signe du second texte.

Ces 200 composants couvrent 92,5 % des cases du modèle sur ce texte. Ce n'est pas un petit groupe tenu pour responsable de la réponse : la mesure dit quelle part de l'écart ces composants portent, elle ne dit pas qu'ils sont le plus petit mécanisme.

Si on ne garde que leurs écritures et qu'on remplace tout le reste par les écritures du second texte, le score devient +7,8. Il reste +90,5 % de l'écart. C'est au moins le seuil utilisé pour constituer l'ensemble. L'ensemble plus petit de 77 composants, mesuré à part sur la même paire, en garde +80,7 %.

On n'a pas comparé ces 200 composants à d'autres groupes de même taille : il n'en reste pas assez en dehors. Pour les 77 composants, la comparaison a été faite. Aucun des 100 groupes tirés au hasard ne fait au moins aussi bien (p = 0,010). C'est plus rare que 5 groupes sur 100.

On a aussi mesuré ce qu'un composant écrit seul, en figeant tout le calcul après lui. Parmi les 77 composants de l'ensemble plus petit, l'écriture directe la plus forte est le premier bloc qui écrit là où oui et non sont lus (head.0.mlp@marqueurs). Remplacer cette écriture par celle de l'autre texte retire +56,9 % de l'écart. L'écrire dans l'autre texte en restaure +59,9 %. Le suivant est le second bloc qui écrit là où oui et non sont lus (head.1.mlp@marqueurs) : il en retire +28,4 %.

Rien ici n'explique un texte pris seul. Les deux textes sont nécessaires à la comparaison.

# door

Jeu : selection.

On compare deux contextes qui posent la même question : « Is the door open? ». Le premier : « The door is open. ». Le second : « The door is closed. ».

Le modèle ne répond pas par une phrase. Il donne un score : le poids de oui, moins le poids de non. Un score positif veut dire que oui l'emporte.

Sur le premier texte, le score vaut +11,2. Sur le second, il vaut +4,2. L'écart, premier moins second, vaut +7,0. Les deux scores sont positifs : le modèle penche vers oui dans les deux textes.

Les deux entrées diffèrent par les morceaux relevés par la mesure : « open » contre « closed » (les morceaux qui changent d'un texte à l'autre). Ce sont les endroits d'où la différence entre les deux textes entre dans le calcul.

Si, pendant le calcul du premier texte, on remplace ce qu'écrivent les 200 composants testés par ce qu'ils écrivent sur le second, le score devient +4,2. L'écart perd +100,0 %. Ce score a le signe du second texte.

Ces 200 composants couvrent 95,7 % des cases du modèle sur ce texte. Ce n'est pas un petit groupe tenu pour responsable de la réponse : la mesure dit quelle part de l'écart ces composants portent, elle ne dit pas qu'ils sont le plus petit mécanisme.

Si on ne garde que leurs écritures et qu'on remplace tout le reste par les écritures du second texte, le score devient +9,8. Il reste +80,6 % de l'écart. C'est au moins le seuil utilisé pour constituer l'ensemble. L'ensemble plus petit de 77 composants, mesuré à part sur la même paire, en garde +37,2 %.

On n'a pas comparé ces 200 composants à d'autres groupes de même taille : il n'en reste pas assez en dehors. Pour les 77 composants, la comparaison a été faite. Aucun des 100 groupes tirés au hasard ne fait au moins aussi bien (p = 0,010). C'est plus rare que 5 groupes sur 100.

On a aussi mesuré ce qu'un composant écrit seul, en figeant tout le calcul après lui. Parmi les 77 composants de l'ensemble plus petit, l'écriture directe la plus forte est le premier bloc qui écrit là où oui et non sont lus (head.0.mlp@marqueurs). Remplacer cette écriture par celle de l'autre texte retire +67,2 % de l'écart. L'écrire dans l'autre texte en restaure +61,1 %. Le suivant est le second bloc qui écrit là où oui et non sont lus (head.1.mlp@marqueurs) : il en retire +30,2 %.

Rien ici n'explique un texte pris seul. Les deux textes sont nécessaires à la comparaison.

# light

Jeu : selection.

On compare deux contextes qui posent la même question : « Is the kitchen light on? ». Le premier : « The kitchen light is on. ». Le second : « The kitchen light is off. ».

Le modèle ne répond pas par une phrase. Il donne un score : le poids de oui, moins le poids de non. Un score positif veut dire que oui l'emporte.

Sur le premier texte, le score vaut +10,8. Sur le second, il vaut -2,3. L'écart, premier moins second, vaut +13,1. Les deux scores ne penchent pas du même côté.

Les deux entrées diffèrent par les morceaux relevés par la mesure : « on » contre « off » (les morceaux qui changent d'un texte à l'autre). Ce sont les endroits d'où la différence entre les deux textes entre dans le calcul.

Si, pendant le calcul du premier texte, on remplace ce qu'écrivent les 200 composants testés par ce qu'ils écrivent sur le second, le score devient -2,3. L'écart perd +100,0 %. Ce score a le signe du second texte.

Ces 200 composants couvrent 95,3 % des cases du modèle sur ce texte. Ce n'est pas un petit groupe tenu pour responsable de la réponse : la mesure dit quelle part de l'écart ces composants portent, elle ne dit pas qu'ils sont le plus petit mécanisme.

Si on ne garde que leurs écritures et qu'on remplace tout le reste par les écritures du second texte, le score devient +8,9. Il reste +85,6 % de l'écart. C'est au moins le seuil utilisé pour constituer l'ensemble. L'ensemble plus petit de 77 composants, mesuré à part sur la même paire, en garde +46,0 %.

On n'a pas comparé ces 200 composants à d'autres groupes de même taille : il n'en reste pas assez en dehors. Pour les 77 composants, la comparaison a été faite. Aucun des 100 groupes tirés au hasard ne fait au moins aussi bien (p = 0,010). C'est plus rare que 5 groupes sur 100.

On a aussi mesuré ce qu'un composant écrit seul, en figeant tout le calcul après lui. Parmi les 77 composants de l'ensemble plus petit, l'écriture directe la plus forte est le premier bloc qui écrit là où oui et non sont lus (head.0.mlp@marqueurs). Remplacer cette écriture par celle de l'autre texte retire +78,6 % de l'écart. L'écrire dans l'autre texte en restaure +61,9 %. Le suivant est le second bloc qui écrit là où oui et non sont lus (head.1.mlp@marqueurs) : il en retire +28,8 %.

Rien ici n'explique un texte pris seul. Les deux textes sont nécessaires à la comparaison.

# age

Jeu : selection.

On compare deux contextes qui posent la même question : « Is Paul older than Marie? ». Le premier : « Paul is older than Marie. ». Le second : « Paul is younger than Marie. ».

Le modèle ne répond pas par une phrase. Il donne un score : le poids de oui, moins le poids de non. Un score positif veut dire que oui l'emporte.

Sur le premier texte, le score vaut +2,8. Sur le second, il vaut +2,9. L'écart, premier moins second, vaut -0,1. Les deux scores sont positifs : le modèle penche vers oui dans les deux textes.

Les deux entrées diffèrent par les morceaux relevés par la mesure : « older » contre « younger » (les morceaux qui changent d'un texte à l'autre). Ce sont les endroits d'où la différence entre les deux textes entre dans le calcul.

Si, pendant le calcul du premier texte, on remplace ce qu'écrivent les 200 composants testés par ce qu'ils écrivent sur le second, le score devient +2,9. L'écart perd +100,0 %. Ce score a le signe du second texte.

Ces 200 composants couvrent 95,3 % des cases du modèle sur ce texte. Ce n'est pas un petit groupe tenu pour responsable de la réponse : la mesure dit quelle part de l'écart ces composants portent, elle ne dit pas qu'ils sont le plus petit mécanisme.

Si on ne garde que leurs écritures et qu'on remplace tout le reste par les écritures du second texte, le score devient +4,9. Il reste -2982,3 % de l'écart. La part est négative : le remplacement renverse le sens de l'écart. L'ensemble plus petit de 77 composants, mesuré à part sur la même paire, en garde +816,4 %.

On n'a pas comparé ces 200 composants à d'autres groupes de même taille : il n'en reste pas assez en dehors. Pour les 77 composants, la comparaison a été faite. Sur 100 groupes tirés au hasard, 17 font au moins aussi bien (p = 0,178). Ce n'est pas plus rare que 5 groupes sur 100.

On a aussi mesuré ce qu'un composant écrit seul, en figeant tout le calcul après lui. Parmi les 77 composants de l'ensemble plus petit, l'écriture directe la plus forte est le premier bloc qui écrit là où oui et non sont lus (head.0.mlp@marqueurs). Remplacer cette écriture par celle de l'autre texte retire +59,1 % de l'écart. L'écrire dans l'autre texte en restaure +43,9 %. Le suivant est trunk.15.mlp@marqueurs : il en retire +41,2 %.

Rien ici n'explique un texte pris seul. Les deux textes sont nécessaires à la comparaison.

# order

Jeu : selection.

On compare deux contextes qui posent la même question : « Has the order been shipped? ». Le premier : « {"order": "A-17", "status": "shipped"} ». Le second : « {"order": "A-17", "status": "returned"} ».

Le modèle ne répond pas par une phrase. Il donne un score : le poids de oui, moins le poids de non. Un score positif veut dire que oui l'emporte.

Sur le premier texte, le score vaut +9,6. Sur le second, il vaut -4,3. L'écart, premier moins second, vaut +13,9. Les deux scores ne penchent pas du même côté.

Les deux entrées diffèrent par les morceaux relevés par la mesure : « sh » contre « return » (les morceaux qui changent d'un texte à l'autre) ; « ipped » contre « ed » (les morceaux qui changent d'un texte à l'autre). Ce sont les endroits d'où la différence entre les deux textes entre dans le calcul.

Si, pendant le calcul du premier texte, on remplace ce qu'écrivent les 200 composants testés par ce qu'ils écrivent sur le second, le score devient -4,3. L'écart perd +100,0 %. Ce score a le signe du second texte.

Ces 200 composants couvrent 92,8 % des cases du modèle sur ce texte. Ce n'est pas un petit groupe tenu pour responsable de la réponse : la mesure dit quelle part de l'écart ces composants portent, elle ne dit pas qu'ils sont le plus petit mécanisme.

Si on ne garde que leurs écritures et qu'on remplace tout le reste par les écritures du second texte, le score devient -0,1. Il reste +30,1 % de l'écart. C'est moins de la moitié de l'écart : cet ensemble n'en porte pas l'essentiel. L'ensemble plus petit de 77 composants, mesuré à part sur la même paire, en garde +34,1 %.

On n'a pas comparé ces 200 composants à d'autres groupes de même taille : il n'en reste pas assez en dehors. Pour les 77 composants, la comparaison a été faite. Aucun des 100 groupes tirés au hasard ne fait au moins aussi bien (p = 0,010). C'est plus rare que 5 groupes sur 100.

On a aussi mesuré ce qu'un composant écrit seul, en figeant tout le calcul après lui. Parmi les 77 composants de l'ensemble plus petit, l'écriture directe la plus forte est le premier bloc qui écrit là où oui et non sont lus (head.0.mlp@marqueurs). Remplacer cette écriture par celle de l'autre texte retire +60,7 % de l'écart. L'écrire dans l'autre texte en restaure +75,1 %. Le suivant est le second bloc qui écrit là où oui et non sont lus (head.1.mlp@marqueurs) : il en retire +17,1 %.

Rien ici n'explique un texte pris seul. Les deux textes sont nécessaires à la comparaison.

# city

Jeu : selection.

On compare deux contextes qui posent la même question : « Does Lena live in Paris? ». Le premier : « Lena lives in Paris. ». Le second : « Lena lives in Rome. ».

Le modèle ne répond pas par une phrase. Il donne un score : le poids de oui, moins le poids de non. Un score positif veut dire que oui l'emporte.

Sur le premier texte, le score vaut +10,7. Sur le second, il vaut +0,1. L'écart, premier moins second, vaut +10,5. Les deux scores sont positifs : le modèle penche vers oui dans les deux textes.

Les deux entrées diffèrent par les morceaux relevés par la mesure : « Paris » contre « Rome » (les morceaux qui changent d'un texte à l'autre). Ce sont les endroits d'où la différence entre les deux textes entre dans le calcul.

Si, pendant le calcul du premier texte, on remplace ce qu'écrivent les 200 composants testés par ce qu'ils écrivent sur le second, le score devient +0,1. L'écart perd +100,0 %. Ce score a le signe du second texte.

Ces 200 composants couvrent 95,3 % des cases du modèle sur ce texte. Ce n'est pas un petit groupe tenu pour responsable de la réponse : la mesure dit quelle part de l'écart ces composants portent, elle ne dit pas qu'ils sont le plus petit mécanisme.

Si on ne garde que leurs écritures et qu'on remplace tout le reste par les écritures du second texte, le score devient +8,8. Il reste +82,0 % de l'écart. C'est au moins le seuil utilisé pour constituer l'ensemble. L'ensemble plus petit de 77 composants, mesuré à part sur la même paire, en garde +30,2 %.

On n'a pas comparé ces 200 composants à d'autres groupes de même taille : il n'en reste pas assez en dehors. Pour les 77 composants, la comparaison a été faite. Aucun des 100 groupes tirés au hasard ne fait au moins aussi bien (p = 0,010). C'est plus rare que 5 groupes sur 100.

On a aussi mesuré ce qu'un composant écrit seul, en figeant tout le calcul après lui. Parmi les 77 composants de l'ensemble plus petit, l'écriture directe la plus forte est le premier bloc qui écrit là où oui et non sont lus (head.0.mlp@marqueurs). Remplacer cette écriture par celle de l'autre texte retire +75,3 % de l'écart. L'écrire dans l'autre texte en restaure +54,6 %. Le suivant est le second bloc qui écrit là où oui et non sont lus (head.1.mlp@marqueurs) : il en retire +36,8 %.

Rien ici n'explique un texte pris seul. Les deux textes sont nécessaires à la comparaison.

# basket

Jeu : selection.

On compare deux contextes qui posent la même question : « Is the basket empty? ». Le premier : « There are no apples in the basket. ». Le second : « There are three apples in the basket. ».

Le modèle ne répond pas par une phrase. Il donne un score : le poids de oui, moins le poids de non. Un score positif veut dire que oui l'emporte.

Sur le premier texte, le score vaut -0,0. Sur le second, il vaut +0,4. L'écart, premier moins second, vaut -0,5. Les deux scores ne penchent pas du même côté.

Les deux entrées diffèrent par les morceaux relevés par la mesure : « no » contre « three » (les morceaux qui changent d'un texte à l'autre). Ce sont les endroits d'où la différence entre les deux textes entre dans le calcul.

Si, pendant le calcul du premier texte, on remplace ce qu'écrivent les 200 composants testés par ce qu'ils écrivent sur le second, le score devient +0,4. L'écart perd +100,0 %. Ce score a le signe du second texte.

Ces 200 composants couvrent 94,7 % des cases du modèle sur ce texte. Ce n'est pas un petit groupe tenu pour responsable de la réponse : la mesure dit quelle part de l'écart ces composants portent, elle ne dit pas qu'ils sont le plus petit mécanisme.

Si on ne garde que leurs écritures et qu'on remplace tout le reste par les écritures du second texte, le score devient +1,2. Il reste -180,3 % de l'écart. La part est négative : le remplacement renverse le sens de l'écart. L'ensemble plus petit de 77 composants, mesuré à part sur la même paire, en garde +319,4 %.

On n'a pas comparé ces 200 composants à d'autres groupes de même taille : il n'en reste pas assez en dehors. Pour les 77 composants, la comparaison a été faite. Sur 100 groupes tirés au hasard, 3 font au moins aussi bien (p = 0,040). C'est plus rare que 5 groupes sur 100.

On a aussi mesuré ce qu'un composant écrit seul, en figeant tout le calcul après lui. Parmi les 77 composants de l'ensemble plus petit, l'écriture directe la plus forte est le premier bloc qui écrit là où oui et non sont lus (head.0.mlp@marqueurs). Remplacer cette écriture par celle de l'autre texte retire +137,7 % de l'écart. L'écrire dans l'autre texte en restaure +4,0 %. Le suivant est le second bloc qui écrit là où oui et non sont lus (head.1.mlp@marqueurs) : il en retire +77,1 %.

Rien ici n'explique un texte pris seul. Les deux textes sont nécessaires à la comparaison.

# ask_drink

Jeu : selection.

On compare deux questions sur le même contexte « Anna ordered tea. ». La première demande : « Did Anna order tea? ». La seconde : « Did Anna order coffee? ».

Le modèle ne répond pas par une phrase. Il donne un score : le poids de oui, moins le poids de non. Un score positif veut dire que oui l'emporte.

Sur le premier texte, le score vaut +7,7. Sur le second, il vaut -0,8. L'écart, premier moins second, vaut +8,5. Les deux scores ne penchent pas du même côté.

Les deux entrées diffèrent par les morceaux relevés par la mesure : « tea » contre « coffee » (les morceaux qui changent d'un texte à l'autre). Ce sont les endroits d'où la différence entre les deux textes entre dans le calcul.

Si, pendant le calcul du premier texte, on remplace ce qu'écrivent les 200 composants testés par ce qu'ils écrivent sur le second, le score devient -0,8. L'écart perd +100,0 %. Ce score a le signe du second texte.

Ces 200 composants couvrent 95,7 % des cases du modèle sur ce texte. Ce n'est pas un petit groupe tenu pour responsable de la réponse : la mesure dit quelle part de l'écart ces composants portent, elle ne dit pas qu'ils sont le plus petit mécanisme.

Si on ne garde que leurs écritures et qu'on remplace tout le reste par les écritures du second texte, le score devient +0,5. Il reste +15,7 % de l'écart. C'est moins de la moitié de l'écart : cet ensemble n'en porte pas l'essentiel. L'ensemble plus petit de 77 composants, mesuré à part sur la même paire, en garde +65,1 %.

On n'a pas comparé ces 200 composants à d'autres groupes de même taille : il n'en reste pas assez en dehors. Pour les 77 composants, la comparaison a été faite. Aucun des 100 groupes tirés au hasard ne fait au moins aussi bien (p = 0,010). C'est plus rare que 5 groupes sur 100.

On a aussi mesuré ce qu'un composant écrit seul, en figeant tout le calcul après lui. Parmi les 77 composants de l'ensemble plus petit, l'écriture directe la plus forte est le premier bloc qui écrit là où oui et non sont lus (head.0.mlp@marqueurs). Remplacer cette écriture par celle de l'autre texte retire +68,9 % de l'écart. L'écrire dans l'autre texte en restaure +55,3 %. Le suivant est le second bloc qui écrit là où oui et non sont lus (head.1.mlp@marqueurs) : il en retire +36,4 %.

Rien ici n'explique un texte pris seul. Les deux textes sont nécessaires à la comparaison.

# ask_day

Jeu : selection.

On compare deux questions sur le même contexte « The meeting was moved to Friday. ». La première demande : « Is the meeting on Friday? ». La seconde : « Is the meeting on Monday? ».

Le modèle ne répond pas par une phrase. Il donne un score : le poids de oui, moins le poids de non. Un score positif veut dire que oui l'emporte.

Sur le premier texte, le score vaut +4,0. Sur le second, il vaut -0,5. L'écart, premier moins second, vaut +4,5. Les deux scores ne penchent pas du même côté.

Les deux entrées diffèrent par les morceaux relevés par la mesure : « Friday » contre « Monday » (les morceaux qui changent d'un texte à l'autre). Ce sont les endroits d'où la différence entre les deux textes entre dans le calcul.

Si, pendant le calcul du premier texte, on remplace ce qu'écrivent les 200 composants testés par ce qu'ils écrivent sur le second, le score devient -0,5. L'écart perd +100,0 %. Ce score a le signe du second texte.

Ces 200 composants couvrent 94,7 % des cases du modèle sur ce texte. Ce n'est pas un petit groupe tenu pour responsable de la réponse : la mesure dit quelle part de l'écart ces composants portent, elle ne dit pas qu'ils sont le plus petit mécanisme.

Si on ne garde que leurs écritures et qu'on remplace tout le reste par les écritures du second texte, le score devient +0,2. Il reste +14,7 % de l'écart. C'est moins de la moitié de l'écart : cet ensemble n'en porte pas l'essentiel. L'ensemble plus petit de 77 composants, mesuré à part sur la même paire, en garde +81,6 %.

On n'a pas comparé ces 200 composants à d'autres groupes de même taille : il n'en reste pas assez en dehors. Pour les 77 composants, la comparaison a été faite. Aucun des 100 groupes tirés au hasard ne fait au moins aussi bien (p = 0,010). C'est plus rare que 5 groupes sur 100.

On a aussi mesuré ce qu'un composant écrit seul, en figeant tout le calcul après lui. Parmi les 77 composants de l'ensemble plus petit, l'écriture directe la plus forte est le premier bloc qui écrit là où oui et non sont lus (head.0.mlp@marqueurs). Remplacer cette écriture par celle de l'autre texte retire +69,0 % de l'écart. L'écrire dans l'autre texte en restaure +67,7 %. Le suivant est le second bloc qui écrit là où oui et non sont lus (head.1.mlp@marqueurs) : il en retire +23,1 %.

Rien ici n'explique un texte pris seul. Les deux textes sont nécessaires à la comparaison.

# exam

Jeu : selection.

On compare deux contextes qui posent la même question : « Did the student pass the exam? ». Le premier : « The student passed the exam. ». Le second : « The student failed the exam. ».

Le modèle ne répond pas par une phrase. Il donne un score : le poids de oui, moins le poids de non. Un score positif veut dire que oui l'emporte.

Sur le premier texte, le score vaut +9,5. Sur le second, il vaut -6,2. L'écart, premier moins second, vaut +15,7. Les deux scores ne penchent pas du même côté.

Les deux entrées diffèrent par les morceaux relevés par la mesure : « passed » contre « failed » (les morceaux qui changent d'un texte à l'autre). Ce sont les endroits d'où la différence entre les deux textes entre dans le calcul.

Si, pendant le calcul du premier texte, on remplace ce qu'écrivent les 200 composants testés par ce qu'ils écrivent sur le second, le score devient -6,2. L'écart perd +100,0 %. Ce score a le signe du second texte.

Ces 200 composants couvrent 95,3 % des cases du modèle sur ce texte. Ce n'est pas un petit groupe tenu pour responsable de la réponse : la mesure dit quelle part de l'écart ces composants portent, elle ne dit pas qu'ils sont le plus petit mécanisme.

Si on ne garde que leurs écritures et qu'on remplace tout le reste par les écritures du second texte, le score devient +6,6. Il reste +81,4 % de l'écart. C'est au moins le seuil utilisé pour constituer l'ensemble. L'ensemble plus petit de 77 composants, mesuré à part sur la même paire, en garde +50,1 %.

On n'a pas comparé ces 200 composants à d'autres groupes de même taille : il n'en reste pas assez en dehors. Pour les 77 composants, la comparaison a été faite. Aucun des 100 groupes tirés au hasard ne fait au moins aussi bien (p = 0,010). C'est plus rare que 5 groupes sur 100.

Le trajet d'un composant vers un autre n'a pas été mesuré sur cette paire. Aucune écriture interne précise n'est donc nommée.

Rien ici n'explique un texte pris seul. Les deux textes sont nécessaires à la comparaison.

# subscribed

Jeu : selection.

On compare deux contextes qui posent la même question : « Is the user subscribed? ». Le premier : « {"user": "u-31", "subscribed": true} ». Le second : « {"user": "u-31", "subscribed": false} ».

Le modèle ne répond pas par une phrase. Il donne un score : le poids de oui, moins le poids de non. Un score positif veut dire que oui l'emporte.

Sur le premier texte, le score vaut +0,1. Sur le second, il vaut -4,5. L'écart, premier moins second, vaut +4,5. Les deux scores ne penchent pas du même côté.

Les deux entrées diffèrent par les morceaux relevés par la mesure : « true » contre « false » (les morceaux qui changent d'un texte à l'autre). Ce sont les endroits d'où la différence entre les deux textes entre dans le calcul.

Si, pendant le calcul du premier texte, on remplace ce qu'écrivent les 200 composants testés par ce qu'ils écrivent sur le second, le score devient -4,5. L'écart perd +100,0 %. Ce score a le signe du second texte.

Ces 200 composants couvrent 93,0 % des cases du modèle sur ce texte. Ce n'est pas un petit groupe tenu pour responsable de la réponse : la mesure dit quelle part de l'écart ces composants portent, elle ne dit pas qu'ils sont le plus petit mécanisme.

Si on ne garde que leurs écritures et qu'on remplace tout le reste par les écritures du second texte, le score devient +0,0. Il reste +99,3 % de l'écart. C'est au moins le seuil utilisé pour constituer l'ensemble. L'ensemble plus petit de 77 composants, mesuré à part sur la même paire, en garde +132,2 %.

On n'a pas comparé ces 200 composants à d'autres groupes de même taille : il n'en reste pas assez en dehors. Pour les 77 composants, la comparaison a été faite. Aucun des 100 groupes tirés au hasard ne fait au moins aussi bien (p = 0,010). C'est plus rare que 5 groupes sur 100.

Le trajet d'un composant vers un autre n'a pas été mesuré sur cette paire. Aucune écriture interne précise n'est donc nommée.

Rien ici n'explique un texte pris seul. Les deux textes sont nécessaires à la comparaison.

# cancel

Jeu : selection.

On compare deux contextes qui posent la même question : « Does the customer want to cancel? ». Le premier : « Please cancel my subscription. ». Le second : « Please renew my subscription. ».

Le modèle ne répond pas par une phrase. Il donne un score : le poids de oui, moins le poids de non. Un score positif veut dire que oui l'emporte.

Sur le premier texte, le score vaut +8,3. Sur le second, il vaut +0,3. L'écart, premier moins second, vaut +7,9. Les deux scores sont positifs : le modèle penche vers oui dans les deux textes.

Les deux entrées diffèrent par les morceaux relevés par la mesure : « cancel » contre « renew » (les morceaux qui changent d'un texte à l'autre). Ce sont les endroits d'où la différence entre les deux textes entre dans le calcul.

Si, pendant le calcul du premier texte, on remplace ce qu'écrivent les 200 composants testés par ce qu'ils écrivent sur le second, le score devient +0,3. L'écart perd +100,0 %. Ce score a le signe du second texte.

Ces 200 composants couvrent 95,6 % des cases du modèle sur ce texte. Ce n'est pas un petit groupe tenu pour responsable de la réponse : la mesure dit quelle part de l'écart ces composants portent, elle ne dit pas qu'ils sont le plus petit mécanisme.

Si on ne garde que leurs écritures et qu'on remplace tout le reste par les écritures du second texte, le score devient +6,9. Il reste +83,0 % de l'écart. C'est au moins le seuil utilisé pour constituer l'ensemble. L'ensemble plus petit de 77 composants, mesuré à part sur la même paire, en garde +134,4 %.

On n'a pas comparé ces 200 composants à d'autres groupes de même taille : il n'en reste pas assez en dehors. Pour les 77 composants, la comparaison a été faite. Aucun des 100 groupes tirés au hasard ne fait au moins aussi bien (p = 0,010). C'est plus rare que 5 groupes sur 100.

Le trajet d'un composant vers un autre n'a pas été mesuré sur cette paire. Aucune écriture interne précise n'est donc nommée.

Rien ici n'explique un texte pris seul. Les deux textes sont nécessaires à la comparaison.

# payment

Jeu : selection.

On compare deux contextes qui posent la même question : « Was the payment approved? ». Le premier : « The payment was approved. ». Le second : « The payment was rejected. ».

Le modèle ne répond pas par une phrase. Il donne un score : le poids de oui, moins le poids de non. Un score positif veut dire que oui l'emporte.

Sur le premier texte, le score vaut +7,6. Sur le second, il vaut -8,0. L'écart, premier moins second, vaut +15,5. Les deux scores ne penchent pas du même côté.

Les deux entrées diffèrent par les morceaux relevés par la mesure : « approved » contre « rejected » (les morceaux qui changent d'un texte à l'autre). Ce sont les endroits d'où la différence entre les deux textes entre dans le calcul.

Si, pendant le calcul du premier texte, on remplace ce qu'écrivent les 200 composants testés par ce qu'ils écrivent sur le second, le score devient -8,0. L'écart perd +100,0 %. Ce score a le signe du second texte.

Ces 200 composants couvrent 95,7 % des cases du modèle sur ce texte. Ce n'est pas un petit groupe tenu pour responsable de la réponse : la mesure dit quelle part de l'écart ces composants portent, elle ne dit pas qu'ils sont le plus petit mécanisme.

Si on ne garde que leurs écritures et qu'on remplace tout le reste par les écritures du second texte, le score devient +1,6. Il reste +61,6 % de l'écart. C'est plus de la moitié, et c'est sous le seuil utilisé pour constituer l'ensemble. L'ensemble plus petit de 77 composants, mesuré à part sur la même paire, en garde +58,5 %.

On n'a pas comparé ces 200 composants à d'autres groupes de même taille : il n'en reste pas assez en dehors. Pour les 77 composants, la comparaison a été faite. Aucun des 100 groupes tirés au hasard ne fait au moins aussi bien (p = 0,010). C'est plus rare que 5 groupes sur 100.

Le trajet d'un composant vers un autre n'a pas été mesuré sur cette paire. Aucune écriture interne précise n'est donc nommée.

Rien ici n'explique un texte pris seul. Les deux textes sont nécessaires à la comparaison.

# weight

Jeu : selection.

On compare deux contextes qui posent la même question : « Does the box weigh more than 10 kg? ». Le premier : « The box weighs 30 kg. ». Le second : « The box weighs 3 kg. ».

Le modèle ne répond pas par une phrase. Il donne un score : le poids de oui, moins le poids de non. Un score positif veut dire que oui l'emporte.

Sur le premier texte, le score vaut -0,2. Sur le second, il vaut +1,6. L'écart, premier moins second, vaut -1,7. Les deux scores ne penchent pas du même côté.

Les deux entrées diffèrent par les morceaux relevés par la mesure : « 30 » contre « 3 » (les morceaux qui changent d'un texte à l'autre). Ce sont les endroits d'où la différence entre les deux textes entre dans le calcul.

Si, pendant le calcul du premier texte, on remplace ce qu'écrivent les 200 composants testés par ce qu'ils écrivent sur le second, le score devient +1,6. L'écart perd +100,0 %. Ce score a le signe du second texte.

Ces 200 composants couvrent 95,0 % des cases du modèle sur ce texte. Ce n'est pas un petit groupe tenu pour responsable de la réponse : la mesure dit quelle part de l'écart ces composants portent, elle ne dit pas qu'ils sont le plus petit mécanisme.

Si on ne garde que leurs écritures et qu'on remplace tout le reste par les écritures du second texte, le score devient +0,3. Il reste +75,4 % de l'écart. C'est plus de la moitié, et c'est sous le seuil utilisé pour constituer l'ensemble. L'ensemble plus petit de 77 composants, mesuré à part sur la même paire, en garde +90,5 %.

On n'a pas comparé ces 200 composants à d'autres groupes de même taille : il n'en reste pas assez en dehors. Pour les 77 composants, la comparaison a été faite. Aucun des 100 groupes tirés au hasard ne fait au moins aussi bien (p = 0,010). C'est plus rare que 5 groupes sur 100.

Le trajet d'un composant vers un autre n'a pas été mesuré sur cette paire. Aucune écriture interne précise n'est donc nommée.

Rien ici n'explique un texte pris seul. Les deux textes sont nécessaires à la comparaison.

# train

Jeu : test.

On compare deux contextes qui posent la même question : « Is the train late? ». Le premier : « The train is late. ». Le second : « The train is early. ».

Le modèle ne répond pas par une phrase. Il donne un score : le poids de oui, moins le poids de non. Un score positif veut dire que oui l'emporte.

Sur le premier texte, le score vaut +10,1. Sur le second, il vaut +1,2. L'écart, premier moins second, vaut +8,9. Les deux scores sont positifs : le modèle penche vers oui dans les deux textes.

Les deux entrées diffèrent par les morceaux relevés par la mesure : « late » contre « early » (les morceaux qui changent d'un texte à l'autre). Ce sont les endroits d'où la différence entre les deux textes entre dans le calcul.

Si, pendant le calcul du premier texte, on remplace ce qu'écrivent les 200 composants testés par ce qu'ils écrivent sur le second, le score devient +1,2. L'écart perd +100,0 %. Ce score a le signe du second texte.

Ces 200 composants couvrent 95,7 % des cases du modèle sur ce texte. Ce n'est pas un petit groupe tenu pour responsable de la réponse : la mesure dit quelle part de l'écart ces composants portent, elle ne dit pas qu'ils sont le plus petit mécanisme.

Si on ne garde que leurs écritures et qu'on remplace tout le reste par les écritures du second texte, le score devient +6,6. Il reste +60,5 % de l'écart. C'est plus de la moitié, et c'est sous le seuil utilisé pour constituer l'ensemble. L'ensemble plus petit de 77 composants, mesuré à part sur la même paire, en garde +84,4 %.

On n'a pas comparé ces 200 composants à d'autres groupes de même taille : il n'en reste pas assez en dehors. Pour les 77 composants, la comparaison a été faite. Aucun des 100 groupes tirés au hasard ne fait au moins aussi bien (p = 0,010). C'est plus rare que 5 groupes sur 100.

Le trajet d'un composant vers un autre n'a pas été mesuré sur cette paire. Aucune écriture interne précise n'est donc nommée.

Rien ici n'explique un texte pris seul. Les deux textes sont nécessaires à la comparaison.

# pet

Jeu : test.

On compare deux contextes qui posent la même question : « Does Tom have a dog? ». Le premier : « Tom has a dog. ». Le second : « Tom has a cat. ».

Le modèle ne répond pas par une phrase. Il donne un score : le poids de oui, moins le poids de non. Un score positif veut dire que oui l'emporte.

Sur le premier texte, le score vaut +6,8. Sur le second, il vaut +1,2. L'écart, premier moins second, vaut +5,6. Les deux scores sont positifs : le modèle penche vers oui dans les deux textes.

Les deux entrées diffèrent par les morceaux relevés par la mesure : « dog » contre « cat » (les morceaux qui changent d'un texte à l'autre). Ce sont les endroits d'où la différence entre les deux textes entre dans le calcul.

Si, pendant le calcul du premier texte, on remplace ce qu'écrivent les 200 composants testés par ce qu'ils écrivent sur le second, le score devient +1,2. L'écart perd +100,0 %. Ce score a le signe du second texte.

Ces 200 composants couvrent 95,6 % des cases du modèle sur ce texte. Ce n'est pas un petit groupe tenu pour responsable de la réponse : la mesure dit quelle part de l'écart ces composants portent, elle ne dit pas qu'ils sont le plus petit mécanisme.

Si on ne garde que leurs écritures et qu'on remplace tout le reste par les écritures du second texte, le score devient +4,6. Il reste +60,2 % de l'écart. C'est plus de la moitié, et c'est sous le seuil utilisé pour constituer l'ensemble. L'ensemble plus petit de 77 composants, mesuré à part sur la même paire, en garde +66,2 %.

On n'a pas comparé ces 200 composants à d'autres groupes de même taille : il n'en reste pas assez en dehors. Pour les 77 composants, la comparaison a été faite. Aucun des 100 groupes tirés au hasard ne fait au moins aussi bien (p = 0,010). C'est plus rare que 5 groupes sur 100.

Le trajet d'un composant vers un autre n'a pas été mesuré sur cette paire. Aucune écriture interne précise n'est donc nommée.

Rien ici n'explique un texte pris seul. Les deux textes sont nécessaires à la comparaison.

# rain

Jeu : test.

On compare deux contextes qui posent la même question : « Is it raining in Oslo? ». Le premier : « It is raining in Oslo. ». Le second : « It is snowing in Oslo. ».

Le modèle ne répond pas par une phrase. Il donne un score : le poids de oui, moins le poids de non. Un score positif veut dire que oui l'emporte.

Sur le premier texte, le score vaut +8,2. Sur le second, il vaut +6,5. L'écart, premier moins second, vaut +1,7. Les deux scores sont positifs : le modèle penche vers oui dans les deux textes.

Les deux entrées diffèrent par les morceaux relevés par la mesure : « ra » contre « snow » (les morceaux qui changent d'un texte à l'autre) ; « ining » contre « ing » (les morceaux qui changent d'un texte à l'autre). Ce sont les endroits d'où la différence entre les deux textes entre dans le calcul.

Si, pendant le calcul du premier texte, on remplace ce qu'écrivent les 200 composants testés par ce qu'ils écrivent sur le second, le score devient +6,5. L'écart perd +100,0 %. Ce score a le signe du second texte.

Ces 200 composants couvrent 95,0 % des cases du modèle sur ce texte. Ce n'est pas un petit groupe tenu pour responsable de la réponse : la mesure dit quelle part de l'écart ces composants portent, elle ne dit pas qu'ils sont le plus petit mécanisme.

Si on ne garde que leurs écritures et qu'on remplace tout le reste par les écritures du second texte, le score devient +9,2. Il reste +160,2 % de l'écart. C'est au moins le seuil utilisé pour constituer l'ensemble. C'est plus que l'écart entier : le remplacement l'amplifie. L'ensemble plus petit de 77 composants, mesuré à part sur la même paire, en garde +146,1 %.

On n'a pas comparé ces 200 composants à d'autres groupes de même taille : il n'en reste pas assez en dehors. Pour les 77 composants, la comparaison a été faite. Aucun des 100 groupes tirés au hasard ne fait au moins aussi bien (p = 0,010). C'est plus rare que 5 groupes sur 100.

Le trajet d'un composant vers un autre n'a pas été mesuré sur cette paire. Aucune écriture interne précise n'est donc nommée.

Rien ici n'explique un texte pris seul. Les deux textes sont nécessaires à la comparaison.

# flight

Jeu : test.

On compare deux contextes qui posent la même question : « Is the flight delayed? ». Le premier : « {"flight": "LH-400", "status": "delayed"} ». Le second : « {"flight": "LH-400", "status": "boarding"} ».

Le modèle ne répond pas par une phrase. Il donne un score : le poids de oui, moins le poids de non. Un score positif veut dire que oui l'emporte.

Sur le premier texte, le score vaut +11,4. Sur le second, il vaut -1,2. L'écart, premier moins second, vaut +12,6. Les deux scores ne penchent pas du même côté.

Les deux entrées diffèrent par les morceaux relevés par la mesure : « del » contre « board » (les morceaux qui changent d'un texte à l'autre) ; « ayed » contre « ing » (les morceaux qui changent d'un texte à l'autre). Ce sont les endroits d'où la différence entre les deux textes entre dans le calcul.

Si, pendant le calcul du premier texte, on remplace ce qu'écrivent les 200 composants testés par ce qu'ils écrivent sur le second, le score devient -1,2. L'écart perd +100,0 %. Ce score a le signe du second texte.

Ces 200 composants couvrent 92,6 % des cases du modèle sur ce texte. Ce n'est pas un petit groupe tenu pour responsable de la réponse : la mesure dit quelle part de l'écart ces composants portent, elle ne dit pas qu'ils sont le plus petit mécanisme.

Si on ne garde que leurs écritures et qu'on remplace tout le reste par les écritures du second texte, le score devient +3,1. Il reste +34,3 % de l'écart. C'est moins de la moitié de l'écart : cet ensemble n'en porte pas l'essentiel. L'ensemble plus petit de 77 composants, mesuré à part sur la même paire, en garde +4,3 %.

On n'a pas comparé ces 200 composants à d'autres groupes de même taille : il n'en reste pas assez en dehors. Pour les 77 composants, la comparaison a été faite. Sur 100 groupes tirés au hasard, 3 font au moins aussi bien (p = 0,040). C'est plus rare que 5 groupes sur 100.

Le trajet d'un composant vers un autre n'a pas été mesuré sur cette paire. Aucune écriture interne précise n'est donc nommée.

Rien ici n'explique un texte pris seul. Les deux textes sont nécessaires à la comparaison.

# allergy

Jeu : test.

On compare deux contextes qui posent la même question : « Is Mia allergic to eggs? ». Le premier : « Mia is allergic to eggs. ». Le second : « Mia is allergic to milk. ».

Le modèle ne répond pas par une phrase. Il donne un score : le poids de oui, moins le poids de non. Un score positif veut dire que oui l'emporte.

Sur le premier texte, le score vaut +9,2. Sur le second, il vaut -4,2. L'écart, premier moins second, vaut +13,4. Les deux scores ne penchent pas du même côté.

Les deux entrées diffèrent par les morceaux relevés par la mesure : « eggs » contre « milk » (les morceaux qui changent d'un texte à l'autre). Ce sont les endroits d'où la différence entre les deux textes entre dans le calcul.

Si, pendant le calcul du premier texte, on remplace ce qu'écrivent les 200 composants testés par ce qu'ils écrivent sur le second, le score devient -4,2. L'écart perd +100,0 %. Ce score a le signe du second texte.

Ces 200 composants couvrent 95,0 % des cases du modèle sur ce texte. Ce n'est pas un petit groupe tenu pour responsable de la réponse : la mesure dit quelle part de l'écart ces composants portent, elle ne dit pas qu'ils sont le plus petit mécanisme.

Si on ne garde que leurs écritures et qu'on remplace tout le reste par les écritures du second texte, le score devient +8,2. Il reste +92,3 % de l'écart. C'est au moins le seuil utilisé pour constituer l'ensemble. L'ensemble plus petit de 77 composants, mesuré à part sur la même paire, en garde +88,2 %.

On n'a pas comparé ces 200 composants à d'autres groupes de même taille : il n'en reste pas assez en dehors. Pour les 77 composants, la comparaison a été faite. Aucun des 100 groupes tirés au hasard ne fait au moins aussi bien (p = 0,010). C'est plus rare que 5 groupes sur 100.

Le trajet d'un composant vers un autre n'a pas été mesuré sur cette paire. Aucune écriture interne précise n'est donc nommée.

Rien ici n'explique un texte pris seul. Les deux textes sont nécessaires à la comparaison.

# charging

Jeu : test.

On compare deux contextes qui posent la même question : « Is the phone charging? ». Le premier : « {"device": "phone", "charging": true} ». Le second : « {"device": "phone", "charging": false} ».

Le modèle ne répond pas par une phrase. Il donne un score : le poids de oui, moins le poids de non. Un score positif veut dire que oui l'emporte.

Sur le premier texte, le score vaut +5,3. Sur le second, il vaut -4,1. L'écart, premier moins second, vaut +9,4. Les deux scores ne penchent pas du même côté.

Les deux entrées diffèrent par les morceaux relevés par la mesure : « true » contre « false » (les morceaux qui changent d'un texte à l'autre). Ce sont les endroits d'où la différence entre les deux textes entre dans le calcul.

Si, pendant le calcul du premier texte, on remplace ce qu'écrivent les 200 composants testés par ce qu'ils écrivent sur le second, le score devient -4,1. L'écart perd +100,0 %. Ce score a le signe du second texte.

Ces 200 composants couvrent 93,7 % des cases du modèle sur ce texte. Ce n'est pas un petit groupe tenu pour responsable de la réponse : la mesure dit quelle part de l'écart ces composants portent, elle ne dit pas qu'ils sont le plus petit mécanisme.

Si on ne garde que leurs écritures et qu'on remplace tout le reste par les écritures du second texte, le score devient +4,0. Il reste +85,9 % de l'écart. C'est au moins le seuil utilisé pour constituer l'ensemble. L'ensemble plus petit de 77 composants, mesuré à part sur la même paire, en garde +93,4 %.

On n'a pas comparé ces 200 composants à d'autres groupes de même taille : il n'en reste pas assez en dehors. Pour les 77 composants, la comparaison a été faite. Aucun des 100 groupes tirés au hasard ne fait au moins aussi bien (p = 0,010). C'est plus rare que 5 groupes sur 100.

Le trajet d'un composant vers un autre n'a pas été mesuré sur cette paire. Aucune écriture interne précise n'est donc nommée.

Rien ici n'explique un texte pris seul. Les deux textes sont nécessaires à la comparaison.

# test_result

Jeu : test.

On compare deux contextes qui posent la même question : « Is the test result positive? ». Le premier : « The test result is positive. ». Le second : « The test result is negative. ».

Le modèle ne répond pas par une phrase. Il donne un score : le poids de oui, moins le poids de non. Un score positif veut dire que oui l'emporte.

Sur le premier texte, le score vaut +7,1. Sur le second, il vaut -9,0. L'écart, premier moins second, vaut +16,1. Les deux scores ne penchent pas du même côté.

Les deux entrées diffèrent par les morceaux relevés par la mesure : « positive » contre « negative » (les morceaux qui changent d'un texte à l'autre). Ce sont les endroits d'où la différence entre les deux textes entre dans le calcul.

Si, pendant le calcul du premier texte, on remplace ce qu'écrivent les 200 composants testés par ce qu'ils écrivent sur le second, le score devient -9,0. L'écart perd +100,0 %. Ce score a le signe du second texte.

Ces 200 composants couvrent 95,3 % des cases du modèle sur ce texte. Ce n'est pas un petit groupe tenu pour responsable de la réponse : la mesure dit quelle part de l'écart ces composants portent, elle ne dit pas qu'ils sont le plus petit mécanisme.

Si on ne garde que leurs écritures et qu'on remplace tout le reste par les écritures du second texte, le score devient +5,8. Il reste +92,2 % de l'écart. C'est au moins le seuil utilisé pour constituer l'ensemble. L'ensemble plus petit de 77 composants, mesuré à part sur la même paire, en garde +113,4 %.

On n'a pas comparé ces 200 composants à d'autres groupes de même taille : il n'en reste pas assez en dehors. Pour les 77 composants, la comparaison a été faite. Aucun des 100 groupes tirés au hasard ne fait au moins aussi bien (p = 0,010). C'est plus rare que 5 groupes sur 100.

Le trajet d'un composant vers un autre n'a pas été mesuré sur cette paire. Aucune écriture interne précise n'est donc nommée.

Rien ici n'explique un texte pris seul. Les deux textes sont nécessaires à la comparaison.

# coin

Jeu : test.

On compare deux contextes qui posent la même question : « Did the coin land on heads? ». Le premier : « The coin landed on heads. ». Le second : « The coin landed on tails. ».

Le modèle ne répond pas par une phrase. Il donne un score : le poids de oui, moins le poids de non. Un score positif veut dire que oui l'emporte.

Sur le premier texte, le score vaut +7,3. Sur le second, il vaut +3,9. L'écart, premier moins second, vaut +3,3. Les deux scores sont positifs : le modèle penche vers oui dans les deux textes.

Les deux entrées diffèrent par les morceaux relevés par la mesure : « heads » contre « tails » (les morceaux qui changent d'un texte à l'autre). Ce sont les endroits d'où la différence entre les deux textes entre dans le calcul.

Si, pendant le calcul du premier texte, on remplace ce qu'écrivent les 200 composants testés par ce qu'ils écrivent sur le second, le score devient +3,9. L'écart perd +100,0 %. Ce score a le signe du second texte.

Ces 200 composants couvrent 95,3 % des cases du modèle sur ce texte. Ce n'est pas un petit groupe tenu pour responsable de la réponse : la mesure dit quelle part de l'écart ces composants portent, elle ne dit pas qu'ils sont le plus petit mécanisme.

Si on ne garde que leurs écritures et qu'on remplace tout le reste par les écritures du second texte, le score devient +6,5. Il reste +77,9 % de l'écart. C'est plus de la moitié, et c'est sous le seuil utilisé pour constituer l'ensemble. L'ensemble plus petit de 77 composants, mesuré à part sur la même paire, en garde +76,3 %.

On n'a pas comparé ces 200 composants à d'autres groupes de même taille : il n'en reste pas assez en dehors. Pour les 77 composants, la comparaison a été faite. Aucun des 100 groupes tirés au hasard ne fait au moins aussi bien (p = 0,010). C'est plus rare que 5 groupes sur 100.

Le trajet d'un composant vers un autre n'a pas été mesuré sur cette paire. Aucune écriture interne précise n'est donc nommée.

Rien ici n'explique un texte pris seul. Les deux textes sont nécessaires à la comparaison.

# login

Jeu : test.

On compare deux contextes qui posent la même question : « Did the login succeed? ». Le premier : « {"user": "k-7", "login": "ok"} ». Le second : « {"user": "k-7", "login": "error"} ».

Le modèle ne répond pas par une phrase. Il donne un score : le poids de oui, moins le poids de non. Un score positif veut dire que oui l'emporte.

Sur le premier texte, le score vaut +4,4. Sur le second, il vaut -8,7. L'écart, premier moins second, vaut +13,1. Les deux scores ne penchent pas du même côté.

Les deux entrées diffèrent par les morceaux relevés par la mesure : « ok » contre « error » (les morceaux qui changent d'un texte à l'autre). Ce sont les endroits d'où la différence entre les deux textes entre dans le calcul.

Si, pendant le calcul du premier texte, on remplace ce qu'écrivent les 200 composants testés par ce qu'ils écrivent sur le second, le score devient -8,7. L'écart perd +100,0 %. Ce score a le signe du second texte.

Ces 200 composants couvrent 93,0 % des cases du modèle sur ce texte. Ce n'est pas un petit groupe tenu pour responsable de la réponse : la mesure dit quelle part de l'écart ces composants portent, elle ne dit pas qu'ils sont le plus petit mécanisme.

Si on ne garde que leurs écritures et qu'on remplace tout le reste par les écritures du second texte, le score devient -2,1. Il reste +50,5 % de l'écart. C'est plus de la moitié, et c'est sous le seuil utilisé pour constituer l'ensemble. L'ensemble plus petit de 77 composants, mesuré à part sur la même paire, en garde +73,9 %.

On n'a pas comparé ces 200 composants à d'autres groupes de même taille : il n'en reste pas assez en dehors. Pour les 77 composants, la comparaison a été faite. Aucun des 100 groupes tirés au hasard ne fait au moins aussi bien (p = 0,010). C'est plus rare que 5 groupes sur 100.

Le trajet d'un composant vers un autre n'a pas été mesuré sur cette paire. Aucune écriture interne précise n'est donc nommée.

Rien ici n'explique un texte pris seul. Les deux textes sont nécessaires à la comparaison.

# refund

Jeu : test.

On compare deux contextes qui posent la même question : « Can the ticket be refunded? ». Le premier : « The ticket can be refunded. ». Le second : « The ticket cannot be refunded. ».

Le modèle ne répond pas par une phrase. Il donne un score : le poids de oui, moins le poids de non. Un score positif veut dire que oui l'emporte.

Sur le premier texte, le score vaut +6,3. Sur le second, il vaut -4,9. L'écart, premier moins second, vaut +11,2. Les deux scores ne penchent pas du même côté.

Les deux entrées diffèrent par les morceaux relevés par la mesure : « can » contre « cannot » (les morceaux qui changent d'un texte à l'autre). Ce sont les endroits d'où la différence entre les deux textes entre dans le calcul.

Si, pendant le calcul du premier texte, on remplace ce qu'écrivent les 200 composants testés par ce qu'ils écrivent sur le second, le score devient -4,9. L'écart perd +100,0 %. Ce score a le signe du second texte.

Ces 200 composants couvrent 95,0 % des cases du modèle sur ce texte. Ce n'est pas un petit groupe tenu pour responsable de la réponse : la mesure dit quelle part de l'écart ces composants portent, elle ne dit pas qu'ils sont le plus petit mécanisme.

Si on ne garde que leurs écritures et qu'on remplace tout le reste par les écritures du second texte, le score devient -2,1. Il reste +24,9 % de l'écart. C'est moins de la moitié de l'écart : cet ensemble n'en porte pas l'essentiel. L'ensemble plus petit de 77 composants, mesuré à part sur la même paire, en garde +53,1 %.

On n'a pas comparé ces 200 composants à d'autres groupes de même taille : il n'en reste pas assez en dehors. Pour les 77 composants, la comparaison a été faite. Aucun des 100 groupes tirés au hasard ne fait au moins aussi bien (p = 0,010). C'est plus rare que 5 groupes sur 100.

Le trajet d'un composant vers un autre n'a pas été mesuré sur cette paire. Aucune écriture interne précise n'est donc nommée.

Rien ici n'explique un texte pris seul. Les deux textes sont nécessaires à la comparaison.

# ask_color

Jeu : test.

On compare deux questions sur le même contexte « The car is red. ». La première demande : « Is the car red? ». La seconde : « Is the car blue? ».

Le modèle ne répond pas par une phrase. Il donne un score : le poids de oui, moins le poids de non. Un score positif veut dire que oui l'emporte.

Sur le premier texte, le score vaut +9,3. Sur le second, il vaut +1,1. L'écart, premier moins second, vaut +8,1. Les deux scores sont positifs : le modèle penche vers oui dans les deux textes.

Les deux entrées diffèrent par les morceaux relevés par la mesure : « red » contre « blue » (les morceaux qui changent d'un texte à l'autre). Ce sont les endroits d'où la différence entre les deux textes entre dans le calcul.

Si, pendant le calcul du premier texte, on remplace ce qu'écrivent les 200 composants testés par ce qu'ils écrivent sur le second, le score devient +1,1. L'écart perd +100,0 %. Ce score a le signe du second texte.

Ces 200 composants couvrent 95,4 % des cases du modèle sur ce texte. Ce n'est pas un petit groupe tenu pour responsable de la réponse : la mesure dit quelle part de l'écart ces composants portent, elle ne dit pas qu'ils sont le plus petit mécanisme.

Si on ne garde que leurs écritures et qu'on remplace tout le reste par les écritures du second texte, le score devient +4,0. Il reste +35,4 % de l'écart. C'est moins de la moitié de l'écart : cet ensemble n'en porte pas l'essentiel. L'ensemble plus petit de 77 composants, mesuré à part sur la même paire, en garde +72,1 %.

On n'a pas comparé ces 200 composants à d'autres groupes de même taille : il n'en reste pas assez en dehors. Pour les 77 composants, la comparaison a été faite. Aucun des 100 groupes tirés au hasard ne fait au moins aussi bien (p = 0,010). C'est plus rare que 5 groupes sur 100.

Le trajet d'un composant vers un autre n'a pas été mesuré sur cette paire. Aucune écriture interne précise n'est donc nommée.

Rien ici n'explique un texte pris seul. Les deux textes sont nécessaires à la comparaison.

# ask_language

Jeu : test.

On compare deux questions sur le même contexte « Leo speaks Spanish. ». La première demande : « Does Leo speak Spanish? ». La seconde : « Does Leo speak German? ».

Le modèle ne répond pas par une phrase. Il donne un score : le poids de oui, moins le poids de non. Un score positif veut dire que oui l'emporte.

Sur le premier texte, le score vaut +7,7. Sur le second, il vaut -6,1. L'écart, premier moins second, vaut +13,8. Les deux scores ne penchent pas du même côté.

Les deux entrées diffèrent par les morceaux relevés par la mesure : « Spanish » contre « German » (les morceaux qui changent d'un texte à l'autre). Ce sont les endroits d'où la différence entre les deux textes entre dans le calcul.

Si, pendant le calcul du premier texte, on remplace ce qu'écrivent les 200 composants testés par ce qu'ils écrivent sur le second, le score devient -6,1. L'écart perd +100,0 %. Ce score a le signe du second texte.

Ces 200 composants couvrent 95,4 % des cases du modèle sur ce texte. Ce n'est pas un petit groupe tenu pour responsable de la réponse : la mesure dit quelle part de l'écart ces composants portent, elle ne dit pas qu'ils sont le plus petit mécanisme.

Si on ne garde que leurs écritures et qu'on remplace tout le reste par les écritures du second texte, le score devient +1,4. Il reste +54,2 % de l'écart. C'est plus de la moitié, et c'est sous le seuil utilisé pour constituer l'ensemble. L'ensemble plus petit de 77 composants, mesuré à part sur la même paire, en garde +78,5 %.

On n'a pas comparé ces 200 composants à d'autres groupes de même taille : il n'en reste pas assez en dehors. Pour les 77 composants, la comparaison a été faite. Aucun des 100 groupes tirés au hasard ne fait au moins aussi bien (p = 0,010). C'est plus rare que 5 groupes sur 100.

Le trajet d'un composant vers un autre n'a pas été mesuré sur cette paire. Aucune écriture interne précise n'est donc nommée.

Rien ici n'explique un texte pris seul. Les deux textes sont nécessaires à la comparaison.

# ask_office

Jeu : test.

On compare deux questions sur le même contexte « {"employee": "E-55", "office": "Berlin"} ». La première demande : « Is the office in Berlin? ». La seconde : « Is the office in Madrid? ».

Le modèle ne répond pas par une phrase. Il donne un score : le poids de oui, moins le poids de non. Un score positif veut dire que oui l'emporte.

Sur le premier texte, le score vaut +3,6. Sur le second, il vaut -1,2. L'écart, premier moins second, vaut +4,8. Les deux scores ne penchent pas du même côté.

Les deux entrées diffèrent par les morceaux relevés par la mesure : « Berlin » contre « Madrid » (les morceaux qui changent d'un texte à l'autre). Ce sont les endroits d'où la différence entre les deux textes entre dans le calcul.

Si, pendant le calcul du premier texte, on remplace ce qu'écrivent les 200 composants testés par ce qu'ils écrivent sur le second, le score devient -1,2. L'écart perd +100,0 %. Ce score a le signe du second texte.

Ces 200 composants couvrent 92,2 % des cases du modèle sur ce texte. Ce n'est pas un petit groupe tenu pour responsable de la réponse : la mesure dit quelle part de l'écart ces composants portent, elle ne dit pas qu'ils sont le plus petit mécanisme.

Si on ne garde que leurs écritures et qu'on remplace tout le reste par les écritures du second texte, le score devient -0,4. Il reste +15,3 % de l'écart. C'est moins de la moitié de l'écart : cet ensemble n'en porte pas l'essentiel. L'ensemble plus petit de 77 composants, mesuré à part sur la même paire, en garde +39,5 %.

On n'a pas comparé ces 200 composants à d'autres groupes de même taille : il n'en reste pas assez en dehors. Pour les 77 composants, la comparaison a été faite. Aucun des 100 groupes tirés au hasard ne fait au moins aussi bien (p = 0,010). C'est plus rare que 5 groupes sur 100.

Le trajet d'un composant vers un autre n'a pas été mesuré sur cette paire. Aucune écriture interne précise n'est donc nommée.

Rien ici n'explique un texte pris seul. Les deux textes sont nécessaires à la comparaison.

# locked

Jeu : test.

On compare deux contextes qui posent la même question : « Is the account locked? ». Le premier : « {"account": "u-9", "locked": true} ». Le second : « {"account": "u-9", "locked": false} ».

Le modèle ne répond pas par une phrase. Il donne un score : le poids de oui, moins le poids de non. Un score positif veut dire que oui l'emporte.

Sur le premier texte, le score vaut +2,3. Sur le second, il vaut -1,1. L'écart, premier moins second, vaut +3,4. Les deux scores ne penchent pas du même côté.

Les deux entrées diffèrent par les morceaux relevés par la mesure : « true » contre « false » (les morceaux qui changent d'un texte à l'autre). Ce sont les endroits d'où la différence entre les deux textes entre dans le calcul.

Si, pendant le calcul du premier texte, on remplace ce qu'écrivent les 200 composants testés par ce qu'ils écrivent sur le second, le score devient -1,1. L'écart perd +100,0 %. Ce score a le signe du second texte.

Ces 200 composants couvrent 93,2 % des cases du modèle sur ce texte. Ce n'est pas un petit groupe tenu pour responsable de la réponse : la mesure dit quelle part de l'écart ces composants portent, elle ne dit pas qu'ils sont le plus petit mécanisme.

Si on ne garde que leurs écritures et qu'on remplace tout le reste par les écritures du second texte, le score devient -0,3. Il reste +23,7 % de l'écart. C'est moins de la moitié de l'écart : cet ensemble n'en porte pas l'essentiel. L'ensemble plus petit de 77 composants, mesuré à part sur la même paire, en garde +25,4 %.

On n'a pas comparé ces 200 composants à d'autres groupes de même taille : il n'en reste pas assez en dehors. Pour les 77 composants, la comparaison a été faite. Sur 100 groupes tirés au hasard, 3 font au moins aussi bien (p = 0,040). C'est plus rare que 5 groupes sur 100.

Le trajet d'un composant vers un autre n'a pas été mesuré sur cette paire. Aucune écriture interne précise n'est donc nommée.

Rien ici n'explique un texte pris seul. Les deux textes sont nécessaires à la comparaison.

# water

Jeu : test.

On compare deux contextes qui posent la même question : « Is the water boiling? ». Le premier : « The water is boiling. ». Le second : « The water is frozen. ».

Le modèle ne répond pas par une phrase. Il donne un score : le poids de oui, moins le poids de non. Un score positif veut dire que oui l'emporte.

Sur le premier texte, le score vaut +10,4. Sur le second, il vaut -4,5. L'écart, premier moins second, vaut +14,9. Les deux scores ne penchent pas du même côté.

Les deux entrées diffèrent par les morceaux relevés par la mesure : « boiling » contre « frozen » (les morceaux qui changent d'un texte à l'autre). Ce sont les endroits d'où la différence entre les deux textes entre dans le calcul.

Si, pendant le calcul du premier texte, on remplace ce qu'écrivent les 200 composants testés par ce qu'ils écrivent sur le second, le score devient -4,5. L'écart perd +100,0 %. Ce score a le signe du second texte.

Ces 200 composants couvrent 95,7 % des cases du modèle sur ce texte. Ce n'est pas un petit groupe tenu pour responsable de la réponse : la mesure dit quelle part de l'écart ces composants portent, elle ne dit pas qu'ils sont le plus petit mécanisme.

Si on ne garde que leurs écritures et qu'on remplace tout le reste par les écritures du second texte, le score devient +5,7. Il reste +68,3 % de l'écart. C'est plus de la moitié, et c'est sous le seuil utilisé pour constituer l'ensemble. L'ensemble plus petit de 77 composants, mesuré à part sur la même paire, en garde +70,8 %.

On n'a pas comparé ces 200 composants à d'autres groupes de même taille : il n'en reste pas assez en dehors. Pour les 77 composants, la comparaison a été faite. Aucun des 100 groupes tirés au hasard ne fait au moins aussi bien (p = 0,010). C'est plus rare que 5 groupes sur 100.

Le trajet d'un composant vers un autre n'a pas été mesuré sur cette paire. Aucune écriture interne précise n'est donc nommée.

Rien ici n'explique un texte pris seul. Les deux textes sont nécessaires à la comparaison.

# baby

Jeu : test.

On compare deux contextes qui posent la même question : « Is the baby asleep? ». Le premier : « The baby is asleep. ». Le second : « The baby is awake. ».

Le modèle ne répond pas par une phrase. Il donne un score : le poids de oui, moins le poids de non. Un score positif veut dire que oui l'emporte.

Sur le premier texte, le score vaut +8,5. Sur le second, il vaut -1,6. L'écart, premier moins second, vaut +10,1. Les deux scores ne penchent pas du même côté.

Les deux entrées diffèrent par les morceaux relevés par la mesure : « asleep » contre « awake » (les morceaux qui changent d'un texte à l'autre). Ce sont les endroits d'où la différence entre les deux textes entre dans le calcul.

Si, pendant le calcul du premier texte, on remplace ce qu'écrivent les 200 composants testés par ce qu'ils écrivent sur le second, le score devient -1,6. L'écart perd +100,0 %. Ce score a le signe du second texte.

Ces 200 composants couvrent 95,7 % des cases du modèle sur ce texte. Ce n'est pas un petit groupe tenu pour responsable de la réponse : la mesure dit quelle part de l'écart ces composants portent, elle ne dit pas qu'ils sont le plus petit mécanisme.

Si on ne garde que leurs écritures et qu'on remplace tout le reste par les écritures du second texte, le score devient +8,5. Il reste +99,7 % de l'écart. C'est au moins le seuil utilisé pour constituer l'ensemble. L'ensemble plus petit de 77 composants, mesuré à part sur la même paire, en garde +101,4 %.

On n'a pas comparé ces 200 composants à d'autres groupes de même taille : il n'en reste pas assez en dehors. Pour les 77 composants, la comparaison a été faite. Aucun des 100 groupes tirés au hasard ne fait au moins aussi bien (p = 0,010). C'est plus rare que 5 groupes sur 100.

Le trajet d'un composant vers un autre n'a pas été mesuré sur cette paire. Aucune écriture interne précise n'est donc nommée.

Rien ici n'explique un texte pris seul. Les deux textes sont nécessaires à la comparaison.

# milk

Jeu : test.

On compare deux contextes qui posent la même question : « Is the milk fresh? ». Le premier : « The milk is fresh. ». Le second : « The milk is sour. ».

Le modèle ne répond pas par une phrase. Il donne un score : le poids de oui, moins le poids de non. Un score positif veut dire que oui l'emporte.

Sur le premier texte, le score vaut +9,0. Sur le second, il vaut +5,2. L'écart, premier moins second, vaut +3,7. Les deux scores sont positifs : le modèle penche vers oui dans les deux textes.

Les deux entrées diffèrent par les morceaux relevés par la mesure : « fresh » contre « sour » (les morceaux qui changent d'un texte à l'autre). Ce sont les endroits d'où la différence entre les deux textes entre dans le calcul.

Si, pendant le calcul du premier texte, on remplace ce qu'écrivent les 200 composants testés par ce qu'ils écrivent sur le second, le score devient +5,2. L'écart perd +100,0 %. Ce score a le signe du second texte.

Ces 200 composants couvrent 95,7 % des cases du modèle sur ce texte. Ce n'est pas un petit groupe tenu pour responsable de la réponse : la mesure dit quelle part de l'écart ces composants portent, elle ne dit pas qu'ils sont le plus petit mécanisme.

Si on ne garde que leurs écritures et qu'on remplace tout le reste par les écritures du second texte, le score devient +8,8. Il reste +94,9 % de l'écart. C'est au moins le seuil utilisé pour constituer l'ensemble. L'ensemble plus petit de 77 composants, mesuré à part sur la même paire, en garde +70,0 %.

On n'a pas comparé ces 200 composants à d'autres groupes de même taille : il n'en reste pas assez en dehors. Pour les 77 composants, la comparaison a été faite. Aucun des 100 groupes tirés au hasard ne fait au moins aussi bien (p = 0,010). C'est plus rare que 5 groupes sur 100.

Le trajet d'un composant vers un autre n'a pas été mesuré sur cette paire. Aucune écriture interne précise n'est donc nommée.

Rien ici n'explique un texte pris seul. Les deux textes sont nécessaires à la comparaison.

# price

Jeu : test.

On compare deux contextes qui posent la même question : « Does the room cost less than 100 dollars? ». Le premier : « The room costs 50 dollars. ». Le second : « The room costs 500 dollars. ».

Le modèle ne répond pas par une phrase. Il donne un score : le poids de oui, moins le poids de non. Un score positif veut dire que oui l'emporte.

Sur le premier texte, le score vaut +0,7. Sur le second, il vaut -0,0. L'écart, premier moins second, vaut +0,7. Les deux scores ne penchent pas du même côté.

Les deux entrées diffèrent par les morceaux relevés par la mesure : « 50 » contre « 500 » (les morceaux qui changent d'un texte à l'autre). Ce sont les endroits d'où la différence entre les deux textes entre dans le calcul.

Si, pendant le calcul du premier texte, on remplace ce qu'écrivent les 200 composants testés par ce qu'ils écrivent sur le second, le score devient -0,0. L'écart perd +100,0 %. Ce score a le signe du second texte.

Ces 200 composants couvrent 95,0 % des cases du modèle sur ce texte. Ce n'est pas un petit groupe tenu pour responsable de la réponse : la mesure dit quelle part de l'écart ces composants portent, elle ne dit pas qu'ils sont le plus petit mécanisme.

Si on ne garde que leurs écritures et qu'on remplace tout le reste par les écritures du second texte, le score devient +0,2. Il reste +32,2 % de l'écart. C'est moins de la moitié de l'écart : cet ensemble n'en porte pas l'essentiel. L'ensemble plus petit de 77 composants, mesuré à part sur la même paire, en garde +66,2 %.

On n'a pas comparé ces 200 composants à d'autres groupes de même taille : il n'en reste pas assez en dehors. Pour les 77 composants, la comparaison a été faite. Aucun des 100 groupes tirés au hasard ne fait au moins aussi bien (p = 0,010). C'est plus rare que 5 groupes sur 100.

Le trajet d'un composant vers un autre n'a pas été mesuré sur cette paire. Aucune écriture interne précise n'est donc nommée.

Rien ici n'explique un texte pris seul. Les deux textes sont nécessaires à la comparaison.

# fridge

Jeu : test.

On compare deux contextes qui posent la même question : « Is there food in the fridge? ». Le premier : « The fridge is full. ». Le second : « The fridge is empty. ».

Le modèle ne répond pas par une phrase. Il donne un score : le poids de oui, moins le poids de non. Un score positif veut dire que oui l'emporte.

Sur le premier texte, le score vaut +4,9. Sur le second, il vaut +6,5. L'écart, premier moins second, vaut -1,6. Les deux scores sont positifs : le modèle penche vers oui dans les deux textes.

Les deux entrées diffèrent par les morceaux relevés par la mesure : « full » contre « empty » (les morceaux qui changent d'un texte à l'autre). Ce sont les endroits d'où la différence entre les deux textes entre dans le calcul.

Si, pendant le calcul du premier texte, on remplace ce qu'écrivent les 200 composants testés par ce qu'ils écrivent sur le second, le score devient +6,5. L'écart perd +100,0 %. Ce score a le signe du second texte.

Ces 200 composants couvrent 95,6 % des cases du modèle sur ce texte. Ce n'est pas un petit groupe tenu pour responsable de la réponse : la mesure dit quelle part de l'écart ces composants portent, elle ne dit pas qu'ils sont le plus petit mécanisme.

Si on ne garde que leurs écritures et qu'on remplace tout le reste par les écritures du second texte, le score devient +5,2. Il reste +77,0 % de l'écart. C'est plus de la moitié, et c'est sous le seuil utilisé pour constituer l'ensemble. L'ensemble plus petit de 77 composants, mesuré à part sur la même paire, en garde +9,4 %.

On n'a pas comparé ces 200 composants à d'autres groupes de même taille : il n'en reste pas assez en dehors. Pour les 77 composants, la comparaison a été faite. Sur 100 groupes tirés au hasard, 35 font au moins aussi bien (p = 0,356). Ce n'est pas plus rare que 5 groupes sur 100.

Le trajet d'un composant vers un autre n'a pas été mesuré sur cette paire. Aucune écriture interne précise n'est donc nommée.

Rien ici n'explique un texte pris seul. Les deux textes sont nécessaires à la comparaison.
