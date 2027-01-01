# `sources/` — les textes en langue source

Ce que le lecteur voit quand il appuie longuement sur un verset : le texte
**dans sa langue**, hébreu ou grec, avec son analyse morphologique.

Rien ici n'est de l'ONT. Ce sont trois éditions critiques extérieures,
reprises telles quelles, et c'est tout leur intérêt : la couche fonctionnelle
de l'ONT se lit **contre** un texte qu'elle n'a pas choisi.

---

## Les sept témoins

| dossier | témoin | texte | analyse |
|---|---|---|---|
| `he-wlc/` | Westminster Leningrad Codex | domaine public | **OSHB** — CC BY 4.0 |
| `grc-sblgnt/` | SBL Greek New Testament | CC BY 4.0 | **MorphGNT** — CC BY-SA 3.0 |
| `grc-byz/` | Robinson-Pierpont, RP2018 | domaine public | domaine public |
| `gez-dillmann/` | Dillmann 1851 — guèze | domaine public | *(aucune)* |
| `lat-vulgata/` | Vulgate clémentine 1592 — latin | domaine public | *(aucune)* |
| `syr-ocp/` | Codex Ambrosianus — syriaque, saisie de l'OCP | CC BY 4.0, avec permission | *(aucune)* |
| `grc-tischendorf/` | Tischendorf 1866 — l'*Apocalypse de Moïse*, saisie de l'OCP | CC BY 4.0, avec permission | *(aucune)* |

Le guèze, le latin et le syriaque ne sont pas des langues du corpus : voir plus bas.

Les deux témoins grecs sont **côte à côte, sans marquage des divergences** —
décision de l'auteur du 30 août 2026. L'un est éclectique, l'autre byzantin ;
l'ONT ne tranche pas entre eux et ne les aligne pas mot à mot.

`MANIFEST.json` porte, par source : la licence, l'attribution exacte, le
commit amont d'où l'import a été tiré, et le compte de chaque livre.

## Les personnes — `personnes/he-wlc/<Livre>.json`

Pour chaque verset hébreu qui nomme quelqu'un, une liste alignée sur les mots du
témoin : la clé de la fiche de cette personne, ou `null`. Un verset sans personne
n'est pas dans le fichier. ==Ce n'est pas un témoin==, c'est une lecture : elle
dit lequel des vingt Shəmaʿyāh est là.

