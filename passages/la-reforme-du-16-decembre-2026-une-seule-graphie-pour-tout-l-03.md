# La réforme du 16 décembre 2026 — une seule graphie pour tout le corpus

*Passage engendré — ne pas éditer. Source : `CLAUDE.md`, section « La réforme du 16 décembre 2026 — une seule graphie pour tout le corpus », partie 3. Empreinte de la section : `b9cffa5a095386a3`. Régénérer : `python3 knowledge/decouper.py`.*

Renommer les identifiants coûte ==une migration== : ils entrent dans les
surlignages, les positions de lecture et les données synchronisées. Elle est
la dernière étape du chantier.

**Ce que la réforme ne touche pas.** L'écriture hébraïque. Les témoins de
`sources/`. Les archives des paroles de l'auteur — `sessions/`,
`restranscriptions/`. Et les journaux, qui citent les formes de leur temps : une
entrée du 8 septembre qui écrit `Chanokh` dit ce qui était vrai ce jour-là.

**Comment elle s'applique.** En cinq étapes, chacune sa pull request, mesurée
avec le vrai pipeline ; le plan est dans `context/chantier-de-la-graphie.md`.
==Aucune forme n'est devinée== : chaque `v` et chaque `ch` est confronté à la
lettre hébraïque qu'il rend, et ce qui ne s'aligne pas est relu, non converti.
