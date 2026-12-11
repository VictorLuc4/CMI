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
