# La réforme du 16 décembre 2026 — une seule graphie pour tout le corpus

*Passage engendré — ne pas éditer. Source : `CLAUDE.md`, section « La réforme du 16 décembre 2026 — une seule graphie pour tout le corpus », partie 1. Empreinte de la section : `8c5142c09ccef65b`. Régénérer : `python3 knowledge/decouper.py`.*

**Décision de l'auteur, prise ce jour-là d'un seul tenant**, pour régler ce qui
traînait. Le het passe à `ḥ`, le vav consonne à `w`, les préfixes prennent un
trait d'union, et la règle des demi-anneaux du 9 septembre s'applique ==en
entier==. Une seule graphie pour tout ce que le projet écrit.

Cinq règles. Elles ==remplacent== ce que les sections suivantes disent sur les
mêmes points ; ces sections restent écrites, comme l'histoire des décisions
qu'elles portaient.

| | avant | désormais | exemples |
|---|---|---|---|
| **ח** *het* | `ch` | ==`ḥ`== | Noaḥ, **ḥesed**, **ruaḥ**, Ḥanokh |
| **ו** *vav* consonne | `v` | ==`w`==, `ww` s'il est géminé | Dawid, Ḥawwah, *wa-yehi*, *tiqwah* |
| **ב** *bet* sans dagesh | `v` | `v`, inchangé | ʾAvraham, **davar**, **lev** |
| **א** **ע** alef, ayin | marqués à peu près | ==partout==, muets compris | *reʾshit*, *roʾsh*, *loʾ*, Yeḥezqeʾl |
| préfixes inséparables | collés | ==trait d'union== | *ha-shamayim*, *be-reʾshit*, *wa-yomer*, *le-ʿolam* |

**1. Le het se rend `ḥ`.** Le `ch` avait été choisi pour séparer le het du khaf
(`kh`), et il le faisait. Mais l'œil français lit `ch` comme « chat », et le
§2.12 devait le combattre à chaque fiche. Le point souscrit dit exactement ce
qu'il faut : ==un *h* qui n'en est pas un==. Avec lui, `ch` sort du système ; le
khaf garde `kh`. Le pipeline protège déjà `ḥ` dans ses clés (`LETTRES_SAVANTES`).

**2. Le vav consonne se rend `w`.** `v` rendait ==deux lettres==, le bet sans
dagesh et le vav : la collision exacte que ce tableau refuse pour `ch`/`kh` et
`k`/`q`. Le vav prend donc `w` partout où il est consonne : la conjonction et le
vav consécutif (*we-*, *wa-*), le milieu d'un mot (*Dawid*, *tiqwah*), le nom de
la lettre (*waw*). Géminé, il s'écrit `ww` (*Ḥawwah*, *shiwwiti*). Quand il porte
une voyelle, il reste voyelle : `o` (holam), `u` (shuruq, et la conjonction *u-*).
Le bet sans dagesh garde `v`.

**3. L'alef et l'ayin se marquent partout, muets compris.** C'est la règle du
9 septembre prise entière : à l'initiale, au milieu, en finale, et que la lettre
s'entende ou non. La question est ==quelle lettre est là==, non ce qu'on entend.
Le vault marquait l'alef muet une fois sur deux (*vayarʾ* oui, *reshit* non) ; ce
n'est plus un choix au cas par cas. L'ayin s'entend (§2.12) et distingue des mots
— *ʿed* le témoin, *ʾed* la vapeur de *Bereshit* 2:6 ; l'alef ne s'entend
presque pas en tête, mais il dit quelle lettre est là.
