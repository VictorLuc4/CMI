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
