# La réforme du 16 décembre 2026 — une seule graphie pour tout le corpus

*Passage engendré — ne pas éditer. Source : `CLAUDE.md`, section « La réforme du 16 décembre 2026 — une seule graphie pour tout le corpus », partie 2. Empreinte de la section : `8c5142c09ccef65b`. Régénérer : `python3 knowledge/decouper.py`.*

**4. Les préfixes inséparables prennent un trait d'union** : *be-*/*ba-*, *ke-*/*ka-*, *le-*/*la-*, *mi-*/*me-*, *we-*/*wa-*/*u-*,
*ha-*, *she-*, devant un mot qu'on trouve seul au dictionnaire — *ha-shamayim*,
*be-reʾshit*, *wa-yomer*, *mi-pi*, *u-khe-ʿetsem*. Trois précisions :

- ==une préposition qui porte un suffixe reste d'un bloc== — *lakhem*, *bo*,
  *mimmeni* — et de même ==une préposition composée que le dictionnaire donne
  comme une entrée== — *lifnei*, *lefanai*, *mipnei* ;
- l'article absorbé par une préposition donne ==un seul préfixe== : *ba-*, *la-*,
  *ka-* (*ba-shamayim*) ;
- le redoublement que l'article produit ==ne s'écrit pas== (*ha-shamayim*, non
  *hash-shamayim*), selon la règle du 12 septembre ; et le maqqef se rend par un
  trait d'union, comme avant (*ʿad-ʿolam*, *ʾet-ha-ʾadamah*).

**5. Les noms des livres suivent, et les identifiants avec eux — en ASCII.**
Les titres prennent la graphie entière : *Be-reʾshit*, *Wa-yiqraʾ*,
*Be-midbar*, *Shir ha-Shirim*, *Divrei ha-Yamim*, *Yeḥezqeʾl*, *Ḥazon
ʾAvraham*. Le pont français reste sous chaque titre.

Les identifiants suivent aussi, mais ==sans lettre savante==. C'est la règle de
l'auteur du 3 décembre 2026 — *« Quand il s'agit de documents, de noms de
fichiers etc, mets juste h simple »* —, confirmée le 16 décembre :

    le TEXTE que le lecteur lit       ḥ  ʾ  ʿ           Ḥazon ʾAvraham
    le NOM d'une fiche                ḥ  ʾ  ʿ           ḥesed, roʾeh — c'est une clé de jointure
    dossiers, fichiers, adresses,     h, w, trait       hazon-avraham, be-reshit,
    identifiants de livres et clés    d'union, sans ʾ ʿ  wa-yiqra

Un `ḥ` dans un chemin se décompose différemment sur APFS (NFD) et sous Linux
(NFC), s'encode en `%E1%B8%A5` dans une adresse, et doit être échappé dans
chaque script. ==La lettre savante sert l'œil du lecteur ; un chemin sert la
machine.== Le nom d'une fiche fait exception parce qu'il ==est== sa clé : une
fiche nommée `hesed` ne serait jamais trouvée par le mot d'or `ḥesed`.

Renommer les identifiants coûte ==une migration== : ils entrent dans les
surlignages, les positions de lecture et les données synchronisées. Elle est
la dernière étape du chantier.

**Ce que la réforme ne touche pas.** L'écriture hébraïque. Les témoins de
`sources/`. Les archives des paroles de l'auteur — `sessions/`,
`restranscriptions/`. Et les journaux, qui citent les formes de leur temps : une
entrée du 8 septembre qui écrit `Chanokh` dit ce qui était vrai ce jour-là.
