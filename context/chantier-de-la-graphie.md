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
ASCII.

## Ce que le chantier ne touche pas

L'écriture hébraïque, les témoins de `sources/`, `sessions/` et
`restranscriptions/` (les paroles de l'auteur), et les journaux, qui citent les
formes de leur temps.
