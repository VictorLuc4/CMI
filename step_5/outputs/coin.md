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