Elle est tirée de *Translators Individualised Proper Names* (TIPNR) de
[STEPBible](https://github.com/STEPBible/STEPBible-Data), Tyndale House,
Cambridge, ==CC BY 4.0==, puis relue et corrigée par l'ONT : les noms de peuple en
sont retirés, et les personnes que la liste réunit sans que l'hébreu le dise y
sont séparées. Le fichier d'origine n'est pas redistribué ici.
`scripts/verifier-les-personnes.py` contrôle chaque clé.

## L'apparat du SBLGNT — et ce qu'il n'est pas

`sources/grc-sblgnt/<livre>-apparat.jsonl` — **6 934 entrées**, même licence
CC BY que le texte.

**Il ne compare pas des manuscrits.** Il compare ==quatre éditions imprimées
modernes== : Westcott-Hort 1881, Tregelles 1857, Nestle-Aland 2012 et
Robinson-Pierpont. Une entrée dit « ici, WH porte ceci et NA28 porte cela ».
Elle ne dira ==jamais== ce que porte un codex ancien.

C'est un piège de vocabulaire, et le lecteur doit en être protégé : « apparat
critique » évoque des manuscrits, et celui-ci n'en montre aucun. Le libellé de
la liseuse doit tenir cette différence.

**Un quart est déjà à l'écran** : Robinson-Pierpont est l'une des quatre
éditions comparées, et l'ONT l'affiche comme second témoin grec. Le lecteur
*voit* cette divergence-là au lieu de lire qu'elle existe.

**Les doubles crochets sont conservés.** `⟦WH⟧` ne veut pas dire « WH » : il
veut dire ==WH imprime le passage mais le tient pour douteux==. Les endroits où
la notation paraît ne sont pas quelconques — la sueur de sang de *Luc* 22:43-44,
le « Père, pardonne-leur » de *Luc* 23:34, la finale longue de *Marc* 16:9-20,
la péricope de la femme adultère. Le champ `crochets` les porte ; les jeter
aurait fait dire à Westcott-Hort qu'ils tenaient pour sûr ce qu'ils ont
précisément voulu mettre en doute.

**Et le `;` grec est un point d'interrogation**, non un séparateur. Le
découpage des variantes ne coupe qu'après un sigle d'édition — couper sur tous
les `;` briserait chaque variante contenant une question, et le ferait en
silence puisque les morceaux resteraient du grec bien formé.

## L'attribution voyage avec la source

Elle est dans `MANIFEST.json`, à côté des données qu'elle couvre — jamais
dans un écran « à propos » tenu ailleurs. Un écran séparé se désynchronise le
jour où une source est ajoutée, et personne ne le voit.

Robinson-Pierpont n'exige rien. Le SBLGNT et OSHB exigent d'être crédités, et
le SBLGNT interdit d'être **vendu seul** — ce que l'ONT ne fait pas.

## `mgnt` est un îlot fermé, et une machine le tient

MorphGNT est en **CC BY-SA** : une clause de copyleft, donc contagieuse. Ses
étiquettes vivent dans le seul champ `mgnt`, et ==rien de la couche
fonctionnelle de l'ONT ne doit y entrer==. Un schéma qui les fusionne ne se
défusionne pas, et la clause mordrait alors sur le travail de l'auteur.

C'est la seule contrainte de ce chantier qui ne se rattrape pas après coup.
Elle n'est donc pas confiée à l'attention de qui écrira ensuite :
`scripts/eprouver-les-sources.py` refuse tout champ non déclaré à l'intérieur
de `mgnt`.

Le même cloisonnement est appliqué à l'hébreu (`oshb`) alors que CC BY ne
l'exige pas — une seule règle vaut mieux que deux.

---

## La forme, et ce qu'elle ne décide pas

Un fichier **JSONL par livre-source**, une ligne par verset :

    {"ref":"Gen.1.1","c":1,"v":1,"w":[{"t":"בְּרֵאשִׁ֖ית","oshb":{"lem":"7225","morph":"HR/Ncfsa","id":"…"}}]}

Le classement est **par référence biblique**, qui est la clé native des trois
sources. Ce dossier ==ne connaît ni les **parashiot** ni la numérotation
interne des unités ONT== (§2.2) : la jointure unité → référence est au
pipeline.

C'est délibéré, et c'est le bon joint. `dist/` n'est pas arrêté — `schema.rs`
est encore en discussion. Et surtout : la correspondance « unité ONT ↔ versets
bibliques » vit dans le sous-titre de chaque unité, et elle bougera encore ;
les données sources, elles, ne bougeront jamais.

`MANIFEST.json` porte quand même la correspondance livre-source → numéro ONT,
en **un seul endroit déclaratif** que l'auteur peut corriger sans toucher aux
93 fichiers de données.

L'ONT réunit ce que les éditions séparent — *Shemuel*, *Melakhim*,
*Ezra-Nehemyah*, *Divrei Hayamim* — d'où plusieurs livres-sources sur un même
numéro. Les références restent distinctes (`1Sam.1.1` et `2Sam.1.1`).

## Les lettres que le scribe a écrites autrement — 30 décembre 2026

Le codex écrit certaines lettres plus grandes, plus petites ou suspendues
au-dessus de la ligne, et il retourne neuf nun entre deux versets. Le
Westminster Leningrad Codex les marque, et `he-wlc/` les garde :

    {"t":"שְׁמַ֖ע","lettres":[{"forme":"grande","debut":6,"fin":7}],"oshb":{…}}
    {"ref":"Num.10.34",…,"nun_inverse":true}

- `lettres` est sur le mot, à côté de `t` et **hors de l'îlot `oshb`** : c'est
  une marque du codex, non une analyse d'OSHB ;
- `debut` et `fin` comptent des **points de code** dans `t`, la fin exclue —
  `t[debut:fin]` rend la lettre avec ses points et ses accents (`עִ֣`) ;
- `forme` vaut `grande`, `petite` ou `suspendue` ;
- `nun_inverse` est sur le verset **après lequel** le nun est écrit, comme
  OSHB le place. Il est absent ailleurs.

Il y en a vingt en tout : quatre grandes (les deux de *Dəvāřīm* 6:4, *Wa-yiqřāʾ*
11:42, *Bə-midbař* 27:5), trois petites, quatre suspendues (dont le נ de
*Shofətīm* 18:30) et neuf nun inversés (*Bə-midbař* 10, *Təhillīm* 107). Le
WLC n'en marque pas davantage : d'autres listes en comptent plus, et ce
dossier ne garde que ce que son témoin écrit.

Ces champs sont facultatifs : un lecteur qui les ignore lit le même texte
qu'avant. `scripts/eprouver-les-sources.py` refuse une lettre placée hors de
son mot, et un `apres` qui n'est ni `maqqef` ni `paseq`.

**Le maqqef et le paseq** — depuis le 30 décembre 2026 aussi. Le maqqef (`־`)
lie deux mots en une seule unité d'accent ; le paseq (`׀`) marque une courte
pause. Le signe va sur le mot **qu'il suit**, et `t` ne change pas :

    {"t":"עַל","apres":"maqqef",…}

`apres` vaut `maqqef` ou `paseq`, jamais les deux : 42 570 maqqef et 2 273
paseq, chacun après un mot du même verset. Le maqqef se colle aux deux mots,
sans espace (`עַל־גָּחוֹן`) ; le paseq s'écrit entre deux espaces (`יְהוָה ׀ אֶחָד`).
Les douze qui sont à l'intérieur d'une lecture *qere* restent dans la chaîne
`oshb.qere`, qui appartient à OSHB.

## Ce que le byzantin a demandé de coudre

Robinson-Pierpont est publié en deux jeux disjoints, et aucun ne suffit :
l'un porte les accents et la ponctuation mais aucune analyse, l'autre le
Strong et l'analyse mais un texte tout en minuscules et **sans accents**.

Prendre le second seul aurait donné un byzantin nu affiché à côté d'un SBLGNT
accentué — deux témoins qu'on présente côte à côte et qui n'auraient pas eu la
même mise. Les deux sont donc recousus mot à mot, et la couture est
**vérifiée** plutôt que supposée : l'import s'arrête net si un verset dément
l'alignement. Il tient sur les 7 953 versets.

---

## Le guèze, et pourquoi il est à part

*Ḥanokh* ne nous est parvenu ni en hébreu ni en grec. Le seul témoin complet
est en **guèze**, l'éthiopien classique — et le guèze traduit le grec, qui
traduisait l'araméen. ==C'est un témoin de second degré, et le dire fait partie
de l'honnêteté de la couche== : partout où l'araméen de Qumrân subsiste, c'est
lui qui prime, parce que c'est la langue dans laquelle le livre a été pensé.

L'assise est **Dillmann, Leipzig 1851**, la première édition critique, dans le
domaine public. Elle a un prix qu'il faut nommer : ==Dillmann n'a pas vu
Qumrân==, ayant établi son texte un siècle avant le premier fragment.

**La saisie appartient à quelqu'un, et il a dit oui.** Le texte informatique
vient de Michal Jerabek (1995), converti en Unicode par **Ran HaCohen** (2011),
université de Tel-Aviv. Sa notice n'autorisait que l'usage non commercial ; il a
donné son accord explicite le 1er septembre 2026, ==à une condition qui
n'expire pas== : être tenu informé du projet. L'épreuve refuse d'ailleurs toute
saisie sous clause non commerciale dont la permission n'est pas déclarée.

**Le découpage en versets est déduit, non donné.** Les pages ne portent qu'un
numéro de chapitre ; les frontières viennent du `።` et de 14 corrections
vérifiées. Le détail, et ce qui reste ouvert, sont dans l'en-tête de
`scripts/importer-le-gueze-de-chanokh.py`.

## Le latin, et une censure médiévale qu'on ne masque pas

Le *Ḥazon Ezra* n'est conservé dans aucune langue sémitique. Son témoin
principal est le latin, par lequel il a traversé le Moyen Âge glissé en
appendice de la Vulgate. Comme le guèze, ==c'est un témoin de second degré== :
le latin traduit un grec perdu, qui traduisait un hébreu perdu.

L'assise est la **Vulgate clémentine de 1592**, domaine public ; Wikisource n'en
est que le transporteur. On n'importe que les **chapitres 3 à 14** : les
chapitres 1-2 et 15-16 sont des additions chrétiennes hellénisées, que le
critère d'inclusion de l'ONT écarte.

**Soixante-dix versets manquent, et ce n'est pas un accident.** Le passage
7:36-105 porte sur l'intercession pour les morts, et il a été ==retranché des
manuscrits latins au Moyen Âge== parce qu'il la refusait. Robert Bensly l'a
retrouvé en 1875 dans un manuscrit du IXᵉ siècle d'Amiens qui avait échappé au
couteau — mais son édition n'existe qu'en fac-similé, et son OCR est illisible.
Le syriaque, lui, n'a jamais subi cette censure : depuis le 24 décembre 2026,
le passage se lit dans `syr-ocp/`, le second témoin de ce livre (plus bas).

**Et la numérotation est celle de la norme, parce qu'un numéro de verset est un
système de renvoi.** « Ḥazon Ezra 7:120 » doit désigner la même chose ici et
partout ailleurs.

La Clémentine, elle, numérote son chapitre 7 de 1 à 69 sans trou : chez elle la
lacune tombe **entre** 7:35 et 7:36. Le décalage a d'abord paru invérifiable —
69 + 70 = 139, quand la norme va à 140. Un verset d'écart, sans témoin pour
dire d'où il venait.

==Il venait du texte lui-même.== Le dernier verset clémentin fait 171 signes
quand les autres du chapitre en font 96, et il porte deux propositions : la
Clémentine **fusionne ses deux derniers versets**. Le décalage de +70 a ensuite
tenu sur quatre ancres — 7:36, 44, 50 et 68 tombant sur 7:106, 114, 120 et 138.

    clémentine 7:1-35    →  7:1-35            inchangé
    clémentine 7:36-68   →  7:106-138         décalé de +70
    clémentine 7:69      →  7:139 + 7:140     défusionné
    clémentine 5:55      →  5:55 + 5:56       défusionné à « Et dixi »

La seconde fusion a été trouvée le 24 décembre 2026, en alignant le syriaque :
lui portait un 5:56, et la réponse d'Ezra — *« Et dixi : Rogo Domine… »* — était
collée à la fin du 5:55 latin.

Les versets 36 à 105 n'existent donc pas dans ce fichier, et c'est la vérité :
ils manquent au témoin latin.

L'épreuve garde la règle qui va avec : une source qui déclare une lacune doit
dire ce que sa numérotation en fait.

## Le syriaque, un manuscrit pour deux livres

Le Codex Ambrosianus de Milan (B 21 inf., VIᵉ-VIIᵉ siècle), sigle `7a1`, porte
les deux apocalypses que `syr-ocp/` contient :

- ==*Ḥazon Barukh*==, dont c'est le seul témoin complet. Son hébreu est perdu.
  Le manuscrit le dit lui-même dans sa suscription, gardée au manifeste : *« le
  livre de la révélation de Baruch fils de Nériah, traduit du grec en
  syriaque »* ;
- ==*Ḥazon Ezra*==, à côté du latin : les deux témoins sont côte à côte, comme
  les deux grecs, et le syriaque porte les 70 versets que le latin a perdus.
  Décision de l'auteur du 24 décembre 2026.

==C'est un témoin de second degré==, comme le guèze et le latin.

**La saisie est celle de l'*Online Critical Pseudepigrapha*** (`2Bar-Syr.xml`,
et la version syriaque de `4Ezra.xml`, saisie par Andy Chi Kit Wong), publiée
sous CC BY 4.0. Ken Penner, qui dirige le projet, nous a en plus accordé une
permission écrite le 2 septembre 2026 qui nomme `2Bar-Syr.xml` (issue #34 de
leur dépôt ; `context/etat-des-sources.md`). Chaque fichier est épinglé par
commit et par empreinte : un amont qui change arrête l'import.

**On prend le texte établi, non l'apparat.** Chaque unité du fichier porte une
ou plusieurs leçons ; l'`option="0"` est celle que l'éditeur a retenue — le
manuscrit presque toujours, une correction savante parfois (Dedering, Ceriani,
Charles). L'apparat n'est pas importé.

**Pour Baruch, trois choses sont déclarées plutôt que masquées :**

- ==les chapitres 1 à 77 seulement==. La Lettre de Baruch (78-87) a eu sa
  propre transmission, et le fichier amont ne la porte pas ;
- ==le verset 27:8 n'a pas de ligne==. Le manuscrit n'y porte que des blancs, et
  l'édition garde le numéro ; le manifeste le nomme (`versets_sans_texte`) ;
- ==la suscription n'est pas un verset==. Elle va au manifeste, où elle se lit.

**Pour Ezra, la numérotation est celle du latin**, la moderne, pour qu'un renvoi
désigne le même verset dans les deux témoins. Trois écarts de l'amont y sont
ramenés, chacun vérifié contre la traduction anglaise que l'OCP publie à côté :

    second 10:4      →  10:44            un chiffre perdu : « la femme que tu
                                          as vue, c'est Sion » est 10:44
    7:139            →  7:139 + 7:140    défusionné à « ܘܐܠܐ ܠܐ ܡܫܬܚܪ »,
                                          « sinon, il ne resterait »
    14:11-12         absents              le syriaque ne les porte pas

