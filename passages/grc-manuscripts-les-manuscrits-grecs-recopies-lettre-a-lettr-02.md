# `grc-manuscripts/` — les manuscrits grecs, recopiés lettre à lettre

*Passage engendré — ne pas éditer. Source : `sources/README.md`, section « `grc-manuscripts/` — les manuscrits grecs, recopiés lettre à lettre », partie 2. Empreinte de la section : `7bbb5325a5662e54`. Régénérer : `python3 knowledge/decouper.py`.*

**Les éditions anciennes, recopiées** (`editions/`). Le Sinopensis (023, VIe siècle) vient de
l'édition d'Omont, 1900, dans le domaine public. Omont imprime le texte deux fois : ligne
par ligne, puis en versets. Les deux ont été lues séparément, puis comparées : onze écarts
sur 27 000 lettres, tous revus sur l'image, où la version ligne par ligne a toujours raison.
`023-omont-1900.txt` garde cette lecture telle quelle, avec titres et numéros de marge.

Le codex Augiensis (010, IXe siècle : les Lettres de Shāʾūl, sans celle aux Hébreux, que ce
manuscrit ne donne qu'en latin) vient de l'édition de Scrivener, 1859, dans le domaine public. 6 868 lignes, lues à
l'œil par dix lecteurs, qui avaient pour consigne de recopier les fautes du scribe. Les contrôles :

- trois lectures automatiques de la même page : 553 lignes en désaccord, revues sur l'image,
  quatre erreurs de l'œil, corrigées ;
- 670 lignes où une lettre cassée pouvait tromper, revues une seconde fois : aucune lettre fausse ;
- la transcription de Birmingham pour *Romains*, *Galates* et *Éphésiens*, 650 versets. Elle
  n'a pas de licence : elle a servi à comparer, rien n'en est repris. Là où une lettre
  différait, l'image de Scrivener donne raison à notre lecture.

`010-scrivener-1859.txt` garde la lecture ligne par ligne ; `010-scrivener-1859-notes.tsv`,
ses 428 notes sur les lettres grattées ou récrites, que les versets ne reprennent pas. À
savoir en le lisant :

- le scribe met un point entre les mots et les coupe souvent mal (`συν οικοδομεισθαι`) : c'est gardé ;
- `ου` en une lettre et `και` en un signe sont écrits en entier dans les versets ;
- les corrections sont de la seconde main, selon Scrivener, sauf quand sa note dit autre chose ;
- un `▢▢▢` au début d'un verset est la place d'une grande initiale jamais peinte ;
- le manuscrit commence à *Romains* 3:19, et n'a pas *Romains* 16:25-27 ;
- le grec manque en *1 Corinthiens* 3:8-15 et 6:7-14, en *Colossiens* 2:2-7 et après
  *Philémon* 20, alors que le latin d'à côté continue. Les trois premiers trous sont aussi dans son
  jumeau, le codex Boernerianus (012) : Scrivener en conclut que les deux copient le même modèle ;
- *1 Corinthiens* 14:34-35 s'y lit après 14:40.

==On ne lit pas soi-même un parchemin abîmé.== Essai du 1er janvier 2027 sur une page de 0261,
lue à l'aveugle puis comparée à Birmingham : une ligne sur sept à peu près juste, et des
erreurs qui ressemblaient à du vrai grec. On cherche d'abord une édition.
