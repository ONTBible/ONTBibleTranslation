# 12. FONDATIONS DE RÉFÉRENCE

*Passage engendré — ne pas éditer. Source : `CLAUDE.md`, section « 12. FONDATIONS DE RÉFÉRENCE », partie 2. Empreinte de la section : `6ca2f87e9be6270d`. Régénérer : `python3 knowledge/decouper.py`.*

pipeline/src/config.rs
    pub const TREES: [(&str, &str); 2] = [("locked", "locked"), ("brouillon", "brouillons")];   (le 9 septembre)

Le pipeline lit ==les deux arbres== et les émet tous deux, en marquant chaque
unité d'un drapeau `locked`. `dist/books/bereshit.json` contient bien *Bereshit*
1, 2, 7, 13, 14 et 19, qui sont tous en brouillon.

==La validation n'est donc pas une barrière de publication.== C'est une
==déclaration d'état== : elle dit que l'auteur a relu, et elle fait de l'unité
une référence pour les suivantes. Ce qui voyage voyage dès qu'il est écrit.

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
