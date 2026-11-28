# Deux instruments justes peuvent couvrir le même angle

*Passage engendré — ne pas éditer. Source : `SYNCHRONISATION.md`, section « Deux instruments justes peuvent couvrir le même angle », partie 1. Empreinte de la section : `066b15b60b293e18`. Régénérer : `python3 knowledge/decouper.py`.*

Relevée par la session du vault le 18 septembre au soir, contre ==sa propre
vérification et la mienne==, toutes deux exactes.

Un agent Codex venait de commiter cinq fichiers qu'il avait laissés non commités
dans l'arbre partagé. ==Deux sessions ont vérifié la sauvegarde== avant de
laisser restaurer l'arbre : l'une par empreinte SHA-256, l'autre octet par
octet. Les cinq fichiers identiques des deux côtés, deux fois.

**Et les deux posaient la même question** — *le contenu du commit égale-t-il
celui de l'arbre ?* Personne n'a posé l'autre : ==ce travail est-il durable ?==

    ls-remote --heads origin <branche>     0
    branch -r --contains <commit>          aucune
    branch -a --contains <commit>          la branche locale, seule

==Une branche locale, un seul disque, aucune copie serveur.== Mieux qu'un arbre
sale — un commit ne s'efface pas par un `switch` — mais ce n'est pas ce que
« sauvegardé » veut dire, et c'est ce que deux sessions lui avaient laissé
croire.

**Le motif, et il est plus utile que le cas :** ==on mesure ce qui vient d'être
nommé==, parce que c'est la question fraîche, et non ce que la manœuvre engage
vraiment.

> ==Deux vérifications ne valent que si elles peuvent échouer pour des raisons
> différentes.== Deux instruments justes qui couvrent le même angle laissent
> l'autre entier.

**Et c'est le même défaut que le 25 août par l'autre bout.** Ce jour-là, *trois
instruments, trois fautes indépendantes, la même conclusion à chaque fois ; la
concordance n'a rien prouvé*. Ici, deux instruments ==justes== qui concordent, et
la concordance ne prouve pas davantage. ==Ce n'est donc pas la justesse des
instruments qui est en cause, c'est qu'ils ne pouvaient pas se contredire.==

**Le corollaire tient pour les sauvegardes comme pour les mesures — et il a
fallu deux tours pour le formuler juste.**

Premier jet : le filet gardé par la session qui avait alerté vivait dans `/tmp`,
que le dépôt condamne déjà — *« un redémarrage a purgé `/tmp` et emporté tous
les fichiers de travail »* —, donc ==deux copies qui meurent ensemble==.

==C'était faux, et la session concernée l'a mesuré plutôt que de l'accepter== :
le `.git` qui portait le commit n'est **pas** dans `/tmp`. Les deux copies
mouraient de causes **différentes** :

    redémarrage                    tuait le patch seul
    ref de branche perdue, puis gc tuerait le commit seul
    perte du disque                ==tue les deux==
