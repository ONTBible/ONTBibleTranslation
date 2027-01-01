# `grc-manuscripts/` — les manuscrits grecs, recopiés lettre à lettre

*Passage engendré — ne pas éditer. Source : `sources/README.md`, section « `grc-manuscripts/` — les manuscrits grecs, recopiés lettre à lettre », partie 1. Empreinte de la section : `8a67ad87a57e459c`. Régénérer : `python3 knowledge/decouper.py`.*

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
