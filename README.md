# La Bible ONT — le vault

La traduction elle-même. *Ontologie Nouvelle Traduction* : une restitution
française du corpus hébreu et araméen antique, fondée sur l'ontologie hébraïque
antique fonctionnelle.

Le principe tient en une phrase, et tout le reste en découle : le cosmos hébreu
n'est pas une usine, c'est un Temple. Une chose n'existe pas parce qu'elle a une
substance, mais parce qu'elle a une fonction assignée, un nom, un rôle dans un
système ordonné. *Baraʾ* ne veut pas dire fabriquer.

Traduction et direction : Gloire Bikouta, avec Claude comme co-traducteur.

| lire le texte | où |
|---|---|
| sur le web | [ontbible.com](https://ontbible.com) |
| sur iPhone, iPad et Mac | [App Store](https://apps.apple.com/fr/app/id6801192372) |
| sur Mac, par Homebrew | `brew install --cask ontbible/ont/la-bible-ont` |
| le projet entier | [la page de l'organisation ONTBible](https://github.com/ONTBible) |

---

## Sur cette page

1. [Une source, pas une documentation](#une-source-pas-une-documentation)
2. [L'arbre du vault](#larbre-du-vault)
3. [Un verset, couche par couche](#un-verset-couche-par-couche)
4. [La graphie du 16 décembre 2026](#la-graphie-du-16-décembre-2026)
5. [CLAUDE.md, le document de référence](#claudemd-le-document-de-référence)
6. [L'ordre du corpus](#lordre-du-corpus)
7. [L'état du corpus](#létat-du-corpus)
8. [Les témoins et la base de connaissances](#les-témoins-et-la-base-de-connaissances)
9. [La garde](#la-garde)
10. [Travailler ici](#travailler-ici)
11. [Ce qui n'est pas dans ce dépôt](#ce-qui-nest-pas-dans-ce-dépôt)
12. [Les dépôts voisins](#les-dépôts-voisins)
13. [Droits](#droits)

---

## Une source, pas une documentation

Ce dépôt est un vault Obsidian : un dossier de fichiers Markdown que l'éditeur
Obsidian ouvre comme un carnet. C'est aussi l'entrée d'une chaîne de
construction. Rien de ce que le lecteur lit n'est recopié à la main.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/chain-dark.svg">
  <img src="docs/diagrams/chain-light.svg" alt="Le vault, ce dépôt, porte la traduction en Markdown sur la branche lambda-corpus. À chaque fusion, propager.yml relance le site, dont le déploiement fait lire le vault par le pipeline Rust d'ONTBibleApp. Le pipeline écrit dist/ : un fichier JSON par livre, plus le glossaire, les noms et le verset du jour. dist/ est embarqué au build dans les liseuses — iPhone, iPad, Mac, Android — et compilé au déploiement dans le site ontbible.com. Le site publie ontbible.com/corpus/, un format public, d'où les liseuses se mettent à jour sans passer par l'App Store. Les liseuses et le site appellent le backend pour le compte du lecteur. Un dépôt privé, qui porte les textes en cours, fournit au backend l'atelier, réservé aux testeurs.">
</picture>

| maillon | ce qui s'y passe |
|---|---|
| la branche par défaut | `lambda-corpus`. Elle porte le nom de ce qu'elle livre : le corpus que sert `ontbible.com/corpus/`, où les apps installées prennent leurs mises à jour. |
| le pipeline | Rust, dans `ONTBibleApp/pipeline`. Il lit le vault et écrit `dist/`. Il s'arrête sur la première incohérence, et son message nomme le fichier. |
| la propagation | `.github/workflows/propager.yml`. Une fusion qui touche ce que lit le pipeline — `corpus/`, `lexique/`, `CLAUDE.md`, `corpus-order.md`, `sources/` ou `huqqot/` — relance le déploiement du site, puis attend jusqu'à trente minutes que `/corpus/manifeste.json` porte la date du commit. |
| les lecteurs | Les liseuses embarquent le corpus et le mettent à jour depuis `/corpus/`. Le site le compile dans son binaire. |
| le format public | `/corpus/` est un format public depuis le 16 décembre 2026 : l'ONT s'engage à ne pas le casser. Le détail est dans `SYNCHRONISATION.md`, section « Ce qui consomme ces dépôts du dehors ». |
| le backend | Le site et les apps l'appellent pour le compte et la synchronisation. Il sert aussi l'atelier — les textes en cours, tirés d'un dépôt privé — aux testeurs. |

Deux conséquences, et la seconde est la plus exigeante :

- une décision terminologique prise ici arrive chez le lecteur sans être
  recopiée nulle part ;
- une convention mal tenue dans un fichier n'est pas une coquille de mise en
  forme : c'est une donnée fausse chez le lecteur.

---

## L'arbre du vault

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/tree-dark.svg">
  <img src="docs/diagrams/tree-light.svg" alt="Le cycle d'une unité. in-writing/ est l'atelier : ses textes vivent au dépôt privé, et ici il ne garde que les 70 dossiers vides. Sortie de l'atelier, une unité entre dans drafts/, où elle attend la relecture de l'auteur mais voyage déjà. Validée, elle passe au même chemin dans locked/, la référence. Le pipeline d'ONTBibleApp lit ce cycle, et lit aussi ce qui donne sa forme au texte : CLAUDE.md, les conventions et le glossaire ; corpus-order.md, l'ordre des 70 livres ; lexique/, 440 fiches ; sources/, les témoins. La base de connaissances consulte ces mêmes fichiers. Restent ici sans voyager : knowledge/, la base ; passages/, engendré ; scripts/, les outils et les crochets ; context/, les dossiers de travail.">
</picture>

### Les dossiers

| dossier | ce qu'il porte | lu par le pipeline |
|---|---|---|
| `corpus/locked/` | les unités verrouillées par l'auteur : la référence sur laquelle on aligne toute traduction nouvelle | oui |
| `corpus/drafts/` | les unités rédigées qui attendent la relecture de l'auteur, dans la même arborescence que `corpus/locked/` | oui — publiées, marquées « brouillon » |
| `corpus/in-writing/` | les 70 dossiers de livres, vides ici : le squelette dont le pipeline tire la liste des livres | le squelette seul |
| `huqqot/` | les *ḥuqqot*, les énoncés permanents, avec les trois mêmes états. Vide ici : toutes sont encore en atelier | pas encore |
| `lexique/` | les fiches qu'ouvre un mot touché : un mot d'or, un nom propre, un mot hébreu du niveau 3. 440 fichiers | oui |
| `sources/` | les témoins en langue source, et le pont Septante | oui, sauf le pont |
| `knowledge/` | la base de connaissances de travail | non |
| `passages/` | des extraits engendrés de `CLAUDE.md` et du journal, pour la recherche de la base. Jamais édités à la main | non |
| `scripts/` | les outils du vault et les crochets git | non |
| `context/` | les dossiers de travail d'un livre ou d'un chantier | non |
| `utilities/` | les fontes hébraïques de la composition | non |

Valider une unité, c'est la déplacer de `corpus/drafts/` au chemin identique dans
`corpus/locked/`, et passer son pied de « à valider » à « Version X — verrouillée ».
Rien à renommer, rien à déduire.

La validation n'est pas une barrière de publication : un brouillon voyage dès
qu'il est écrit. C'est une déclaration d'état. Elle dit que l'auteur a relu, et
elle fait de l'unité une référence pour les suivantes (§12 de `CLAUDE.md`).

### À la racine

| fichier | rôle |
|---|---|
| `CLAUDE.md` | le document de référence : conventions et glossaire — voir plus bas |
| `corpus-order.md` | l'ordre des 70 livres, leurs titres et leurs noms courts |
| `SYNCHRONISATION.md` | le journal commun aux trois dépôts : ce qui traverse de l'un à l'autre. Le vault le porte ; quand il change, `journal.yml` prévient les deux voisins, qui refont leur copie |
| `SYNCHRONISATION-locale.md` | les entrées de journal qui ne regardent que le vault |
| `DECISIONS.md` | l'index engendré des décisions : où chacune est écrite |
| `PROPOSITIONS.md` | les pull requests ouvertes, et ce qu'elles engagent |
| `paratexte.md` | préface, note linguistique, glossaire imprimé — à construire |
| `AGENTS.md` | l'entrée des agents Codex dans la base de connaissances |
| `LICENSE` | les droits — voir la dernière section |

---

## Un verset, couche par couche

Le texte s'écrit dans un Markdown à lui. Un parseur ordinaire écraserait tout en
gras et en italique. Le pipeline, lui, fait de chaque couche un nœud typé, et la
liseuse décide de chacune : l'afficher, la replier, la rendre touchable.

Voici un vrai verset : *Bereshit* 11:14, soit *Genèse* 11:14. Il est verrouillé,
dans `corpus/locked/1. kenesset (le Rassemblement)/1. torah (la Fondation)/01. bereshit (Genèse)/bereshit-11.md`.
Les retours à la ligne sont ajoutés pour la lecture.

```
¹⁴ [[Shelaḥ]] (*Shelaḥ* / שֶׁלַח) vécut trente ans et engendra
[[ʿEver]] (*ʿEver* / עֵבֶר) *[[[ʿEver]] — de *ʿavar* (עָבַר),
==traverser, passer outre==. C'est de son **shem** que vient
*ʿivri*, ==celui d'au-delà==, le mot par lequel [[ʾAvram]] sera
désigné en *Bereshit* 14. La lignée porte le passage dans son
nom ==avant que personne n'ait bougé==]*.
```

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/layers-dark.svg">
  <img src="docs/diagrams/layers-light.svg" alt="Bereshit 11:14, soit Genèse 11:14, dans l'ordre où le vault l'écrit. D'abord [[Shelaḥ]], un nom propre en terre brûlée : touché, il ouvre sa fiche de nom. Puis (*Shelaḥ* / שֶׁלַח), le niveau 3 : la translittération et l'hébreu, qui s'affiche ou se masque. Puis « vécut trente ans et engendra », le niveau 1 : le corps, à l'encre. Puis la glose entre *[ et ]*, le niveau 2 : ce que le mot porte. Elle contient **shem**, un intraduisible en or qui ouvre sa fiche de lexique, et ==traverser, passer outre==, une accentuation qui ne promet aucune fiche.">
</picture>

| on écrit | c'est | dans ce verset | dans la liseuse | nœud du corpus |
|---|---|---|---|---|
| texte nu | le niveau 1, le corps | « vécut trente ans et engendra » | à l'encre | `text` |
| `*[…]*` | le niveau 2, la glose | `*[[[ʿEver]] — de …]*` | se replie | `gloss` |
| `(*…* / …)` | le niveau 3 | `(*Shelaḥ* / שֶׁלַח)` | s'affiche ou se masque | `translit` |
| `**…**` | un intraduisible | `**shem**` | en or, touchable : sa fiche de lexique | `term` |
| `[[…]]` | un nom propre | `[[Shelaḥ]]` | en terre brûlée, touchable : sa fiche de nom | `shem` |
| `==…==` | une accentuation | `==traverser, passer outre==` | en bordeaux, rien à toucher | `accentuation` |

Les noms de nœuds sont ceux que porte ce verset dans le corpus publié,
`ontbible.com/corpus/livres/bereshit.<empreinte>.json`.

### Le gras ne sert qu'aux intraduisibles

Un gras posé pour insister déclare le mot intraduisible (§2.5). La liseuse
l'afficherait en or, touchable, et ouvrirait une fiche vide. Affinity Publisher,
qui compose l'édition papier, lui appliquerait le style « Transliteration ».

Pour insister, on écrit `==…==` (§2.5 bis). L'or promet une fiche et la tient ;
le bordeaux met en relief sans rien promettre.

### Le grec au niveau 3, dans la *Berit Hadashah*

Depuis le 15 décembre 2026, le niveau 3 de la *Berit Hadashah* porte aussi le
grec, après une barre verticale (§2.1). L'exemple que donne `CLAUDE.md` :

```
(*qahal* / קָהָל | *ekklēsia* / ἐκκλησία)
```

L'hébreu vient d'abord, et il reste obligatoire. Au 16 décembre 2026, le
pipeline ne lit pas encore cette forme : un texte qui l'emploie attend ce
support avant de paraître.

### Les citations

Une citation s'écrit en italique dans ses guillemets : « *…* » (§2.13). La
ligne hébraïque d'un verset cité reste hors des guillemets : elle est le
témoin, la ligne française est la citation.

---

## La graphie du 16 décembre 2026

Une translittération donne les lettres, pas les sons. Le 16 décembre 2026,
l'auteur a réuni en une seule graphie ce qui traînait (§2.9, « La réforme du
16 décembre 2026 »). Les exemples viennent de *Bereshit* 1.

| lettre hébraïque | avant | désormais | dans le vault |
|---|---|---|---|
| ח het | `ch` | `ḥ` | *ḥoshekh*, les ténèbres (v. 2) |
| ו vav consonne | `v` | `w` | *wa-yoʾmer*, « formula » (v. 3) |
| ב bet sans dagesh | `v` | `v`, et `b` avec dagesh | **tov** (v. 4), *ʿerev*, le soir (v. 5) |
| א alef, ע ayin | marqués à peu près | partout, muets compris | *be-reʾshit* (v. 1), *ʾor*, la Lumière (v. 3) |
| préfixes inséparables | collés | trait d'union | *ha-shamayim* (v. 1), *wa-yehi* (v. 3) |

Pourquoi `ḥ` : l'œil français lit `ch` comme dans « chat », et le het est un
souffle de gorge. Pourquoi `w` : `v` rendait deux lettres, le vav et le bet
sans dagesh. Le vav a pris `w`, et `v` n'est plus que le bet sans dagesh — il
a été écrit `ḇ` le matin du 16 décembre, puis rendu à `v` l'après-midi, sur
décision de l'auteur.

Le redoublement propre au mot s'écrit : une consonne que le manuscrit redouble
s'écrit deux fois — *Ḥawwah*, *mabbul*, *gibbor*. Celui que produit l'article
ne s'écrit pas : *ha-shamayim*, et non *hash-shamayim*. C'est la règle du
12 septembre 2026, que la réforme reprend.

### Trois usages, trois contraintes

| ce qu'on écrit | graphie | exemple |
|---|---|---|
| le texte que le lecteur lit | `ḥ` `ʾ` `ʿ` | *Ḥawwah*, **tov** |
| le nom d'une fiche, qui est sa clé | `ḥ` `ʾ` `ʿ` | `lexique/ḥesed.md` |
| dossiers, fichiers, identifiants | ASCII : `h`, `v`, `w`, sans `ʾ` ni `ʿ` | `hazon-avraham`, `be-reshit` — après la migration |

Une lettre savante dans un chemin se décompose autrement sur un Mac et sous
Linux, et doit être échappée dans une adresse. La lettre savante sert l'œil du
lecteur ; un chemin sert la machine.

Les dossiers portent encore leurs anciens noms : `01. bereshit (Genèse)`,
`39. chazon-avraham (Apocalypse d'Abraham)`. Les renommer est la dernière étape
du chantier, parce qu'un identifiant entre dans les surlignages et les
positions de lecture des lecteurs : il demande une migration. Le plan est dans
`context/chantier-de-la-graphie.md`.

La réforme ne touche ni l'écriture hébraïque, ni les témoins de `sources/`, ni
les entrées de journal, qui citent les formes de leur temps.

---

## CLAUDE.md, le document de référence

Environ 300 Ko, treize sections. C'est à la fois le manuel du traducteur et un
fichier que le pipeline lit.

| section | ce qu'elle fixe | côté pipeline |
|---|---|---|
| §1 | ce qu'est l'ONT, les quatre modes, le périmètre du corpus | — |
| §2 | les conventions du texte : niveaux, balises, noms des livres, graphie, citations | la grammaire que le parseur applique |
| §2.5 | la liste des intraduisibles et de leurs formes | lue : les entrées du glossaire |
| §2.6 | les noms des livres | lue : la forme qu'un renvoi doit reconnaître |
| §3 | la terminologie fixée : hébreu, rendu ONT, sens | lue : la définition d'un terme sans puce au §2.5 |
| §4 | les principes de traduction | — |
| §5 et §6 | l'humain et l'animal ; la structure cosmologique | — |
| §7 et §8 | ce qui exige l'auteur ; ce qui se traite en autonomie | — |
| §9 | la marche à suivre pour chaque verset | — |
| §10 | ce que l'ONT n'est pas | — |
| §11 | renvoie à `corpus-order.md` | — |
| §12 | le flux de validation, les unités de référence | les deux arbres qu'il publie : `corpus/locked/`, `corpus/drafts/` |
| §13 | ce qui a été tranché dans le balisage | — |

L'explication qu'un lecteur reçoit en touchant un mot ne s'écrit pas ici, mais
dans `lexique/`, une fiche par terme (§2.5 ter). `CLAUDE.md` garde l'hébreu,
les formes, le rendu et la règle ; la fiche porte l'explication.

---

## L'ordre du corpus

`corpus-order.md` numérote les 70 livres d'un seul tenant, de 01 à 70. Deux
corpus, quatre modes chacun. Un mode n'est pas une division canonique : c'est
une manière d'engager le réel (§1).

| corpus | mode | livres | ce que fait le mode |
|---|---|---|---|
| Kenesset | Torah | 01 à 06 | l'institution |
| Kenesset | Neviʾim | 07 à 26 | la lecture dans l'histoire |
| Kenesset | Ketouvim | 27 à 37 | l'habitation intérieure |
| Kenesset | Nistarot | 38 à 43 | la traversée architecturale |
| Berit Hadashah | Besorot | 44 à 47 | la fondation |
| Berit Hadashah | Ketouvim | 48 | la chronique des *gevurot* |
| Berit Hadashah | Neviʾim (les Igerot) | 49 à 69 | la confrontation dans la *berit* |
| Berit Hadashah | Nistarot | 70 | la traversée architecturale |

Les initiales des quatre modes font *Kenesset* (כְּנֶסֶת), le nom du corpus
hébreu et araméen dans l'ONT : Ketouvim, Neviʾim, Nistarot, Torah.

Chaque livre y a aussi son nom court — *Bereshit*, *Adam ve-Ḥawwah*,
*Gibbaraya*. C'est dans `corpus-order.md` que se corrige le titre d'un livre
(§2.6).

### Les dossiers portent l'ordre

```
corpus/locked/
└── 1. kenesset (le Rassemblement)
    └── 1. torah (la Fondation)
        └── 01. bereshit (Genèse)
            └── bereshit-3.md
```

L'éditeur trie par ordre alphabétique ; les préfixes numériques imposent l'ordre
fonctionnel. Le pipeline lit l'ordre dans ces préfixes : ajouter un dossier de
livre suffit à le faire paraître dans la liseuse.

---

## L'état du corpus

Relevé le 16 décembre 2026 sur le corpus publié, `ontbible.com/corpus/`, dont
le manifeste est daté de 11:47 UTC.

| livre | unités | versets | état |
|---|---|---|---|
| *Bereshit* | 19 | 495 | 13 verrouillées, 6 en brouillon |
| *Toledot Adam ve-Ḥawwah* | 10 | 106 | verrouillé |
| *Sefar Gibbaraya* | 10 | 180 | verrouillé |
| *Ḥazon Avraham* | 3 | 157 | en brouillon |
| *Ḥanokh* | — | — | l'introduction seule, en brouillon |

| en tout | |
|---|---|
| livres | 5 sur 70 |
| unités | 42, dont 33 verrouillées |
| feuilles d'introduction | 5 |
| versets | 938 |
| intraduisibles au glossaire | 163 |
| noms propres | 216 |
| fiches dans `lexique/` | 440 |

Ces nombres changent à chaque fusion. Pour les remesurer : le manifeste nomme
chaque fichier publié, et chaque unité d'un livre porte son `verseCount`.

---

## Les témoins et la base de connaissances

### `sources/` — le texte dans sa langue

Ce que le lecteur voit quand il appuie longuement sur un verset. Rien ici n'est
de l'ONT : ce sont des éditions extérieures, reprises telles quelles.

| dossier | témoin | langue |
|---|---|---|
| `he-wlc/` | Westminster Leningrad Codex, analyse OSHB | hébreu et araméen, 39 livres |
| `grc-sblgnt/` | SBL Greek New Testament, analyse MorphGNT | grec, 27 livres |
| `grc-byz/` | Robinson-Pierpont 2018 | grec, 27 livres |
| `gez-dillmann/` | Dillmann 1851 | guèze — *Ḥanokh* |
| `lat-vulgata/` | Vulgate clémentine 1592 | latin — *Ḥazon Ezra* |
| `pont-septante/` | comment la Septante rend chaque mot hébreu | un outil de travail, jamais montré au lecteur |

Les licences, les attributions et le détail sont dans
[`sources/README.md`](sources/README.md) et `sources/MANIFEST.json`.

### `knowledge/` — la base de connaissances

Elle prépare une tâche avec ses preuves : notices, conventions, fiches,
occurrences des témoins. Elle restitue des preuves attribuées ; elle ne décide
pas à la place de l'auteur.

```
python3 knowledge/consulter.py dossier 'Vérifier le piel et préparer une glose' --format markdown
python3 knowledge/consulter.py fiche qahal
python3 knowledge/consulter.py occurrences H6951 --limite 5
```

Le mode d'emploi est dans [`knowledge/README.md`](knowledge/README.md) et
`knowledge/ASSISTANTS.md`.

---

## La garde

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/guard-dark.svg">
  <img src="docs/diagrams/guard-light.svg" alt="Un commit se fait sur sa branche ; les crochets locaux commit-msg et pre-commit préviennent. Il part dans une pull request, inscrite dans PROPOSITIONS.md. La CI eprouver est exigée avant toute fusion : elle vérifie que le corpus se construit, que DECISIONS.md et passages/ sont à jour, et que la base retrouve ses preuves. Au vert, la fusion signée entre dans lambda-corpus. propager.yml relance alors le site et attend que /corpus/ porte la nouvelle version.">
</picture>

| garde | où | ce qu'elle refuse |
|---|---|---|
| la CI `eprouver` | `.github/workflows/eprouver.yml`, exigée sur `lambda-corpus` | un vault dont le corpus ne se construit pas avec le pipeline livré (branche `app-store` de l'app) ; un `DECISIONS.md` ou un `passages/` périmé ; une base qui ne retrouve plus ses preuves, ou dont la recherche régresse ; un chemin lu par le pipeline que la propagation ne surveille pas |
| le ruleset GitHub | la branche par défaut | une poussée directe ou forcée, un commit non signé, une fusion sans `eprouver` au vert |
| `commit-msg` | `scripts/crochets/`, sur le poste | un trailer Claude dans le message |
| `pre-commit` | `scripts/crochets/`, sur le poste | un commit qui périmerait `DECISIONS.md` |

La garde est la CI, pas les crochets. Ils annoncent à la seconde ce qu'elle
dirait après la poussée. Un crochet absent ne crée donc aucun trou : il coûte un
aller-retour de pull request rouge.

Git ne les installe jamais tout seul, et c'est voulu : un dépôt cloné ne doit
pas exécuter de code à l'insu de qui le clone.

```
python3 scripts/crochets/poser.py --dire    l'état, sans rien écrire
python3 scripts/crochets/poser.py           pose ce qui manque
```

### Deux registres, deux fichiers

| fichier | ce qu'il porte |
|---|---|
| `DECISIONS.md` | ce qui est tranché — plus exactement, où c'est écrit. Engendré par `scripts/decisions.py`, jamais modifié à la main. Il commence par ce qui attend encore l'auteur |
| `PROPOSITIONS.md` | ce qui est proposé et attend. Chaque pull request s'y inscrit, par la session qui l'ouvre : pourquoi elle existe, et ce qu'elle engage chez les voisins |

---

## Travailler ici

1. Lire `CLAUDE.md`, puis consulter la base de connaissances avant de trancher.
2. Travailler sur sa propre branche. Quand plusieurs sessions partagent le
   dépôt, chacune prend un `git worktree` : un dossier à elle, sur sa branche,
   avec le même `.git` (`SYNCHRONISATION.md`, « Plusieurs sessions à la fois »).
3. Avant de pousser, réengendrer ce qui doit l'être. La CI vérifie les deux :

   ```
   python3 scripts/decisions.py --ecrire
   python3 knowledge/decouper.py
   ```

4. Avant de dire qu'un travail est fini, appliquer `SYNCHRONISATION.md` :
   demander ce que ce travail change pour les deux autres dépôts, le porter
   chez eux, et inscrire la ligne au journal.

---

## Ce qui n'est pas dans ce dépôt

| quoi | où, et pourquoi |
|---|---|
| les textes en cours | dans un dépôt privé. L'atelier les sert aux testeurs ; ici, `corpus/in-writing/` n'en garde que les dossiers vides |
| la maquette de l'édition papier | sur le disque de l'auteur, sous `af/`, ignorée par git. Ce sont des binaires Affinity que git ne sait ni comparer ni fusionner : la mise en page est un aval du texte, pas une source |
| SBL Hebrew | une fonte sous licence propriétaire : la committer serait la redistribuer. `.gitignore` la retient |
| les transcriptions de sessions | `sessions/` et `restranscriptions/`, ignorés par git : présents pour le travail, jamais publiés |

Les autres fontes de `utilities/` sont versionnées. Ezra SIL et Frank Ruhl
Libre, sous licence OFL, sont aussi les fontes hébraïques de l'app et du site.
Taamey Frank CLM, sous GPL, reste réservée à la composition.

Les réglages d'Obsidian (`.obsidian/`) sont versionnés ; l'état de l'espace de
travail ne l'est pas, parce qu'il change à chaque panneau ouvert.

---

## Les dépôts voisins

| dépôt | ce qu'il porte | ce qu'il prend ici |
|---|---|---|
| [`ONTBibleApp`](https://github.com/ONTBible/ONTBibleApp) | le pipeline, les liseuses iOS, macOS et Android, le backend | il lit le vault et écrit `dist/` |
| [`ONTBibleWebapp`](https://github.com/ONTBible/ONTBibleWebapp) | `ontbible.com` | il compile le corpus et le publie sur `/corpus/` |
| [`.github`](https://github.com/ONTBible/.github) | la page de l'organisation, et le style des schémas | — |

Chaque dépôt protège sa branche par défaut — `lambda-corpus` pour le vault,
`app-store` pour l'app, `main` pour le site. Passage par pull request,
signatures exigées, suppression de la branche après fusion. Ici, la CI
`eprouver` doit être au vert avant toute fusion.

---

## Droits

Ce dépôt est public pour être lu, non pour être repris. Le texte de la
traduction, ses gloses, ses translittérations et ses fiches sont protégés :
tous droits réservés.

Sont permis sans demander : lire le texte, ici, sur
[ontbible.com](https://ontbible.com) et dans l'application ; citer quelques
versets dans une étude, un enseignement ou une prédication, en nommant « La
Bible ONT » ; faire un lien vers une page d'ontbible.com.

Tout autre usage demande une autorisation écrite : contact@ontbible.com. Les
fontes et les témoins de `sources/` restent sous leurs propres licences. Le
détail est dans [`LICENSE`](LICENSE).

---

Les schémas de cette page sont écrits en [D2](https://d2lang.com) dans
`docs/diagrams/`, et rendus deux fois — sombre et clair — par
`diagrams/render.py` du dépôt [`ONTBible/.github`](https://github.com/ONTBible/.github),
avec le style commun aux dépôts du projet.

Traduction et direction : Gloire Bikouta.