Les deux témoins ont ainsi les mêmes numéros, à deux exceptions près, et elles
sont dans les manuscrits : 7:36-105 n'est que syriaque, 14:11-12 n'est que
latin.

**Le syriaque s'écrit de droite à gauche**, et la liseuse le sait déjà
(`Temoins.swift` range `syr` avec l'hébreu). Il lui faut une police qui porte
l'alphabet syriaque : c'est à l'app de la fournir, et elle est prévenue.

## Le grec de l'*Apocalypse de Moïse*, un témoin sans versets

**Décision de Gloire du 24 décembre 2026**, au sélecteur : « Oui, avec
l'avertissement ». *Tōlədōth ʾĀdām wə-Ḥawwāh* (n° 36) montre le grec que
Tischendorf a édité en 1866, saisi par l'OCP (`AdamEve.xml`, la même permission
de Ken Penner que pour Baruch). ==La phrase de `corpus-order.md` reste affichée
au-dessus== : aucun manuscrit antique ne porte ce livre, et le grec ne nous vient
que par des copies médiévales. Le livre a donc, seul de son espèce, une cause
*et* un témoin.

**Le grec n'a pas de versets.** Chacun de ses 43 chapitres est un seul bloc, et
notre texte est une restitution, pas une traduction suivie : aucune plage
biblique ne relie nos versets aux siens. Deux pièces le règlent :

- `grc-tischendorf/ToledotAdam.jsonl` porte une ligne par chapitre,
  `{"ref":"ToledotAdam.12.0","c":12,"v":0,…}` ; `v: 0` veut dire « bloc sans
  verset », et le prologue est le chapitre 0 ;
- `vis-a-vis/grc-tischendorf/toledot-adam-ve-chavah.json` dit, verset ONT par
  verset ONT, quel chapitre raconte la même chose — ou rien. ==Mieux vaut rien
  qu'un mauvais vis-à-vis.== La justification de chaque ligne est dans
  `context/toledot-adam-ve-chavah/vis-a-vis-du-grec.md`.

==L'existence de la table suffit à dire que le témoin s'accroche par blocs== :
le manifeste n'a pas de drapeau pour cela, qui serait une seconde source de
vérité. La liseuse écrit « chapitre N du grec » au-dessus du texte, pour que le
lecteur ne croie pas lire le grec exact de son verset.

`eprouver-les-sources.py` refuse une valeur de la table qui ne désigne aucun
chapitre du témoin. Le compte des versets d'une unité, lui, ne se vérifie qu'au
pipeline, qui sait les compter.

## Le latin de la Vie d'Adam — le second témoin de Tōlədōth

`lat-meyer/VitaAdae.jsonl` porte les 51 chapitres de la *Vita Adae et Evae*,
éd. W. Meyer (1878, domaine public), pris dans le même fichier de l'OCP que le
grec, sous la même permission. Quatre unités du livre (1, 2, 7 et 10) suivent
le latin et non le grec. Même forme : une ligne par chapitre, `v: 0`, et une
table dans `vis-a-vis/lat-meyer/`.

## L'araméen de Qumrân — le Sefar Gibbaraya

`arc-abegg/SefarGibbaraya.jsonl` porte les fragments du Livre des Géants : 1Q23,
1Q24, 2Q26, 4Q203, 4Q530 à 4Q533 et 6Q8, d'après la transcription de M. Abegg,
J. Bowley et E. Cook (`ETCBC/dss`, ==CC BY-NC 4.0==).

- ==La clause non commerciale est tenue== : ce texte ne paraît que dans l'app et
  sur le site, qui sont gratuits, et l'imprimé n'a pas de texte source (décision
  de Gloire du 31 août 2026). Le jour où l'un des deux deviendrait payant, cette
  source serait à retirer ou à renégocier.
- ==Les restitutions des éditeurs modernes ne sont pas reprises.== « […] » marque
  ce que le cuir a perdu. Le lecteur ne voit que des lettres écrites par un scribe.
- Un bloc est un fragment, ou une scène d'un fragment. `label` dit où le lire :
  « 4Q530, fragments 2 ii + 6-12, lignes 6 à 12 ». Un fragment qui garde moins de
  douze lettres sûres n'est pas repris.

## Le slavon — le Ḥazon Avraham

Ce livre ne survit qu'en slavon d'église, et personne n'en avait mis le texte en
ligne sous une licence claire. L'ONT l'a transcrit de l'édition de Tikhonravov
(1863, domaine public), qui publie deux manuscrits :

- `cu-silvestre/` : le recueil de Sylvestre, XIVᵉ siècle, le plus ancien. Il
  s'arrête au chapitre 31, et le chapitre 0 est son titre ;
- `cu-volokolamsk/` : une *Palaea* du XVᵉ siècle, retouchée, mais complète.

La transcription, page par page avec les notes de l'éditeur, est dans
`context/chazon-avraham/slavon-de-tikhonravov/`. Sa notice dit comment elle a été
contrôlée, et sa limite : ==aucun slaviste ne l'a relue==. Le JSONL garde le texte
du manuscrit, non les corrections proposées en note.

## Ce que cette couche ne couvre pas

**68 livres ONT sur 70.** Les deux qui restent sont du corpus étendu :

    06  Yovelim                    40  Tsavaʾat Levi

Ils survivent en guèze, en slavon, en grec et en latin médiévaux ou par
fragments araméens. *Ḥazon Barukh* a quitté cette liste le 24 décembre 2026,
avec son syriaque, et *Tōlədōth* le même jour, avec le grec de
l'*Apocalypse de Moïse* — sa phrase de transmission restant affichée. *Sefar
Gibbaraya* et le *Ḥazon Avraham* l'ont quittée le 31 décembre 2026.

Ce n'est pas un manque de l'import : c'est l'état du corpus. Le dire ici vaut
mieux que de le laisser découvrir à l'usage.

### Le témoin ne se corrige pas — le cas des cinq Voyants des Chroniques

**Relevé le 18 septembre 2026, et déclaré plutôt que réparé.** L'OSHB range
sous deux numéros différents ==un seul et même titre== :

    1Sam 9:9 ×2, 9:11, 9:18, 9:19    d/7203 a    Td/Vqrmsa    le Voyant
    2Chr 16:7, 16:10                 d/7200      Td/Ncmsa     le Voyant
    1Chr 9:22, 26:28, 29:29          d/7200      Td/Ncmsa     le Voyant

Même graphie `הָרֹאֶה`, même office, même personnage parfois — Shemuel est dit
le Voyant dans les deux colonnes. ==Ce qui les sépare est l'analyse
morphologique, non le sens== : là où l'OSHB lit un ==participe==, il donne le
numéro du ==nom== (7203 a) ; là où il lit un ==nom==, il donne celui du
==verbe== (7200).

La mesure est exhaustive et symétrique, ce qui est ce qui la rend rapportable :

    7200 étiqueté nom commun      5 occurrences   toutes « le Voyant »   sans exception
    7203 a                        5 occurrences   toutes en participe    sans exception

**Ce que ça coûte au lecteur.** Cinq occurrences du Voyant restent inertes dans
la liseuse, et ==aucune écriture de fiche ne peut les atteindre== : la jointure
passe par le numéro, et ces cinq-là portent celui du verbe. Établi par la
session iOS sur son propre code, par une épreuve et non par une relecture.

**Ce qu'on ne fait pas, et c'est la règle qui compte.** ==On ne récrit pas
l'annotation du témoin pour que notre liseuse s'allume.== Trois raisons, et la
première suffirait :

- `MANIFEST.json` déclare `he-wlc/` comme étant l'OSHB, avec ==le commit amont
  d'où l'import a été tiré==. Modifier un lemme ferait de notre copie autre
  chose que ce qu'elle annonce — ce n'est plus une question d'exactitude, c'est
  ==une attribution fausse== ;
- le projet tient que ==le témoin fait foi==. Le corriger pour obtenir l'effet
  qu'on souhaite est l'inversion exacte de ce principe : on ne mesurerait plus
  le témoin, on mesurerait notre attente ;
- c'est ==le même cas que la quatrième limite du pont==, un étage plus bas. Là,
  un défaut d'amont a été déclaré plutôt que réparé, au motif qu'un import
  refait est un import dont personne ne sait ce qu'il a changé. Le faire ici
  après l'avoir refusé là serait incohérent.

**Ce qu'on fait à la place.** On le déclare — c'est cette section — et la
question se porte ==en amont, chez l'OSHB==, à qui l'arbitrage appartient : ils
sont l'éditeur de cette annotation, et l'incohérence est dans leur table, non
dans notre lecture. Une écriture publique à un projet tiers engage le nom du
projet : elle relève de l'auteur, non d'une session.

