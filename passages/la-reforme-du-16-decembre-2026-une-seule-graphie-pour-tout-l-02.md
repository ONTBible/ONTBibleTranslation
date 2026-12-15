# La réforme du 16 décembre 2026 — une seule graphie pour tout le corpus

*Passage engendré — ne pas éditer. Source : `CLAUDE.md`, section « La réforme du 16 décembre 2026 — une seule graphie pour tout le corpus », partie 2. Empreinte de la section : `7fdc0b2b3cb48ed9`. Régénérer : `python3 knowledge/decouper.py`.*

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

**5. Les noms des livres suivent, et les identifiants avec eux.** *Be-reʾshit*,
*Wa-yiqraʾ*, *Be-midbar*, *Shir ha-Shirim*, *Divrei ha-Yamim*, *Yeḥezqeʾl*,
*Ḥazon ʾAvraham*. Le pont français reste sous chaque titre. Les dossiers, les
noms de fichiers, les identifiants de livres et les adresses suivent aussi —
décision du même jour, ==avec la migration des surlignages et des positions de
lecture== sur les trois plateformes.

**Ce que la réforme ne touche pas.** L'écriture hébraïque. Les témoins de
`sources/`. Les archives des paroles de l'auteur — `sessions/`,
`restranscriptions/`. Et les journaux, qui citent les formes de leur temps : une
entrée du 8 septembre qui écrit `Chanokh` dit ce qui était vrai ce jour-là.

**Comment elle s'applique.** En cinq étapes, chacune sa pull request, mesurée
avec le vrai pipeline ; le plan est dans `context/chantier-de-la-graphie.md`.
==Aucune forme n'est devinée== : chaque `v` et chaque `ch` est confronté à la
lettre hébraïque qu'il rend, et ce qui ne s'aligne pas est relu, non converti.
