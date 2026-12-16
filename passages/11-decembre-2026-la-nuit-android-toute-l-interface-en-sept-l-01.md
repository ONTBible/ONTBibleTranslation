# 11 décembre 2026, la nuit — Android : toute l'interface en sept langues, sous un cliquet

*Passage engendré — ne pas éditer. Source : `SYNCHRONISATION.md`, section « 11 décembre 2026, la nuit — Android : toute l'interface en sept langues, sous un cliquet », partie 1. Empreinte de la section : `4685ebc2ec49457d`. Régénérer : `python3 knowledge/decouper.py`.*

iOS a demandé de traduire toute l'interface Android, pour la parité : iOS est
désormais traduit en entier. Première pièce : la garde, avant la migration.

`scripts/check-android-strings.py`, dans le job `Android`, avant Gradle,
est le pendant de `check-translations.py`.
`android/hardcoded-strings.json` liste, fichier par fichier, les textes
d'interface encore écrits en français dans le code. Il y en a **149, dans 25
fichiers**. Le contrôle échoue :
- si un texte **nouveau** apparaît : il va dans `strings.xml`, avec ses sept
  langues reprises du catalogue d'iOS ;
- si un texte listé **a disparu** sans que la liste soit resserrée
  (`--update`, qui ne fait que retirer).

Ce qui n'est pas de l'interface est exempté, avec sa raison :
- les messages d'exception d'`ontdata` ;
- Sentry ;
- les portées OAuth ;
- l'écran de développement du design system (iOS ne traduit pas non plus le
  sien) ;
- les endonymes, les noms propres, les noms de fonte, et « La Bible ONT » ;
- la section Développement, visible seulement en développement ;
- les textes passés à `report(`, `require(`, `error(` ou `Log`, jamais
  affichés.

Une exemption dont le fichier a disparu fait échouer le contrôle.

**Un témoin dans le script même** (`SELF_TEST`) : l'instrument doit y voir
trois textes, dont une phrase en deux morceaux concaténés. S'il en voit un
autre compte, c'est lui qui est cassé, et il échoue au lieu de rendre un zéro
vert.

Éprouvé dans les deux sens :
- un `Text("Un texte neuf")` ajouté fait échouer le contrôle (sortie 1), et
  `--update` le refuse (sortie 1) ;
- un texte listé retiré du code le fait échouer aussi (sortie 1) ;
- l'état réel passe (sortie 0).

**La migration est faite dans la même PR : le cliquet tombe à 0.**
