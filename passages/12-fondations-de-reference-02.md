# 12. FONDATIONS DE RÉFÉRENCE

*Passage engendré — ne pas éditer. Source : `CLAUDE.md`, section « 12. FONDATIONS DE RÉFÉRENCE », partie 2. Empreinte de la section : `2b892cb6ffdaa6ec`. Régénérer : `python3 knowledge/decouper.py`.*

**Ce qui ne voyage pas** : `context/`, `sessions/`, `scripts/` — et tout ce qui
n'entre dans aucun livre. C'est le cas des **ḥuqqot** au 9 septembre 2026 :
elles vivaient dans `brouillons/chuqqot/`, mais ==le pipeline organise par livre==
et elles n'en sont pas un. `dist/books/` n'en porte aucune, et le seul écho du
mot au manifeste est `stats/unusedEntries: ḥuqqah`. ==Leur chemin d'émission
reste à écrire==, et c'est ce que la décision du 9 septembre demande à
`ONTBibleApp`.

**Les ḥuqqot ont leur propre arbre depuis le 16 décembre 2026**, décision de
l'auteur : *« je veux que le dossier chuqqot bientôt huqqot soit au même niveau
que corpus, et que donc il y ait dedans in-writing, brouillons et locked. Comme
pour le corpus, ce qui est en in-writing est accessible à ceux qui ont
l'entitlement atelier. Et pour l'instant toutes les huqqot sont en atelier. »*

    huqqot/in-writing/    l'atelier — dans le dépôt privé seulement
    huqqot/drafts/        public
    huqqot/locked/        public — seul le verrouillé est publié (9 septembre)

Le dossier `brouillons/chuqqot/` a donc quitté le vault public : ses textes sont
dans `huqqot/in-writing/` du dépôt privé. Le nom de dossier est en ASCII, comme
tout identifiant. Le pipeline apprend `huqqot/` (session iOS) ; d'ici là, il
lit l'ancien chemin et n'y trouve rien, ce qui ne retire rien à aucun lecteur,
puisqu'aucune ḥuqqah n'est verrouillée. ==L'historique git garde ce qui a été
public== : seule une réécriture l'effacerait, et elle n'est pas demandée.

**Chapitres actuellement en `corpus/drafts/`** (non encore verrouillés — pour ceux-ci, lire `corpus/drafts/…` et non `corpus/locked/…`, malgré les chemins de la liste ci-dessous) : *Bereshit* 1, 2, 7, 13, 14 (en révision ; *Bereshit* 2 et 7 attendent le traitement §7 de la *Neshamah*) et *Bereshit* 19 (à valider).
