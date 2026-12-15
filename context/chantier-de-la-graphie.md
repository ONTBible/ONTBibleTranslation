# Le chantier de la graphie — 16 décembre 2026

Décision de l'auteur, prise d'un seul tenant le 16 décembre 2026. Les règles
sont au §2.9 du `CLAUDE.md`, section « La réforme du 16 décembre 2026 ». Ce
fichier porte **le plan** : ce qui se fait, dans quel ordre, et qui le fait.

    ח het            ch  →  ḥ           Noach → Noaḥ, chesed → ḥesed
    ו vav consonne   v   →  w           David → Dawid, vayomer → wa-yomer
    א ע              partout, muets compris          reshit → reʾshit
    préfixes         collés → trait d'union          hashamayim → ha-shamayim
    livres           suivent, identifiants compris   Bereshit → Be-reʾshit

## Les cinq étapes, dans l'ordre

Chacune a sa pull request, mesurée avec le vrai pipeline (`app-store`, la
branche que la CI compile) avant et après.

| | étape | qui | état |
|---|---|---|---|
| 1 | **écrire les règles** — §2.9, §2.12, et ce plan | vault | en cours |
| 2 | **reprendre la graphie du vault** — corps, gloses, fiches, §2.5, §3 | vault | à faire |
| 3 | **l'atelier** — `[[…]]` sur chaque nom, `**…**` sur chaque intraduisible, dans les textes du dépôt privé | vault | à faire |
| 4 | **les fiches de Shem manquantes** — environ 200, dans `lexique/` du vault public | vault, par lots | à faire |
| 5 | **renommer les identifiants** — dossiers, fichiers, livres, adresses, avec migration | toutes les sessions | à faire |

## Étape 2 — ce qu'elle exige, et ce qu'elle n'a pas le droit de faire

**Aucune forme devinée.** Un `v` peut être un bet ou un vav, un `ch` est
presque toujours un het mais pas dans les mots français. La conversion
s'aligne donc sur l'hébreu :

- **les niveaux 3** portent leur hébreu à côté : chaque lettre latine est
  confrontée à la lettre qu'elle rend ;
- **les termes en gras, les liens de Shem et les translittérations nues des
  gloses** n'ont pas d'hébreu à côté. Ils se convertissent par une table
  bâtie sur ce que le vault déclare — la puce du §2.5, la Source des fiches,
  les niveaux 3 déjà alignés — et **ce que la table ne couvre pas est relu,
  non converti** ;
- **les 242 demi-anneaux manquants** relevés le 16 décembre (61 ayin, 181 alef)
  entrent dans la même passe.

**Elle est atomique.** Une forme déclarée au §2.5 et la même forme dans le corps
changent dans le même commit, sinon le pipeline voit des mots d'or sans fiche.

**Elle produit sa table de renommage.** Chaque clé de lexique qui change est
écrite dans un fichier engendré, `context/renommages-de-la-graphie.json`
(ancienne clé → nouvelle). C'est lui que le site lira pour ses redirections :
l'ancienne clé **ne se déduit plus** de la nouvelle — on ne peut pas savoir
après coup quels alefs muets étaient absents.

**Elle ne renomme aucun dossier ni aucun identifiant de livre** : c'est
l'étape 5, parce que c'est elle qui coûte la migration.

## Ce que l'étape 2 change chez les voisins

- **Le site se redéploie à chaque fusion dans le vault.** Les clés du lexique
  changent (`chesed` → `ḥesed`), donc ses adresses. **Les redirections doivent
  être prêtes avant la fusion de l'étape 2**, lues dans la table de renommage.
- **Les liseuses** : aucun état de lecteur n'est indexé par lemme (surlignages
  et positions sont à `chapterId#verse`). Les clés du lexique changent sans
  rien casser chez elles.

## Étape 5 — la migration

Les identifiants de livres et de chapitres entrent dans `chapterId`, donc dans
les surlignages et les positions de lecture, sur iOS, Android, le site et le
backend (`/sync`). Les renommer sans migration efface ce que les lecteurs ont
marqué. L'étape se prépare avec les sessions qui tiennent ces données :

- une table engendrée, `context/renommages-des-identifiants.json`, ancien → nouveau ;
- chaque plateforme migre ses états locaux à la lecture de la table ;
- le backend migre les données synchronisées ;
- les adresses publiques du site redirigent (301) ;
- rien n'est fusionné côté vault avant que les quatre soient prêts.

## Ce que le chantier ne touche pas

L'écriture hébraïque, les témoins de `sources/`, `sessions/` et
`restranscriptions/` (les paroles de l'auteur), et les journaux, qui citent les
formes de leur temps.
