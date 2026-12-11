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
