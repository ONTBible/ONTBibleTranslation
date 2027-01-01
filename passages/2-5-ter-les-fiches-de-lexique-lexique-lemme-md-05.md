# 2.5 ter Les fiches de lexique — `lexique/<lemme>.md`

*Passage engendré — ne pas éditer. Source : `CLAUDE.md`, section « 2.5 ter Les fiches de lexique — `lexique/<lemme>.md` », partie 5. Empreinte de la section : `656aef84e4d6cab1`. Régénérer : `python3 knowledge/decouper.py`.*

1. ==dériver sur les cas dont le témoin donne la réponse==, et compter ;
2. ==regarder ce qui reste faux==, et chercher sa cause dominante — pas la
   supposer. Deux hypothèses ont été formées puis réfutées avant la bonne ;
3. ==séparer l'erreur de la variation d'orthographe==. Un scribe note une
   voyelle par une lettre-support ou par un point seul, et les deux graphies
   sont le même mot. Sans cette distinction on mesure le manuscrit, pas la règle.

    ôter le point systématiquement            70,0 %
    garder le point sur ב ג ד כ פ ת          82,3 %   ← le plafond

**Aucun de ces chiffres n'est une certitude, et un audit indépendant l'a
établi le jour même.** Ils répondent à ==trois questions distinctes==, que la
mesure confondait :

    la forme dérivée égale-t-elle la forme nue LA PLUS FRÉQUENTE ?     82,3 %
    égale-t-elle UNE forme nue attestée ?                              89,5 %
    est-elle LA FORME DE CITATION ?                                    non mesuré

==C'est la troisième qui était posée==, et aucune mesure ne l'a approchée. Cent
six fois, la dérivation produit une forme que le témoin écrit bel et bien —
comptée fausse parce qu'elle n'était pas la majoritaire. Et sur ==soixante
clés la cible était ex æquo== : c'est l'ordre des livres qui tranchait, non la
langue.

==Une occurrence n'est pas une forme de citation.== Le dagesh initial d'un mot
dépend de ce qui le précède et des accents (Gesenius §21) ; le choisir comme
cible fait juger du contexte pour une propriété du lexique.

**Ce qu'il faut fixer avant de remesurer** : quelle forme est la cible, comment
traiter le kétiv/qeré, que faire des ex æquo, et ==dans quel ordre on lit les
fichiers==. Le dernier point n'est pas une précaution de style — mesuré le même
jour, un simple `sorted` sur la liste des fichiers déplace le résultat :

    glob.glob (ordre du disque)    1220 majoritaires · 1326 attestées
    sorted(glob.glob)              1218              · 1328

`Counter.most_common` départage les ex æquo par ordre de première rencontre.
==Un pourcentage qui bouge quand on trie un `glob` ne mesure pas ce qu'on croit.==

**Et les huit restent une recherche lexicographique**, pas un arbitrage qu'un
programme puisse rendre.

**Ce que les chiffres disaient — et il faut lire la clause ci-dessus avant.**
==82,3 % sur l'ensemble, 70,3 % sur les gentilés==, la population qui importait.
Un taux se calcule sur ==la bonne population== ; ici elle se trouve être la
moins bonne, et c'est le contraire de ce qu'on attendait.
