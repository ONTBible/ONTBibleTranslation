# 12. FONDATIONS DE RÉFÉRENCE

*Passage engendré — ne pas éditer. Source : `CLAUDE.md`, section « 12. FONDATIONS DE RÉFÉRENCE », partie 1. Empreinte de la section : `2b892cb6ffdaa6ec`. Régénérer : `python3 knowledge/decouper.py`.*

Les Fondations verrouillées sont la référence stylistique et terminologique absolue de l'ONT. Consulter ces fichiers pour vérifier la cohérence de toute nouvelle traduction.

**Deux états, deux dossiers — le flux de validation.** Un texte vit d'abord dans
`corpus/drafts/` tant qu'il porte la mention « à valider » (rédigé, en attente de la
relecture de l'auteur — voir §7). `corpus/drafts/` **miroite exactement**
l'arborescence de `corpus/locked/` (même chemin *Kenesset → mode → livre*), afin qu'une
validation soit un simple déplacement vers le chemin identique. Quand l'auteur
valide, le fichier **passe de `corpus/drafts/` au chemin identique dans `corpus/locked/`**,
et son pied passe de « à valider » à « Version X — verrouillée ». Seuls les
fichiers de `corpus/locked/` font **référence** au sens du §12 : c'est sur eux qu'on
aligne une traduction nouvelle.

**Les textes vivent sous `corpus/` depuis le 30 décembre 2026**, décisions de
l'auteur du 10 et du 24 décembre : une recherche dans le texte ne ramasse plus les
outils ni les sources, et un dossier qui n'est pas en hébreu porte un nom anglais.
`brouillons` s'appelle donc `drafts`. Les ḥuqqot suivent le même rangement, dans
leur propre dossier, à côté :

    corpus/in-writing/    l'atelier — ici, le squelette des livres
    corpus/drafts/        rédigé, à valider — publié, marqué « brouillon »
    corpus/locked/        verrouillé — la référence
    huqqot/{in-writing,drafts,locked}/

**Mais `drafts/` voyage, et ce document a longtemps dit le contraire.**
Corrigé le 9 septembre 2026, après que l'auteur eut remarqué que ==ses parashiot
en brouillon paraissaient dans l'app==. Vérification faite dans le code plutôt
que dans cette page :

    pipeline/src/config.rs
    pub const TREES: [(&str, &str); 2] = [("locked", "locked"), ("brouillon", "brouillons")];   (le 9 septembre)

Le pipeline lit ==les deux arbres== et les émet tous deux, en marquant chaque
unité d'un drapeau `locked`. `dist/books/bereshit.json` contient bien *Bereshit*
1, 2, 7, 13, 14 et 19, qui sont tous en brouillon.

==La validation n'est donc pas une barrière de publication.== C'est une
==déclaration d'état== : elle dit que l'auteur a relu, et elle fait de l'unité
une référence pour les suivantes. Ce qui voyage voyage dès qu'il est écrit.
