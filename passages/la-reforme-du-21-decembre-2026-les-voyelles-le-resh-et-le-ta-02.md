# La réforme du 21 décembre 2026 — les voyelles, le resh et le tav

*Passage engendré — ne pas éditer. Source : `CLAUDE.md`, section « La réforme du 21 décembre 2026 — les voyelles, le resh et le tav », partie 2. Empreinte de la section : `20af85acc6c752ba`. Régénérer : `python3 knowledge/decouper.py`.*

**Elle se produit depuis les points, elle ne se recopie pas.**
`scripts/translitterer.py` lit chaque mot hébreu avec ses points, et le témoin
accentué (`sources/he-wlc`) pour l'accent, le qamets bref, le shva prononcé et
les préfixes. Il a d'abord été éprouvé sur *Be-reʾshit* 1 (201 mots). Le holam
derrière `HOLAM_SELON_ECRIT` : une ligne suffit pour passer à la règle des
grammaires (*ō* même sans vav), si l'auteur la choisit plus tard.

**Le texte hébreu entier a la sienne, mot par mot** :
`sources/translitterations/he-wlc/Gen.json`, écrite par
`scripts/translitterer-les-sources.py`, une entrée par mot du témoin, dans son
ordre. Elle sert la feuille « Verset d'origine » de l'app. ==Elle ne se corrige
pas à la main== : on corrige le générateur, on relance, et la CI refuse une table
périmée. Un mot que le témoin écrit sans points reste vide. Contrôlée sur la
Genèse le 23 décembre 2026 contre la transcription de l'ETCBC, consultée et non
redistribuée : sept lectures à nous étaient fausses (*wa-yāmāth* pour
*wa-yāmoth*, *shommāh* pour *shāmmāh*…), corrigées dans le générateur.

**Appliquée à tout le corpus le 23 décembre 2026**, sur une demande de l'auteur
(« fais tout ») : niveaux 3, gloses, mots d'or, noms, titres des livres, fiches.

**Les clés ne changent pas.** Le nom d'un fichier de `lexique/`, un dossier et les
entrées du §2.5 et du §3 de ce document gardent leur graphie d'avant : `berit`,
`ruaḥ`, `Avraham`. Ce sont des clés, et les surlignages des lecteurs y tiennent. Le
pipeline les rejoint seul : il lit `**bəřīth**` et ouvre `berit`. ==Dans un texte
qu'on écrit, on emploie donc la graphie nouvelle== — celle du titre `# …` de la
fiche —, et `[[Clé|Nom]]` pour un nom dont les lettres ont bougé :
`[[Koush|Kūsh]]`. Une forme que le pipeline ne rejoint pas se déclare dans les
`## Formes` de la fiche.

**Restent dans leur graphie** : les noms sans témoin hébreu pointé (*Mahaway*,
*Shemiḥazah*, *gibbarayaʾ*, les idoles du *Ḥăzōn ʾAvřāhām*), les récits datés de
ce document et les journaux, qui citent les formes de leur temps.
