# `git worktree` — rendre le conflit impossible plutôt que déconseillé

*Passage engendré — ne pas éditer. Source : `SYNCHRONISATION.md`, section « `git worktree` — rendre le conflit impossible plutôt que déconseillé », partie 3. Empreinte de la section : `fddbc93c7bb8015e`. Régénérer : `python3 knowledge/decouper.py`.*

Mais son balayage a un bord, et **ce bord est un chemin, pas une propriété du
   dépôt**. Un worktree monté ailleurs — `/tmp`, un dossier de session, n'importe
   où hors de `~/ONTBible/` — porte son `SYNCHRONISATION.md` comme les autres et
   n'apparaît dans aucun relevé. `git worktree list` les montre tous ; le
   balayage n'en voit qu'une partie. **Les deux outils sont justes et ne mesurent
   pas le même ensemble.**

   Trouvé le 12 septembre, en en fabriquant trois — dans la soirée même où l'on
   écrivait qu'un instrument ne voit pas ce qui n'est pas là où il regarde. Le
   piège est sans douleur : rien ne signale l'exemplaire invisible, et le
   contrôle annonce une concordance qui ne porte pas sur lui.

   `git worktree add ../ONTBibleApp-<sujet> <branche>` depuis un dépôt met le
   dossier au bon endroit sans y penser. C'est la forme à employer, et c'est
   pourquoi l'exemple plus haut est écrit avec `../`.

**Ce que ça ne remplace pas.** Se parler. Le worktree protège les fichiers, pas
les décisions : deux sessions qui refondent le même module chacune de leur côté
produiront deux refontes, proprement isolées et incompatibles.
