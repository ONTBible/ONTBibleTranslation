# 12. FONDATIONS DE RÉFÉRENCE

*Passage engendré — ne pas éditer. Source : `CLAUDE.md`, section « 12. FONDATIONS DE RÉFÉRENCE », partie 1. Empreinte de la section : `d50b077dcb42539e`. Régénérer : `python3 knowledge/decouper.py`.*

Les Fondations verrouillées sont la référence stylistique et terminologique absolue de l'ONT. Consulter ces fichiers pour vérifier la cohérence de toute nouvelle traduction.

**Deux états, deux dossiers — le flux de validation.** Un texte vit d'abord dans
`brouillons/` tant qu'il porte la mention « à valider » (rédigé, en attente de la
relecture de l'auteur — voir §7). `brouillons/` **miroite exactement**
l'arborescence de `locked/` (même chemin *Kenesset → mode → livre*), afin qu'une
validation soit un simple déplacement vers le chemin identique. Quand l'auteur
valide, le fichier **passe de `brouillons/` au chemin identique dans `locked/`**,
et son pied passe de « à valider » à « Version X — verrouillée ». Seuls les
fichiers de `locked/` font **référence** au sens du §12 : c'est sur eux qu'on
aligne une traduction nouvelle.

**Les notes de fin quittent le texte à la sortie de l'atelier — décision de
l'auteur du 30 décembre 2026.** Les notes de fin (« Décisions terminologiques »,
« Notes de la ḥuqqāh ») servent à écrire. Un texte les garde tant qu'il est à
l'atelier (`in-writing/`), et les perd quand il passe en draft ou en locked.

- ==Une copie complète est gardée d'abord==, notes comprises, dans `archive/` du
  dépôt privé : `<id>/<date>-<état>.md`. Une note d'atelier peut nommer ce qui
  n'est pas public.
- ==Ce qui relie le texte au corpus reste== : « Ce que la ḥuqqāh engage dans le
  corpus », « Ancrages », « Parallèles bibliques », et la ligne d'état.
- `scripts/end_notes.py --strip … --archive …` fait le geste, et la CI lance le
  contrôle.

**Mais `brouillons/` voyage, et ce document a longtemps dit le contraire.**
Corrigé le 9 septembre 2026, après que l'auteur eut remarqué que ==ses parashiot
en brouillon paraissaient dans l'app==. Vérification faite dans le code plutôt
que dans cette page :

    pipeline/src/config.rs
    pub const TREES: [(&str, &str); 2] = [("locked", "locked"), ("brouillon", "brouillons")];

Le pipeline lit ==les deux arbres== et les émet tous deux, en marquant chaque
unité d'un drapeau `locked`. `dist/books/bereshit.json` contient bien *Bereshit*
1, 2, 7, 13, 14 et 19, qui sont tous en brouillon.

==La validation n'est donc pas une barrière de publication.== C'est une
==déclaration d'état== : elle dit que l'auteur a relu, et elle fait de l'unité
une référence pour les suivantes. Ce qui voyage voyage dès qu'il est écrit.