==Une limite mesurée et déclarée vaut mieux qu'un témoin retouché.==

## `he-wlc/scribal-breaks.json` — les blancs du scribe

Le scribe ouvrait une section en laissant un blanc : une *petuḥah* (פ), où la
ligne s'arrête et le texte reprend à la ligne suivante, ou une *setumah* (ס),
un espace au milieu de la ligne. C'est la division native du texte, celle qui
donne son nom à la **parashah** (§2.3 du `CLAUDE.md`).

morphhb les porte (`<seg type="x-pe">`, `<seg type="x-samekh">`), mais
l'importeur du témoin ne garde que les mots et les notes, et les jetait.
`scripts/import-scribal-breaks.py` les relève **au même commit amont** que le
témoin (il refuse un clone qui n'y est pas) : 1 181 *petuḥot* et 1 981
*setumot*, dont 90 tombent au milieu d'un verset (Gn 35:22, par exemple).
C'est pourquoi la position se donne en mots (`words_before`, `verse_words`).

==Les fichiers du témoin ne bougent pas.== Le manifeste ne déclare pas ce
fichier, donc `sources.rs` ne l'émet pas : comme le pont, c'est un outil de
travail. Il sert le découpage de la lecture en paragraphes, décision de
l'auteur du 16 décembre 2026 : les blancs du scribe, plus des paragraphes de
sens à l'intérieur des blocs trop longs.

## `manuscripts/` — les manuscrits, qu'on regarde et qu'on ne copie pas ici

`manuscripts/catalog.json` dit où sont les photographies et les transcriptions ;
`scripts/manuscripts.py` les va chercher pour un verset et les range dans
`~/ONTBible/manuscrits/` (ou `$ONT_MANUSCRIPTS`). ==Aucune image n'entre dans le
dépôt==, pour deux raisons : leur poids, et leurs droits.

| manuscrit | ce qu'on en a | droits |
|---|---|---|
| codex de Leningrad, 1008 | les 920 pages du texte, en couleur | le site dit « domaine public », la mire sur la page dit « © Bruce E. Zuckerman » : on consulte |
| grand rouleau d'*Ésaïe* (1QIsaᵃ) | les 54 colonnes, repérées une à une | domaine public |
| autres rouleaux du désert de Juda | le texte seul, dans `he-judean-desert/` | CC BY-NC 4.0 |
| codex d'Alep, vers 930 | l'adresse de la page | on consulte |
| papyrus et codex grecs à majuscules | l'adresse de la photo ; le texte est dans `grc-manuscripts/` | photos : droits des bibliothèques, on ne télécharge pas |

L'index des pages de Leningrad vient du Wikisource hébreu ; il couvre les 23 213
versets du témoin. ==Une fiche peut citer ce qu'on a vu== et donner le lien ; montrer
une image à un lecteur demande d'abord de vérifier ses droits, et seul le rouleau
d'*Ésaïe* est libre sans réserve.

La transcription des rouleaux ne note pas tous les blancs ; l'image tranche.

Pour la *Berit Hadashah*, le texte vient du dossier voisin, `grc-manuscripts/`, et
l'outil ajoute l'adresse des photos.

## `he-judean-desert/` — les rouleaux bibliques du désert de Juda

Décision de l'auteur du 1er janvier 2027 : reprendre la transcription de Martin Abegg.
262 rouleaux, 11 168 versets, de Qumrân, Murabbaʿat, Massada et des grottes voisines : un
fichier par rouleau, une ligne par verset. `scripts/judean_desert_scrolls.py` l'écrit.

    {"ref":"Isa.9.1","c":9,"v":1,"ou":"8:18-19","t":"העמ ההולכים בחושך | ראו אור גדול … ▢▢▢"}

`ou` dit le fragment ou la colonne, puis les lignes.

| signe | ce qu'il dit |
|---|---|
| `▢▢▢` | un blanc laissé par le scribe |
| `[…]` | perdu, ou restitué par un éditeur moderne |
| `א֯` | une lettre abîmée, lue sans certitude |
| `⁽י⁾` | une lettre ajoutée au-dessus de la ligne |
| `⟨י⟩` | une lettre corrigée par une main ancienne |
| `⟦י⟧` | une lettre effacée par une main ancienne |
| `\|` | une fin de ligne ; `‖`, un autre fragment |

==On ne prend que ce que le cuir porte== : ce que les éditeurs ont deviné n'y est pas.
Un mot peut finir par la forme ordinaire de la lettre (`העמ`) : la transcription la donne ainsi.

==Licence : CC BY-NC 4.0==, M. Abegg, J. Bowley, E. Cook, édités par J. Jacobs, M. Naaijer
et D. Roorda (ETCBC/dss). La clause non commerciale est tenue : ==l'app et le site sont
gratuits, et le resteront== (l'auteur, 1er janvier 2027). Rien de ce dossier n'entre dans
un livre vendu. Comme `grc-manuscripts/`, il n'est pas au `MANIFEST.json`.

Chaque verset assez long a été confronté au codex de Leningrad : aucun n'est rangé sous un
faux numéro. Les écarts qui restent sont des trous du cuir ou de vraies variantes.

## `grc-manuscripts/` — les manuscrits grecs, recopiés lettre à lettre

Décision de l'auteur du 1er janvier 2027. Ce dossier porte le texte de tous les papyrus
et codex à majuscules de la *Berit Hadashah* que l'INTF, à Münster, a transcrits, et
les livres que seul l'IGNTP, à Birmingham, donne (`igntp` dans le catalogue) : un fichier par manuscrit, une ligne par verset, et `catalog.json` pour les dates et les
livres. `scripts/greek_transcriptions.py` l'écrit ; on ne le corrige pas à la main.

    {"ref":"Jn.1.18","c":1,"v":18,"t":"θ̅ν̅ ουδεις εωρακεν πωποται· μο̣|νογενης θ̅ς̅ …"}

| signe | ce qu'il dit |
|---|---|
| `θ̅ς̅` | un nom sacré abrégé, avec la barre du scribe |
| `[ου]` | des lettres que personne n'a vues : l'éditeur les restitue |
| `ο̣` | une lettre abîmée, lue sans certitude |
| `\|` | une fin de ligne ; `‖`, une fin de page au milieu du verset |
| `▢▢▢` | un blanc |
| `[… blanc …]` | un passage que le scribe n'a pas trouvé dans son modèle, et qu'il laisse vide |
| `[… perdu …]` | un trou, ou une page perdue |
| `⟨1re main : ος ; correcteur 3 : θεος⟩` | ce que le scribe avait écrit, puis ce qu'une autre main a mis |
| `ημω(ν)` | des lettres que le scribe a abrégées (Birmingham) |
| `›` | un chevron du scribe, qui signale une citation ou remplit la ligne |
| `⟦ε⟧` | des lettres que le scribe a grattées |
| `"omis":true` | le manuscrit saute ce verset, selon ses éditeurs |
| `Jn.titre`, `Jn.fin` | le titre que le manuscrit donne au livre |

==Licence : CC BY 4.0==, Institut für Neutestamentliche Textforschung et International
Greek New Testament Project. L'attribution est due partout où ce texte paraît. Nous avons changé la notation, du TEI à celle-ci, pas le
texte, sauf quelques fautes de saisie : des lettres tapées au clavier latin, et six versets
de P41 et de 0209 rangés sous un faux numéro. Les mots écrits en marge ne sont pas
repris, sauf quand un correcteur les y a mis. ==Le dossier n'est pas au `MANIFEST.json`== : le lecteur ne le voit pas encore.

**Un manuscrit absent d'un verset ne prouve rien à lui seul** : la page peut être perdue,
ou pas encore transcrite (`sans_transcription` dans le catalogue). Une omission se
confirme sur la photo.

Birmingham comble 72 manuscrits (*Jean*, *Romains*, *Galates*, *Éphésiens*), pris dans la
copie des archives du web quand son serveur ne répond pas. Deux fichiers, 0150 et 0261 en
*Galates*, portent encore une licence CC BY-NC-SA : on les laisse. Le codex Zacynthius (040)
vient de son propre dépôt, `itsee-birmingham/codex-zacynthius-xml`.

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

Le codex Nitriensis (027, *Évangile de Luc*, VIIe siècle selon Münster) vient de l'édition de
Tischendorf, 1857, dans le domaine public. C'est un palimpseste (du grec *palin*, « de nouveau », et
*psaō*, « gratter ») : vers l'an 900, un scribe syriaque a effacé ce *Luc* à l'éponge pour copier
un livre de Sévère d'Antioche par-dessus. Tischendorf a lu le grec sous le syriaque, et imprime
86 pages de texte. Chacune a été lue à l'œil par deux lecteurs qui ne se voyaient pas. Les contrôles :

- 17 lignes sur 4 305 différaient, dont deux par une lettre : tranchées sur l'image ;
- 370 lignes où les deux lecteurs s'accordaient contre le texte attendu, revues sur l'image :
  aucune lettre fausse, ce sont les graphies du scribe ;
- une soixantaine de graphies que Tischendorf confirme dans sa préface : elles y sont ;
- le passage qu'il annonce au bas de chaque page, comparé à nos versets.

`027-tischendorf-1857.txt` garde la lecture ligne par ligne, avec la table des chapitres et les
nombres de la marge. À savoir en lisant les versets :

- le scribe ne sépare pas les mots : ==les espaces sont de nous==, les lettres sont les siennes ;
- il saute trois passages parce que deux phrases finissent pareil, et son œil passe de l'une à l'autre : *Luc* 7:20,
  14:27, et la fin du fils qui revient, 15:20-21. Une main du IXe siècle environ a remis ce dernier dans la marge ;
- il n'a pas *Luc* 22:43-44, l'ange et la sueur comme du sang. Le papyrus P75 et le codex Vaticanus ne
  l'ont pas non plus ;
- entre les pages conservées, le texte est perdu, non omis : une ligne `"omis":true` ne se pose
  que là où la page continue.

Le codex Guelferbytanus B (026, « Q », Ve siècle) ne nous donnait que *Jean*, par Birmingham. Son
*Luc*, 208 versets, vient de l'édition de Tischendorf, 1860, dans le domaine public. C'est aussi un
palimpseste : ses treize feuillets sont à Wolfenbüttel, sous un livre latin d'Isidore de Séville.
26 pages, lues à l'œil par deux lecteurs qui ne se voyaient pas. Les contrôles :

- 5 lignes sur 1 458 différaient, dont une par une lettre : tranchée sur l'image ;
- 151 lignes où les deux lecteurs s'accordaient contre le texte attendu, revues sur l'image :
  aucune lettre fausse ;
- le passage imprimé au bas de chaque page, comparé à nos versets ;
- le commentaire de Tischendorf, page par page. Il corrige deux fois sa propre impression, et nous
  le suivons : le scribe a écrit `ζακχεαι` en *Luc* 19:5, et un nombre de la marge est 99.

`026-tischendorf-1860.txt` garde la lecture ligne par ligne, *Jean* compris. À savoir en lisant :

- les espaces entre les mots sont de nous, comme pour le Nitriensis ;
- il a *Luc* 22:43-44, l'ange et la sueur comme du sang, que le Nitriensis n'a pas, et *Luc* 23:34,
  « Père, pardonne-leur » ;
- pour *Jean*, nous gardons la transcription de Birmingham. Nos 38 versets lus chez Tischendorf s'en
  écartent par les lettres à huit endroits : 12:3, 12:5, 12:6, 12:7, 12:9, 12:15, 14:11, 14:12. En 12:6, Birmingham n'a pas
  « il dit cela, non parce que », que Tischendorf lit sur deux lignes. Seule une photo trancherait.

Le codex Purpureus Petropolitanus (022, « N », VIe siècle) est écrit à l'encre d'argent sur un parchemin
teint en pourpre. Nous avions son *Marc* et son *Jean*. Son *Matthieu* et son *Luc*, 995 versets,
viennent de l'édition de Cronin, 1899, dans le domaine public. 54 pages, lues à l'œil par deux
lecteurs qui ne se voyaient pas. Les contrôles :

- sur 1 848 lignes, aucune lettre ne différait ; deux lignes seulement, par la place d'une espace
  entre des points ;
- une centaine de mots qu'aucun autre témoin n'a dans le même verset, revus sur l'image : aucune lettre fausse.

`022-cronin-1899.txt` garde la lecture ligne par ligne ; `022-cronin-1899-notes.tsv`, ses notes en
latin sur les lettres grattées ou ajoutées, que les versets ne reprennent pas. À savoir en lisant :

- ==Cronin écrit en entier ce que le scribe abrège== : `ιησους`, et non `ι̅ς̅`. Dans *Marc* et *Jean*, qui
  viennent d'ailleurs, les noms sacrés gardent leur barre ;
- il ne donne pas les fins de ligne : pour ces deux livres, `|` est une fin de colonne ;
- `[...]` compte les lettres perdues, un point pour chacune ;
- il imprime tantôt ce que la première main avait écrit, tantôt le mot corrigé : sa note le dit ;
- il manque plus de la moitié des feuillets. Une page perdue se voit à `[… perdu …]`, ou à un saut de versets ;
- la page saute *Luc* 22:43-44, l'ange et la sueur comme du sang, et garde *Luc* 23:34, « Père, pardonne-leur » ;
- Cronin oublie trois numéros de versets (*Matthieu* 8:34 et 9:38, *Luc* 12:21), et en pose cinq quelques
  mots à côté (*Matthieu* 8:11, 13:42, 15:14, *Luc* 3:2, 3:5) : nos versets suivent le découpage habituel.

Le codex Claromontanus (06, « D », VIe siècle) porte toutes les lettres de *Shaʾul* en grec et en latin,
face à face, une unité de sens par ligne. Birmingham nous en donnait *Romains*, *Galates* et *Éphésiens*.
Les onze autres, *Hébreux* comprise, 1 598 versets, viennent de l'édition de Tischendorf, 1852, dans le
domaine public. 367 pages lues à l'œil par deux lecteurs qui ne se voyaient pas. Les contrôles :

- 7 737 lignes lues deux fois. Quatre seulement différaient par des lettres, toutes coupées par notre propre
  cadrage : elles ont été relues sur la page entière ;
- le début de *Galates*, 1 932 lettres, comparé à Birmingham : une différence, en 1:8, où l'édition
  imprime `εστω` et Birmingham lit `εστως` ;
- l'appendice de Tischendorf, 2 244 notes latines, presque toutes sur un mot du grec : 2 190 citent
  exactement ce que nous lisons à cette ligne. Presque tout le reste tient à des notes qui couvrent plusieurs lignes.

`06-tischendorf-1852.txt` garde la lecture ligne par ligne, et `06-tischendorf-1852-notes.tsv` les notes, chacune
à son verset : l'outil les affiche. Elles ont été lues une seule fois. À savoir en lisant :

- ==le texte est celui de la première main==. Les notes disent ce que les correcteurs ont changé : `D**`, un Grec
  du VIIe siècle environ ; `D***`, un autre du début du IXe ; `Dnov`, quelqu'un du XVIe. En *1 Timothée* 3:16, le scribe a écrit
  `ο`, « ce qui a été manifesté en chair », et c'est `D***` qui en a fait `θ̅ς̅`, « Dieu » ;
- ==*1 Corinthiens* 14:13-22 est d'une main plus tardive==, qui a refait deux feuillets : le champ `main` le dit ;
- *1 Corinthiens* 14:34-35 vient après le verset 40, et *Colossiens* vient avant *Philippiens* ;
- les espaces entre les mots sont de nous ; le scribe en laissait seulement autour des titres ;
- `[..]` compte les lettres grattées que Tischendorf n'a pas pu lire, un point pour chacune ;
- trois fautes de l'impression sont corrigées d'après ses notes (*Colossiens* 1:21 `υμας`, *Philippiens* 3:6 `ζηλος`,
  *1 Timothée* 4:7 `γραιωδις`). Cinq fois, la note et le texte se contredisent sans qu'il dise lequel est juste :
  nous gardons le texte imprimé (*1 Corinthiens* 15:57, *2 Corinthiens* 6:12, *1 Timothée* 2:15 et 5:8, *Hébreux* 7:5) ;
- entre *Philémon* et *Hébreux*, deux pages portent en latin une liste des livres saints avec leur nombre de
  lignes. Elle compte l'*Épître de Barnabé*, le *Pasteur*, les *Actes de Paul* et la *Révélation de Pierre*, et
  ne nomme ni *Philippiens*, ni *Thessaloniciens*, ni *Hébreux*. Nous ne l'avons pas recopiée.

Le codex Freerianus (016, « I », Ve siècle) a été acheté en 1906 à Gizeh, près du Caire : un bloc de parchemin noir et dur, dont on a décollé
les feuilles une à une avec un couteau. Il reste 84 feuillets à demi rongés,
des lettres de *Shaʾul*, *Hébreux* comprise. Birmingham nous en donnait *Galates* et *Éphésiens* ; les onze autres lettres, 417 versets, viennent
de l'édition de Sanders, 1918, dans le domaine public. 51 pages lues à l'œil par deux lecteurs qui ne se
voyaient pas. Les contrôles :

- 1 613 lignes lues deux fois : aucune lettre ne diffère, et un seul point sous une lettre ;
- *Galates* et *Éphésiens*, comparées à Birmingham : 70 versets, trois lettres de différence parmi celles qui se voient.
  En *Galates* 4:8 Sanders lit `ουσιν` et Birmingham `ουσι` ; en *Éphésiens* 2:16 et 3:19 il imprime `ιου` et
  `γληρωθη`, où Birmingham lit `του` et `πληρωθη`. Les deux
  éditions ne mettent pas toujours les crochets à la même lettre ;
- 241 des 254 notes de Sanders qui nomment un mot se vérifient dans notre texte. Les 13 autres s'expliquent, par
  exemple quand le mot est dans une partie perdue.

`016-sanders-1918.txt` garde la lecture ligne par ligne, et `016-sanders-1918-notes.tsv` les notes, à leur verset. À savoir :

- ==ce qui est entre crochets n'est pas un témoignage du manuscrit== : Sanders l'a rempli d'après le texte de
  Westcott et Hort, pour que la ligne se lise. Ne jamais citer ce codex pour un mot entre crochets ;
- ses notes disent la leçon de Westcott et Hort : « `διδασκαλια` pro `αληθεια` » veut dire que le
  manuscrit porte `αληθεια`, « vérité » (*1 Timothée* 5:17) ;
- en *Colossiens* 2:17-18, le scribe passe de « ce qui vient » à « ce qu'il a vu » : les mots entre les deux manquent ;
- *Hébreux* vient après *2 Thessaloniciens* ;
- les numéros de versets sont ceux du SBLGNT. Sanders en place quelques-uns un peu plus loin, et en oublie six.

Le codex Coislinianus (015, « H », VIe siècle) vient du Mont-Athos. En 1889, ses 41 feuillets connus
étaient dispersés entre Paris, l'Athos, Moscou, Saint-Pétersbourg, Kiev et Turin. Birmingham nous en donnait
*1 Corinthiens* et *Galates* ; *2 Corinthiens*, *Colossiens*, *1 Thessaloniciens*, *Hébreux*, les deux lettres à
*Timothée* et *Tite*, 187 versets, viennent de l'édition d'Henri Omont, 1889, dans le domaine public. 41 pages lues à l'œil
par deux lecteurs qui ne se voyaient pas. Les contrôles :

- 1 292 lignes lues deux fois : une seule lettre du texte diffère (*1 Timothée* 3:9), tranchée sur l'image ;
- *1 Corinthiens* et *Galates*, comparées à Birmingham : 41 versets communs. Omont lit `υμας` et Birmingham `ημας` en
  *Galates* 1:6 ; Omont a un sigma de trop en 2:14. Quatre fois, Omont imprime `ημεις` là où
  Birmingham voit que le scribe avait écrit `ημις`, corrigé ensuite ;
- la liste où Omont relève les écarts de son texte avec l'édition de Gebhardt a été lue en entier et confrontée à la nôtre.

`015-omont-1889.txt` garde la lecture ligne par ligne, avec les sommaires des chapitres ; `015-omont-1889-notes.tsv`,
ce qui est écrit au-dessus des lignes et dans les marges. À savoir :

- le texte est coupé ==en stiques== : une ligne par membre de phrase. Sa dernière page dit pourquoi : « une lecture facile à saisir » ;
- une main plus tardive a repassé toutes les lettres à l'encre et ajouté esprits, accents et points. Les accents ne
  sont pas recopiés, et un point ne prouve rien du premier scribe ;
- la marge nomme ==la source des citations== : « Psaume 2 », « Deutéronome », « Ésaïe » en face d'*Hébreux* 1 et 2 ;
- la dernière page (p. 53 de l'édition) dit que le livre ==a été comparé à l'exemplaire de Césarée, de la bibliothèque de
  Pamphile, écrit de sa main== ;
- seize pages ont disparu, et on les lit quand même. L'encre épaisse du repassage ==a déteint sur la page d'en face== :
  une trace jaune, à l'envers. Omont en a lu une (*Colossiens* 3:11-13) ; J. Armitage Robinson, seize, dans
  *Euthaliana*, 1895, domaine public. Elles ajoutent 42 versets, dans cinq lettres, et en complètent six autres.

Contrôles de ces seize pages : 256 lignes lues deux fois, aucune lettre visible ne diffère. Deux pages sont de *Galates*
(4:27-30 et 5:6-10), que Birmingham a relues de son côté : ==toutes les lettres que Birmingham voit (236) sont les
mêmes==. Dans `015-robinson-1895.txt`, une lettre entre `{ }` semble là sans être sûre ; dans le témoin, elle porte un point
dessous.

Robinson a aussi vu ce que la première main avait écrit sous l'encre ajoutée (`015-robinson-1895-notes.tsv`). En
*Hébreux* 1:3, « par lui-même » est un ajout ; en *1 Timothée* 6:11, `πραυπαθειαν`, « la douceur », a été changé en
`πραυτιτα θειαν`, « une douceur divine ».

Le 0130 (IXe siècle) est à Saint-Gall : trois feuillets d'un livre grec et latin, effacés puis réemployés dans des livres latins.
Münster nous en donnait *Marc* ; *Luc* 1:20-32 et 1:64-79, 29 versets, viennent de Tischendorf, *Monumenta sacra inedita*,
*Nova collectio*, t. III, 1860, dans le domaine public. Les contrôles :

- 88 lignes lues deux fois, aucune lettre ne diffère ;
- ses deux pages de *Marc* 2, comparées à Münster. Sur celle qu'il dit facile à lire, aucune lettre ne diffère, mais il lit `αγε`, la
  fin de `υπαγε`, « va », à la fin de 2:9, là où Münster restitue « et marche ». Sur celle qu'il dit très difficile, trois
  mots diffèrent : `ιδε` et `ειδεν`, `επι` et `επε`, `κατακεισθαι` et `κατακλιθηναι`. ==Une page difficile se cite donc avec prudence== ;
- en *Luc*, ce qui est entre crochets (1:25 et 1:27-32) a été gratté au couteau : Tischendorf le lit sans le garantir. Ses remarques
  sont dans `0130-tischendorf-1860-notes.tsv`.

À savoir : en *Luc* 1:28, malgré le grattage, Tischendorf est sûr d'un point : « bénie es-tu entre les femmes », que d'autres
manuscrits ajoutent là, ne peut pas y avoir été.

Le codex Porphyrianus (025, « P », IXe siècle) est un palimpseste qui appartenait à Porphyre Ouspenski : sous un
texte achevé en 1301, les *Actes*, les lettres catholiques, toutes les lettres de *Shaʾul*, *Hébreux* comprise, et l'*Apocalypse*.
Münster nous en donnait *Actes*, *Apocalypse*, *Jude* et le début de *1 Jean*. Les dix-neuf autres lettres et la suite de *1 Jean*,
2 588 versets, viennent de Tischendorf, *Monumenta sacra inedita*, *Nova collectio*, t. V, 1865, dans le domaine public.
364 pages lues à l'œil par deux lecteurs qui ne se voyaient pas. Les contrôles :

- 8 698 lignes lues deux fois : 22 diffèrent par des lettres, toutes tranchées sur l'image ;
- *1 Jean* et *Jude*, comparées à Münster : 27 versets communs. 24 sont identiques lettre à lettre ; deux autres s'arrêtent chez
  Münster au bas d'une page (*1 Jean* 1:6 et 2:2), et nous les donnons entiers ; en *Jude* 16, Münster a un `ο` de plus ;
- les feuillets perdus que Tischendorf énumère dans sa préface tombent exactement là où notre découpage s'interrompt ;
- son commentaire, lu en entier : il confirme les graphies surprenantes que nos lecteurs avaient signalées.

`025-tischendorf-1865.txt` garde la lecture ligne par ligne, et `025-tischendorf-1865-notes.tsv` un choix de ses remarques : lettres
grattées, corrections, pages difficiles. À savoir :

- ==le scribe saute d'une phrase à l'autre quand deux phrases finissent pareil== : *Romains* 2:13 et le début de 6:23, la fin de
  *1 Corinthiens* 15:44. Ce n'est pas une autre version du texte, c'est un œil qui a glissé ;
- ==la louange finale de *Romains* y est deux fois== : après le chapitre 14 (`Ro.14.24` à `14.26`) et à la fin (`Ro.16.25` à `16.27`) ;
- *Hébreux* vient après *2 Thessaloniciens*, avant *1 Timothée* ;
- en *1 Jean* 5:7-8, trois témoins seulement : le souffle, l'eau et le sang ;
- la barre d'un mot abrégé ne couvre souvent que son milieu : elle est placée ici comme l'édition l'imprime, à une lettre près ;
- les titres étaient à l'encre rouge, que le produit de Tischendorf ne réveille pas : presque tous sont douteux, et plusieurs manquent ;
- les espaces entre les mots sont de nous. Le scribe laissait un blanc là où commence une lecture publique.

**Vingt et un petits fragments** (1er janvier 2027). Ce sont des feuillets isolés, souvent une page ou deux, que
Münster a photographiés et n'a pas encore transcrits, ou qu'elle n'a transcrits qu'en partie. Chacun vient de
son ancienne édition, dans le domaine public, nommée dans `editions/catalog.json` :

| manuscrit | ce qu'il porte | édition |
|---|---|---|
| 070, 029 | leur *Luc* (nous n'avions que *Jean*) | Amélineau, 1895 |
| 067, 0321, 088 | *Matthieu* 14 ; *Matthieu* 24-26 ; *1 Corinthiens* 15-16 et *Tite* 1 | Tischendorf, 1855 |
| 0181, 059, 0182, 058, 0185, 0186, 0237 | *Luc* 9-10 et 19, *Marc* 15, *Matthieu* 15 et 18, *1* et *2 Corinthiens* | Wessely, 1912-1914 |
| 0293, 092b | *Matthieu* 26, *Marc* 12 | Harris, 1890 |
| 094 | *Matthieu* 24 | Gregory, 1909 |
| 069, 0163 | *Marc* 10-11, *Apocalypse* 16 | Grenfell et Hunt, 1898 et 1908 |
| 0173, 0174 | *Jacques* 1, *Galates* 2 | *Papiri greci e latini*, 1912-1913 |
| 0241, 061 | *1 Timothée* 3-4 et 6 | Bartlet, 1917 ; Zahn, 1884 |

Les contrôles :

- 3 246 lignes lues par deux lecteurs qui ne se voyaient pas : six diffèrent par une lettre, tranchées sur l'image ;
- cinq feuillets que Münster ou Birmingham ont aussi transcrits. Sur P11, nos dix versets portent les mêmes lettres que les leurs.
  Sur le *Jean* de 070, 81 versets communs, 99 % des lettres ;
- chaque verset de plus de 25 lettres, comparé au SBLGNT : quatre ne lui ressemblent pas, et ce sont des phrases en plus ou des mots
  ajoutés par le scribe.

Chaque manuscrit a son fichier ligne par ligne, et un fichier de notes quand l'édition dit quelque chose du parchemin. À savoir :

- ==un crochet ne dit pas la même chose partout==. D'ordinaire, il entoure une lettre perdue. Chez Gregory (094), il entoure une lettre
  mal vue : elle porte ici un point, comme chez Münster ;
- la plupart de ces lignes sont à moitié restituées. ==On ne cite que ce qui est hors des crochets== ;
- 067 et 0321 étaient un seul numéro. Tischendorf les imprime ensemble ; Münster les sépare, et les pages n'ont pas le même nombre de lignes ;
- 0321, 070 et 029 n'ont pas tous leurs feuillets ici : d'autres sont sans édition libre.

Le codex Guelferbytanus A (024, « P » pour les Évangiles, VIe siècle) est un palimpseste de Wolfenbüttel. Au Moyen Âge, on a gratté plusieurs vieux livres
pour recopier dessus Isidore de Séville : celui-ci, le 026, et une lettre aux *Romains* en gotique, traduite par Ulfila. Münster nous en donnait
*Matthieu* et *Jean* ; *Marc* et *Luc*, 374 versets, viennent de Tischendorf, *Monumenta sacra inedita*, *Nova collectio*, t. VI, 1869, dans le
domaine public. 68 pages lues à l'œil par deux lecteurs qui ne se voyaient pas. Les contrôles :

- 3 282 lignes lues deux fois : quatre diffèrent par une lettre, tranchées sur l'image ;
- six pages de *Matthieu* et de *Jean*, que Münster a aussi transcrites : 34 versets communs, 29 identiques lettre à lettre. Dans les cinq autres,
  Münster répète un mot (*Matthieu* 4:1), écrit en entier un nom abrégé (4:6), s'arrête au bas de la page (*Jean* 1:34, donné ici en entier), lit `ηνεωχθησαν` où
  Tischendorf lit `ανεωχθησαν` (3:16), et remplit un trou autrement que lui (1:11) ;
- le commentaire de Tischendorf, lu en entier : il confirme les graphies surprenantes que nos lecteurs avaient signalées.

`024-tischendorf-1869.txt` garde la lecture ligne par ligne, et `024-tischendorf-1869-notes.tsv` les remarques de l'éditeur. À savoir :

- ==le début de *Marc* et celui de *Luc* ont disparu== : les premières lignes étaient à l'encre rouge. « Fils de Dieu », en *Marc* 1:1, est
  restitué par l'éditeur. Ne jamais citer ce codex pour ces mots ;
- en *Luc* 20:31, le scribe avait d'abord écrit « semence », puis l'a remplacé par « enfants » ;
- il garde *Marc* 15:28, « il a été compté parmi les sans-loi », que les plus anciens n'ont pas ;
- *Luc* 20:30 a ici sa phrase entière, « et le deuxième prit la femme », que le SBLGNT réduit à trois mots ;
- deux pages portent la table des chapitres de *Matthieu*. Elle n'est pas recopiée.

**Un numéro retiré n'est pas un manuscrit de plus.** L'INTF garde dans sa liste les numéros qu'elle a fondus dans un autre : P14 est P11, P58 est P33.
Ils sont à part dans le catalogue (`numeros_retires`), et non parmi les manuscrits sans transcription. Les compter ferait parler
deux fois le même témoin.

==On ne lit pas soi-même un parchemin abîmé.== Essai du 1er janvier 2027 sur une page de 0261,
lue à l'aveugle puis comparée à Birmingham : une ligne sur sept à peu près juste, et des
erreurs qui ressemblaient à du vrai grec. On cherche d'abord une édition.

Le 1er janvier 2027 : 324 manuscrits, 97 548 versets ; 106 attendent encore une transcription. Chaque verset de plus de 25 lettres a
été confronté au même verset du SBLGNT et du texte byzantin ; une vingtaine seulement ne leur
ressemblent pas, et ce sont des variantes, des fragments trop courts ou un autre découpage.

**Libre, on la prend ; protégée, on fait la nôtre** — décision de l'auteur du même jour.
Le texte d'un scribe n'appartient à personne, mais la transcription d'un savant peut
être sous licence, surtout ce qu'il restitue. Quand elle l'est, on lit la photo et on
transcrit soi-même, sans recopier ses lettres entre crochets. Une clause non commerciale,
comme celle d'Abegg pour Qumrân, passe tant que l'app et le site sont gratuits : c'est le
cas de `arc-abegg/`.

## `pont-septante/` — un outil de travail, jamais un témoin

Décision de l'auteur du 9 septembre 2026 : **le pont n'est pas déclaré au
`MANIFEST.json`**, donc le lecteur ne le voit pas. Le manifeste est le seul
interrupteur — `sources.rs` n'émet que les clés qu'il y trouve, et un dossier
non déclaré ne produit rien.

**Ce que c'est.** Pour chaque morphème hébreu du Westminster Leningrad Codex,
le mot grec que la Septante lui oppose et son numéro de Strong. 319 783
appariements, 39 livres, ==69 % de couverture==. La donnée vient de MACULA
Hebrew (Biblica, CC BY 4.0).

**Ce que ce n'est pas — et ses auteurs le disent avant nous.** La documentation
de MACULA écrit : *« a tentative alignment to the Septuagint […] This data has
never been manually checked and is released as a starting point for further
work. »* Pris mot à mot, il se trompe — en *Daniel* 7 il apparie *chelem*, le
songe, à κεφαλή, la tête.

**C'est pourquoi on compte au lieu de lire.** Une erreur isolée est du bruit
dans un dénombrement, décisive dans une lecture. Quand 2 146 occurrences
d'*asah* sur 2 269 tombent sur ποιέω, aucune poignée d'appariements faux ne
fabrique ce chiffre. ==Faible au mot, fort à l'agrégat== — et l'ONT ne lui
demande que l'agrégat.

**Quatre limites à connaître avant de s'en servir :**

- ==un seul sens==. Il n'existe aucun identifiant de mot grec : on va de
  l'hébreu vers le grec, jamais l'inverse. Les *plus* de la Septante — ce
  qu'elle ajoute et que l'hébreu n'a pas — sont invisibles ;
- ==l'araméen est écarté==. L'appariement de *Daniel* 2:4-7:28 et d'*Ezra* 4-7
  est manifestement faux ; 7 529 morphèmes sont retirés plutôt que comptés de
  travers ;
- ==l'édition grecque n'est nommée nulle part==. Ni le dépôt ni sa
  documentation ne disent si le grec vient de Rahlfs ou de Göttingen. On ne le
  devine pas : le pont n'énonce que des **numéros de Strong**, qui sont de 1890
  et libres de droits ;
- ==la lettre augmentée est perdue une fois sur sept==. Le témoin distingue
  `2617 a` de `2617 b` — deux entrées lexicales —, le pont écrit souvent le
  numéro nu. La section ci-dessous mesure ce que ça coûte. ==Ne jamais se servir
  du champ `he` comme d'un numéro de Strong== : c'est une clé de jointure
  interne au pont, pas une identité lexicale.

### La lettre augmentée — mesurée, déclarée, et non réparée

Le §2.5 ter du `CLAUDE.md` pose la règle : *« Strong avait fondu des mots que
l'érudition a séparés depuis, et les éditions modernes les distinguent par une
lettre : `1254 a` n'est pas `1254 b`. C'est une distinction réelle, elle se
garde. »* ==Le pont ne la garde pas partout==, et il faut dire exactement où.

**Ce n'est pas un aplatissement systématique — c'est une inconstance**, et elle
vient de la donnée d'amont : MACULA écrit tantôt la lettre collée au numéro
(`0871a`, `1886a`), tantôt rien du tout. Relevé sur les 319 772 appariements :

    écrits AVEC la lettre                        124 260    38,9 %
    écrits nus                                   195 512    61,1 %
      dont le témoin augmente ce numéro-là        45 515    14,2 %   ← la lettre est perdue
        et le nu recouvre plusieurs lemmes         8 741     2,7 %   ← deux mots tombent l'un sur l'autre

==Seule la dernière ligne est un défaut de sens.== Les 45 515 disent qu'une
information a disparu ; les 8 741, répartis sur ==38 numéros==, disent qu'elle
manquait pour distinguer. Les plus lourds :

    4480    5 113    a·b    מִן  ·  מִקְוֶה  ·  מִיצִיאִים
    5892      973    a·b    עִיר  ·  עַיִר
    1419      443    a·b    גָּדוֹל  ·  גדל
    7760      404    a·b    שׂים  ·  יָשַׂם  ·  סמם
    7451      299    a·b·c  רַע  ·  רָעָה  ·  רָעַע

**Le cas qui a ouvert le dossier, et qui s'est révélé bénin.** `2617` —
**ḥesed** — a été trouvé par un écart d'une unité entre le pont et la base de
connaissances, 158 contre 159. Le pont écrit `2617` 158 fois et `2617a` une
fois, ==les deux sous le lemme חֶסֶד== ; le témoin écrit `2617 a` 245 fois et
`2617 b` — l'opprobre — deux fois. La perte de la lettre n'y fond donc rien :
le `2617 b` n'entre pas dans le pont. ==Le cas qui alerte n'est pas toujours le
cas qui coûte.==

**Deux chiffres ont été publiés avant celui-ci, et ils étaient faux.** J'avais
annoncé 104 mélanges réels et 108 059 appariements touchés, soit 33,8 %. Cette
mesure comptait ==les numéros que le pont lui-même écrit de plusieurs façons==,
sans demander si le témoin, lui, les distinguait — et elle embarquait les
proclitiques que MACULA invente pour les préfixes (`2050` le waw, `1886`
l'article, `3807` le lamed), sur lesquels le pont ne s'appuie jamais. ==Un
chiffre bien formé sur une question voisine de celle qu'on posait.==

**Pourquoi on ne réimporte pas.** Trois raisons, dans cet ordre :

- ==le défaut est en amont==. MACULA écrit le numéro nu ; un réimport ne
  fabriquerait pas la lettre qu'elle n'a pas écrite. Il faudrait la rétablir
  depuis le témoin, c'est-à-dire ==décider à la place de la source== ;
- ==le pont ne promet pas le mot==. Cette page déclare déjà *faible au mot,
  fort à l'agrégat*, et porte l'aveu de MACULA elle-même — *tentative
  alignment, never manually checked*. Un défaut de 2,7 % au mot ne change pas
  ce que l'agrégat sait faire ;
- ==un import refait est un import dont personne ne sait ce qu'il a changé==.
  Le défaut mesuré et écrit vaut mieux, et il est ici.

**Ce qu'il faut en faire, en pratique.** Pour compter les équivalences grecques
d'une racine, le pont suffit. Pour ==identifier un lemme==, passer par le témoin
(`sources/he-wlc/`), qui porte la lettre. Et toute fiche de `lexique/` qui
déclare sa `## Source` la tire du témoin, jamais du pont.

### L'interversion χ / ξ — et pourquoi les formes ne sont pas reprises du tout

Les formes grecques portent un défaut d'encodage systématique — `ἀρξῇ` pour
ἀρχῇ, `ξόρτου` pour χόρτου, `ψυξὴν` pour ψυχήν. Il est signalé chez MACULA
(issue #81), déclaré résolu, et ==il est toujours dans les données livrées==.

**La cause est établie, et elle disculpe l'outil.** La donnée d'origine de
Clear employait `c` = χ et `x` = ξ ; la conversion l'a lue comme du bêta-code
TLG, où `c` → ξ et `x` → χ. Une passe globale, un seul fichier, aucun mécanisme
par lequel une forme échapperait. ==L'échange est donc universel.==

**Un contrôle intermédiaire avait conclu l'inverse, et il faut dire pourquoi.**
Comparant chaque forme au lemme Strong de son entrée, il avait trouvé 55 formes
« déjà justes » — `ἔβρεχεν`, `ἐδέχατο`, `ἤρχατο` — et refusé la réparation à
cause d'elles.

==Ces 55 sont toutes des aoristes sigmatiques.== Le χ final du radical rencontre
le σ de l'aoriste et donne ξ : la forme juste est `ἐδέξατο`, et `ἐδέχατο`
==n'est pas un mot grec==. Le contrôle comparait la lettre de la forme à celle
de son ==lemme==, qui est un présent en χ — il concluait « cohérent » en
regardant un aoriste, qui doit être en ξ. *Un instrument qui rend une réponse
bien formée en mesurant autre chose que la question.*

### Ce qui a décidé : la provenance, pas la corruption

Le champ `greek` est déclaré production propre de Biblica, en CC BY 4.0,
==sans qu'aucune édition ne soit nommée== — ni dans le README, ni dans la
licence, ni dans les 29 pages de documentation, ni dans aucune issue.

Une comparaison mesurée le rapproche fortement du **CATSS** : sur *Bereshit* 1,
==370 formes sur 370== se retrouvent caractère pour caractère, accents et
esprits compris, contre 201 sur 370 pour un extrait sans rapport. Or la
déclaration d'utilisateur du CATSS est non commerciale et virale, et ce projet
l'a écartée pour cette raison.

**Les formes ne sont donc pas extraites.** Les numéros de Strong sont de 1890 et
libres de droits ; un dénombrement est un fait, non une reproduction. Le pont ne
perd aucune capacité — il compte sur les numéros, et le rapport affiche les
lemmes du dictionnaire de Strong. ==On retire ce dont on n'a pas besoin et dont
on ne sait pas d'où il vient.==

## L'attribution du pont

    MACULA Hebrew Linguistic Datasets, available at
    https://github.com/Clear-Bible/macula-hebrew/
    © 2022-2024 Biblica, Inc — CC BY 4.0

Les colonnes SDBH et MARBLE du même dépôt (`sdbh`, `lexdomain`, `coredomain`)
sont « used with permission » et ==non couvertes par le CC BY== — une issue
ouverte chez eux pose exactement cette question, sans réponse. **On ne les lit
pas**, et l'importateur ne les extrait pas.

Le dictionnaire qui rend les numéros grecs lisibles est le Strong de 1890,
domaine public, par la transcription de MorphGNT. Aucune définition n'en est
reprise — seulement le lemme.

## Refaire l'import

    ./scripts/importer-les-textes-sources.py --depots <dossier> --cloner
    ./scripts/importer-le-gueze-de-chanokh.py
    ./scripts/importer-le-latin-de-ḥazon-ezra.py
    ./scripts/importer-l-apparat-du-sblgnt.py
    ./scripts/importer-le-syriaque-de-l-ambrosianus.py
    ./scripts/importer-le-grec-de-l-apocalypse-de-moise.py
    ./scripts/eprouver-les-sources.py

Les trois premiers écrivent chacun leur part de `MANIFEST.json` **sans toucher à
celle de l'autre** — écrire le fichier en entier effacerait l'autre source sans
un mot, et un `sources/` amputé reste bien formé, donc invisible. Le troisième
refuse un `sources/` qui s'écarterait de ce qu'il déclare.

Le pont de la Septante se refait à part, et il demande le clone de MACULA :

    GIT_LFS_SKIP_SMUDGE=1 git clone --depth 1 https://github.com/Clear-Bible/macula-hebrew
    ./scripts/importer-le-pont-septante.py --macula <clone> --sortie sources/pont-septante
    ./scripts/etablir-le-pont-septante.py --strong <strongsgreek.xml> --sortie <rapport.md>

`GIT_LFS_SKIP_SMUDGE` évite les 84 Mo de la TSV, que l'import n'emploie pas :
il lit les XML `WLC/lowfat/`, qui sont des fichiers ordinaires.
