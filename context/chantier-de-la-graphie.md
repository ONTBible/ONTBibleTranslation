# Le chantier de la graphie — 16 décembre 2026

Décision de l'auteur, prise d'un seul tenant le 16 décembre 2026. Les règles
sont au §2.9 du `CLAUDE.md`, section « La réforme du 16 décembre 2026 ». Ce
fichier porte **le plan** : ce qui se fait, dans quel ordre, et qui le fait.

    ח het            ch  →  ḥ           Noach → Noaḥ, chesed → ḥesed
    ו vav consonne   v   →  w           David → Dawid, vayomer → wa-yoʾmer
    א ע              partout, muets compris          reshit → reʾshit
    préfixes         collés → trait d'union          hashamayim → ha-shamayim
    livres           suivent                          Bereshit → Be-reʾshit
    identifiants     suivent, EN ASCII                bereshit → be-reshit
    ב sans dagesh    v   →  v           inchangé : décidé `ḇ`, appliqué le matin,
                                         rendu à `v` l'après-midi (#227)
    Yeshua           ʿ final             Yeshua → Yeshuaʿ, le soir (#236)
    ת tav            t, jamais th         berith → berit, Ruth → Rut, le soir

**Trois couches, et chacune sa contrainte** (règle de l'auteur du 3 décembre,
confirmée le 16) :

    le TEXTE                       ḥ ʾ ʿ            Ḥazon ʾAvraham, ḥesed
    le NOM d'une fiche             ḥ ʾ ʿ            ḥesed.md — c'est une clé
    dossiers, fichiers, adresses,  h, w, trait      hazon-avraham, be-reshit
    identifiants, clés S3 et Dynamo  d'union, sans ʾ ʿ

**La prose du site suit aussi** : décision de l'auteur du 16 décembre, « Oui,
partout ». Le texte affiché sur `ontbible.com` prend la nouvelle graphie, pas
seulement ses liens.

## Ce qui existe déjà, et sur quoi l'étape 2 se bâtit

La conversion du het a été lancée le 3 décembre et s'est arrêtée. Elle a laissé :

- **#146** — la liste blanche du het : 2 905 occurrences de `ch` hébreu contre
  2 662 de `ch` français (« chose », « chapitre »), six classes, sept fautes
  préexistantes, 157 formes résiduelles à lire. Matériau, non convention ;
- **#148** — deux tranches faites : les sept fautes (14 occurrences), puis la
  famille *ḥuqqah* (343 occurrences, `lexique/chuqqah.md` → `ḥuqqah.md`), avec
  `dist/` vérifié neutre en atteignabilité.

L'étape 2 **reprend ces deux PR** au lieu de refaire leur travail, et les
étend au vav, aux demi-anneaux et aux préfixes.

## Les cinq étapes, dans l'ordre

Chacune a sa pull request, mesurée avec le vrai pipeline (`app-store`, la
branche que la CI compile) avant et après.

| | étape | qui | état |
|---|---|---|---|
| 1 | **écrire les règles** — §2.9, §2.12, et ce plan | vault | #195 |
| 2 | **reprendre la graphie du vault** — corps, gloses, fiches, §2.5, §3 | vault, puis le site | à faire |
| 3 | **l'atelier** — `[[…]]` sur chaque nom, `**…**` sur chaque intraduisible, dans les textes du dépôt privé | vault | à faire |
| 4 | **les fiches de Shem manquantes** — environ 200, dans `lexique/` du vault public | vault, par lots | à faire |
| 5 | **renommer les identifiants** — en ASCII, avec migration | backend, clients, puis vault | à faire |

## Étape 2 — ce qu'elle exige, et ce qu'elle n'a pas le droit de faire

**Aucune forme devinée.** Un `v` peut être un bet ou un vav ; un `ch` est
presque toujours un het, mais pas dans les mots français. La conversion
s'aligne donc sur l'hébreu :

- **les niveaux 3** portent leur hébreu à côté : chaque lettre latine est
  confrontée à la lettre qu'elle rend. Les préfixes se lisent dans la
  morphologie du témoin (OSHB : `c/`, `b/`, `l/`, `k/`, `m/`, `d/`) ; un mot que
  le témoin ne porte pas n'est pas segmenté au jugé, il est relu ;
- **les termes en gras, les liens de Shem et les translittérations nues des
  gloses** n'ont pas d'hébreu à côté. Ils se convertissent par une table bâtie
  sur ce que le vault déclare (la puce du §2.5, la Source des fiches, les
  niveaux 3 déjà alignés, la liste blanche de #146), et **ce que la table ne
  couvre pas est relu, non converti** ;
- **les 242 demi-anneaux manquants** relevés le 16 décembre (61 ayin, 181 alef)
  entrent dans la même passe.

**Elle est atomique.** Une forme déclarée au §2.5 et la même forme dans le corps
changent dans le même commit, sinon le pipeline voit des mots d'or sans fiche.

**Elle ne renomme aucun dossier ni aucun identifiant de livre** : c'est
l'étape 5. Le dossier `brouillons/chuqqot/` attend aussi : le pipeline le
trouve par `pub const CHUQQOT: &str = "chuqqot"` (relevé par #148).

**Elle produit sa table de renommage**, la forme demandée par le site :

    {"schema": 1, "lexicon": [{"from": "chesed", "to": "ḥesed"}, …]}

Une liste et non un objet, parce qu'une clé en double dans un objet JSON passe
en silence. `schema` pour qu'un lecteur refuse une forme inconnue. La clé
`books` s'y ajoutera à l'étape 5 : un seul fichier, deux tables. Le pipeline la
recopie en `dist/renames.json` ; elle est publiée sous `/corpus/` pour les
clients externes (Pinkha). L'emplacement exact se décide avec iOS et le site.

**Les deux conditions du site, vérifiées avant de la remettre** : chaque `to`
est un lemme vivant du glossaire produit (une 301 vers une 404 est pire qu'une
404), et aucun `from` n'est lui-même un lemme vivant.

## Après la conversion, dans la même branche : les guillemets des citations

Décision de l'auteur du 16 décembre 2026 : ==toute citation porte ses « »==, le
retrait seul ne suffit pas. Toute citation s'écrit en italique dans ses
guillemets, « *traduction* » (l'hébreu, s'il est donné, hors des guillemets ;
ce qui était en italique repasse en romain) ; une citation dans une citation prend
“ ” ; l'espace intérieure est insécable. Une mise en avant qui ne cite
personne — la question d'un livre, une phrase qu'une fiche met en relief —
garde son retrait, sans guillemets (décision du même jour).

Relevé du 16 décembre : ==20 versets cités sans guillemets== dans le vault. Ils
se traitent ==après== l'application de la conversion, parce que l'outil refuse
d'appliquer sur une ligne qui a changé depuis son essai. La règle s'écrit alors
au §2 du `CLAUDE.md`.

## La majuscule d'un intraduisible — après la conversion

Décisions de l'auteur du 16 décembre 2026, en trois temps : *« je ne le veux en
majuscule quand on parle du ruah de Elohim »* ; pour nefesh et neshamah,
« même logique » ; puis, pour Shem, Kaḇod, Daḇar et Ḥokhmah, « pareil pour
tout ». La règle générale :

> ==Un intraduisible s'écrit en minuscule, sauf quand il désigne celui
> d'ʾElohim.==

- **Celui d'ʾElohim prend la majuscule** : sa **Ruaḥ** (Gn 1:2), **Ruaḥ
  ha-Qodesh**, « ma **Ruaḥ** » dans la bouche de **YHWH** (Gn 6:3), son **Shem**,
  sa **Kaḇod**, son **Daḇar**, sa **Ḥokhmah** (Mishlei 8), et de même sa
  **Ḥesed**, sa **Berith**, son **Lev** (Gn 6:6)…
- **Les noms divins gardent la leur** (YHWH, ʾEl, ʾEl ʿElyon…). **ʾElohim**
  prend la majuscule quand il désigne Dieu, et les *ʾelohim* (« dieux ») restent
  en minuscule.
- **Un lieu qui fonctionne comme un nom** la garde : **Sheʾol**, « parce que
  c'est un lieu, comme un pays ». De même **Moreh** dans le nom du chêne de
  Gn 12:6.
- **Tout le reste passe en minuscule**, catégories d'êtres comprises : *nefilim*,
  *keruḇim*, *refaim* (« aucune raison d'être en majuscules »), *kohen*,
  *tahor*, *ʿolah*, *ʾishah*, *ʾish*, le *shem* d'un homme, la *kaḇod* du sol.
- Restent à part, comme noms propres : **ʾAdam** (décision du 12 septembre), et
  **Nistarot** quand il nomme le quatrième mode de la Kenesset.

Les règles du §2.5 qui disaient le contraire sont remplacées : la majuscule
« des intraduisibles majeurs » (Ruach, Nefesh, Neshamah), la majuscule de
**Shem** après les déterminants, et celle de **Nefilim** « d'une catégorie
d'êtres ».

Elle se fait ==emploi par emploi, à la lecture==, après la conversion qui touche
les mêmes lignes : seul le contexte dit si la *ruaḥ* est le vent ou celle
d'ʾElohim. Le français force ici un choix que l'hébreu ne fait pas, une lettre
capitale ; le §4.11 s'applique donc aux cas ambigus (Gn 8:1) — la fermeture qui
coûte le moins, et une glose qui dit que le français a été forcé. Les cas
ambigus sont soumis à l'auteur.

## L'audit des deux couches — 16 décembre 2026, à écrire au §2.10

Sur demande de l'auteur, les 220 Shemot et les 161 intraduisibles ont été relus
pour trouver ceux qui étaient rangés dans la mauvaise couche.

- **Trois Shemot étaient des intraduisibles**, et passent en or : *keruḇ* /
  *keruḇim* (une catégorie d'êtres, non un nom), *Moreh* (le chêne de
  Gn 12:6 porte le mot dans son nom ; « le chêne de **Moreh** »), *Refaim*
  (une catégorie d'êtres, de la famille des **Nefilim**). Décisions de l'auteur.
- **Goyyim reste un Shem** : en Gn 14:1, le mot sert de nom propre, opaque.
- **Aucun intraduisible ne passe en Shem.** Les noms divins (YHWH, ʾEl, ʾEl
  ʿElyon, ʾEl Roʾi, ʾEl Shaddai, et leurs composés) restent en or : ils révèlent
  ce qu'ils nomment, et le §2.8 (UC0) le veut ainsi. *Sheʾol* reste un
  intraduisible : un domaine du cosmos, comme *shamayim* et *ʾeretz*, même s'il
  ne prend jamais l'article. Décisions de l'auteur.
- *Tsevoim* et *Tsevoyim* étaient deux fiches pour une même ville : fusionnées.

Le critère, à écrire au §2.10 pour que la question ne se repose pas : ==un Shem
nomme quelqu'un ou un lieu ; un intraduisible dit ce qu'est une chose==. Une
catégorie d'êtres est donc un intraduisible, même au pluriel et même avec une
majuscule.

## La prononciation du ḇ et du w — question posée à l'auteur

Relevé d'ANA du 16 décembre 2026, sur Khan, *The Tiberian Pronunciation
Tradition of Biblical Hebrew* I (OBP 2020, CC BY 4.0) : §I.1.2, p. 150-154 ;
§I.1.6, p. 171-190 ; et Gesenius §6n.

- En tibérien (la tradition qui a posé les points que l'ONT translittère), le
  bet sans dagesh est un **[v] labio-dental** (Khan, p. 150 et 153). Le vav
  consonne est **le même [v]** dans la tradition palestinienne, d'après
  al-Fāsī (Khan, p. 152-153). Le *Hidāyat al-Qāriʾ* ne le dit que du vav en
  fin de mot. Notices KB-0074 et KB-0075 (PR #203 d'ANA).
- Avant les massorètes, le vav se disait [w] (grec ου, latin *u*) ; le bet,
  [b]. **Aucune source lue ne donne [β]** pour le bet spirant.
- **À corriger d'un seul tenant, après la réponse de l'auteur** :
  - `CLAUDE.md` l.1783-1791 et l.2749-2751 : « [β] est la reconstruction de
    l'hébreu ancien », « le bilabial est la valeur ancienne ». Écrit dans #195,
    sans source ;
  - l.2682 : « Ne jamais le dire `v` » pour le vav ;
  - 50 fiches au gabarit « entre les deux lèvres » ;
  - `ʿanaw.md`, `toḇ-wa-raʿ.md` (« jamais un *v* ») et `YHWH.md` (« ce *v*
    tardif… vingt-cinq siècles »).
  `daḇaq.md` (« comme dans vase ») porte déjà la valeur tibérienne.
- La graphie garde `ḇ` et `w` séparés, quelle que soit la réponse : deux
  lettres, même pour un seul son. C'est le principe du he final au §2.9.

## Les paragraphes de lecture — après les majuscules

**Où en est le chantier, au 17 décembre 2026 : fait partout où l'on lit.**

| quoi | comment | où |
|---|---|---|
| les versets de *Bereshit*, *Toledot*, *Sefar Gibbaraya*, *Ḥazon Avraham* | les blancs du scribe, puis des coupures de sens ; 41 unités, 446 lignes vides retirées | #245 |
| la prose des fiches, des ḥuqqot et des feuilles d'introduction | deux paragraphes qui suivent la même idée sont réunis, 2 à 5 phrases et 120 mots au plus ; 1 335 réunions, seuls les blancs changent | #253, et le privé |
| le corps des fiches | un titre `## Ce que le mot dit` là où il suivait la prononciation sans titre ; 111 fiches | #253 |
| les textes de l'atelier | regroupés dans le dépôt privé, selon les paragraphes de leur source d'origine | privé |
| un paragraphe sans numéro après un verset | il est la suite du verset (app #766) | #255, §2.3 |

L'auteur : « lance sans me demander, avance sans que je ne vérifie, je verrai
dans l'app ». **Ce qui reste** : sa relecture dans l'app ; les sections
« L'énoncé » des ḥuqqot et les feuilles d'introduction écrites en points,
laissées telles quelles et à trancher par lui ; le style des titres des
introductions, qui ne distingue pas encore `##` de `###` dans les apps
(chantier d'iOS, puis d'Android).

Demande de l'auteur à la session iOS : la lecture n'a pas de paragraphes, *« c'est
un peu indigeste »*. La liseuse fond tous les versets d'une section en un bloc,
parce que le vault met presque toujours une ligne vide entre deux versets.

Décision de l'auteur du 16 décembre 2026, au sélecteur : ==les blancs du scribe,
plus des paragraphes de sens==.

- **Kenesset** : on coupe toujours là où le scribe a laissé un blanc, *petuḥah*
  ou *setumah*. C'est la même raison qui fait d'une unité ONT une **parashah**
  (§2.3). À l'intérieur des blocs trop longs, le vault propose des paragraphes
  de sens, que l'auteur valide.
- **Livres sans témoin hébreu** : seulement des paragraphes de sens.
- **La marque** : un paragraphe Markdown, donc une ligne vide entre deux
  paragraphes, et les versets d'un même paragraphe dans le même bloc. Rien de
  neuf à lire pour le pipeline, qui en fait déjà un seul `Block::Verses`.
- **Pourquoi pas les blancs seuls** : mesuré sur `morphhb/wlc/Gen.xml`, il y a
  92 blancs dans Genèse (42 pe, 50 samekh). Sur Gn 1-19, ils donnent 51
  paragraphes, la plupart de 2 à 5 versets, mais sept de plus de 20, dont un
  de 71.

Ordre de travail :
1. `scripts/importer-les-textes-sources.py` garde les `<seg type="x-pe">` et
   `x-samekh` qu'il jette aujourd'hui (un champ par verset) ;
2. le regroupement de *Bereshit* ;
3. la règle s'écrit au §2.3 de `CLAUDE.md`.

La liseuse (iOS) rend un bloc par paragraphe. Une unité qui n'a que des blocs
d'un seul verset garde la fusion actuelle, si bien que rien ne se dégrade
pendant la transition.

## Les ḥuqqot sortent du public — juste après la graphie

Décision de l'auteur du 16 décembre 2026 : *« je veux que le dossier chuqqot
bientôt huqqot soit au même niveau que corpus, et que donc il y ait dedans
in-writing, brouillons et locked. Comme pour le corpus, ce qui est en
in-writing est accessible à ceux qui ont l'entitlement atelier. Et pour
l'instant toutes les huqqot sont en atelier. »* Moment choisi au sélecteur :
==juste après la fusion de la graphie== (#197).

    huqqot/                      à la racine, à côté de corpus/
      in-writing/                privé seulement : droit atelier — les 10 ḥuqqot
      brouillons/                public, vide pour l'instant
      locked/                    public, vide pour l'instant

- **Le vault public** perd `brouillons/chuqqot/` et gagne `huqqot/brouillons/`
  et `huqqot/locked/` vides. Ses textes qui nomment l'ancien chemin suivent :
  le §12 et le §2.11 de `CLAUDE.md`, les scripts et la KB.
- **Le privé** reçoit les dix fichiers dans `huqqot/in-writing/`, ==dans le
  commit de la descente== (`git mv`, sha256 avant et après — `PRIVE.md`),
  sinon la descente les supprime. Pousser vers `lambda-atelier` reste soumis à
  l'accord de l'auteur.
- **Le pipeline** (iOS) lit aujourd'hui `{arbre}/chuqqot/` et ne publie que le
  verrouillé (règle du 9 septembre, inchangée). Il doit apprendre `huqqot/`,
  et servir `huqqot/in-writing/` à l'atelier. Tant qu'il ne l'a pas appris,
  rien ne régresse : aucun lecteur ne voit les ḥuqqot aujourd'hui, l'atelier
  compris.
- **Le site** n'a rien à suivre : aucun de ses fichiers ne lit ce dossier. Le `/chuqqot` de son `scripts/verifier-composition.py` est l'adresse de sa page. Je l'avais d'abord cru sur la foi d'un `grep`, sans lire la ligne.
- **L'histoire git garde ce qui a été public.** Les dix textes y restent
  lisibles aux commits passés : seule une réécriture de l'historique les
  effacerait, et elle n'est pas demandée.

## Le déménagement vers `corpus/` — après la graphie, à la prochaine promotion

La branche `pro-ranger-le-corpus` (10 décembre) range `locked/`, `brouillons/`
et `in-writing/` sous un seul dossier `corpus/`, à la demande de l'auteur : une
recherche dans le texte ne doit plus ramasser les outils, les sources et les
notes.

**Sa condition n'est pas remplie au 16 décembre** : le pipeline qui lit
`corpus/` (`pub const CORPUS`) est sur `dev` et `device`, pas sur `app-store`,
contre lequel la CI du vault se vérifie. Décision de l'auteur du 16 décembre :
==après la graphie, à la prochaine promotion de l'app jusqu'à `app-store`==, qui
reste la sienne. Après la graphie, parce que le déménagement déplace tous les
fichiers que la conversion modifie.

Le jour venu : remettre la branche sur `lambda-corpus` (13 commits de retard au
16 décembre, et toute la graphie en plus), refaire le `git mv` plutôt que de
fusionner 200 renommages sur des fichiers convertis, et faire le déménagement
du privé dans le commit de la descente (`git mv` des dossiers privés, sha256
avant et après — mémoire `project_depot_prive`).

Remis par l'assistante Vault le 16 décembre (branche à la tête **27aab2f**,
issue **#164**, à fermer par « Closes #164 »). Ce qu'il faut reprendre de
32d1e64, hors renommages : `propager.yml` (`paths: corpus/**`) ; le contrôle
d'`eprouver.yml` qui résout `CORPUS` (il passe contre le `config.rs` de
`beta-test` et rougit contre celui d'`app-store`, en nommant `locked` et
`brouillons` — la CI gardera l'ordre seule) ; cinq scripts
(`decisions.py:350-351`, `eprouver-les-citations.py:294-295`,
`marquer-les-noms-propres.py:47`, `porter-les-shemot.py:160`,
`verifier-le-balisage.py:24`) ; `kb-prototype/consulter.py` et
`knowledge/consulter.py` avec leurs tests ; `README.md` ; et les chemins du §12
de `CLAUDE.md`.

## Ce que l'étape 2 change chez les voisins

- **Le site se redéploie à chaque fusion dans le vault**, et une épreuve exige
  que les 22 lemmes cités par sa prose (`<Term lemma=…>`) aient leur fiche. Ordre
  convenu : le vault envoie la table depuis sa branche, le site prépare sa PR
  (redirections et prose), puis **les deux fusionnent l'un après l'autre**, le
  vault d'abord.
- **Les liseuses** : aucun état de lecteur n'est indexé par lemme. Les clés du
  lexique changent sans rien casser chez elles.

## Étape 5 — la migration

Les identifiants de livres et de chapitres entrent dans `chapterId`, donc dans
les surlignages, les positions de lecture, les onglets récents et `/sync`.

**L'ordre : le backend, puis les clients, puis le vault.**

- **Le backend** (tenu par iOS) **traduit à l'entrée**, en lecture et en
  écriture, parce que les versions installées enverront `bereshit-18` pendant
  des mois ; et il migre une fois ce qu'il stocke. Ses clés DynamoDB
  `HL#{chapter_id}#{verse:05}` demandent de supprimer puis réécrire chaque
  élément : un UPDATE ne suffit pas. Il est déployé et éprouvé avant tout le
  reste.
- **Le corpus arrive par voie OTA.** Une app non mise à jour qui recevrait de
  nouveaux `chapterId` rendrait ses surlignages locaux orphelins. Le champ
  `contrat` du manifeste passe donc de **4 à 5** : seules les versions qui
  portent la table acceptent le nouveau corpus. À valider avec le site, qui
  tient `corpus-publie.py`.
- **Les clients** remappent leurs fichiers locaux avec la même table : iOS
  (`lecteur.json`, `onglets.json`), Android (`lecteur.json`, `recents.json`),
  le site.
- **Pinkha**, quatrième client de `/corpus/`, stocke des références
  `{livre}/{unité}?v=` : il consomme la même table.
- **Le vault fusionne en dernier**, quand les quatre sont prêts.

La table : la clé `books` du même fichier, ancien identifiant → nouveau, en
ASCII — **et les unités avec eux**. Relevé par la manageuse : un identifiant
d'unité porte le nom de son livre (`chapters[].id` vaut `bereshit-1`, qui
deviendra `be-reshit-1`), et il entre dans les adresses (`/fr/lire/{livre}/{unité}`),
dans `chapterId`, donc dans les surlignages, et dans les références que Pinkha
stocke (`bereshit/bereshit-1?v=…`). Renommer un livre sans ses unités
laisserait toutes ces références orphelines.

Forme convenue avec le site, dans le même fichier que le lexique :

    {"schema": 1,
     "lexicon": [{"from", "to"}, …],
     "books":   [{"from": "bereshit",   "to": "be-reshit"}, …],
     "units":   [{"from": "bereshit-1", "to": "be-reshit-1"}, …]}

- **une liste plate d'unités** : un client qui ne tient qu'un `chapterId`
  (un surlignage, une référence de Pinkha) le traduit en une recherche, sans
  connaître son livre ;
- **une table écrite, jamais déduite** par remplacement de préfixe : le motif
  tient aujourd'hui (46 unités sur 46 commencent par l'id de leur livre),
  mais une unité qui ne le suivrait pas serait mal traduite en silence ;
- **ses conditions** : chaque `to` existe dans ce que le pipeline produit,
  aucun `from` n'y est vivant, aucun doublon, et ==chaque unité d'un livre
  renommé figure dans `units`== — sinon un surlignage sur elle devient
  orphelin.

## Ce que le chantier ne touche pas

L'écriture hébraïque, les témoins de `sources/`, `sessions/` et
`restranscriptions/` (les paroles de l'auteur), et les journaux, qui citent les
formes de leur temps.
