# La réforme du 16 décembre 2026 — une seule graphie pour tout le corpus

*Passage engendré — ne pas éditer. Source : `CLAUDE.md`, section « La réforme du 16 décembre 2026 — une seule graphie pour tout le corpus », partie 1. Empreinte de la section : `1c51134b85b13aae`. Régénérer : `python3 knowledge/decouper.py`.*

**Décisions de l'auteur, réunies le 16 décembre 2026** pour régler d'un seul
tenant ce qui traînait. Trois avaient été prises ==le 4 décembre== — le het en
`ḥ`, le vav en `w`, le bet spirant en `ḇ` (devenu `v` l'après-midi du 16, règle 2) — et appliquées en partie dans une
passe restée en attente (#148) ; il les a confirmées le 16. Il y a ajouté ce
jour-là les demi-anneaux partout, muets compris, le trait d'union aux préfixes,
les noms des livres, et les identifiants en ASCII. Une seule graphie pour tout
ce que le projet écrit.

Cinq règles. Elles ==remplacent== ce que les sections suivantes disent sur les
mêmes points ; ces sections restent écrites, comme l'histoire des décisions
qu'elles portaient.

| | avant | désormais | exemples |
|---|---|---|---|
| **ח** *het* | `ch` | ==`ḥ`== | Noaḥ, **ḥesed**, **ruaḥ**, Ḥanokh |
| **ו** *vav* consonne | `v` | ==`w`==, `ww` s'il est géminé | Dawid, Ḥawwah, *wa-yehi*, *tiqwah* |
| **ב** *bet* sans dagesh | `v` | ==`v`==, et `b` avec dagesh | ʾAvraham, **davar**, **tov**, **lev** |
| **א** **ע** alef, ayin | marqués à peu près | ==partout==, muets compris | *reʾshit*, *roʾsh*, *loʾ*, Yeḥezqeʾl |
| préfixes inséparables | collés | ==trait d'union== | *ha-shamayim*, *be-reʾshit*, *wa-yoʾmer*, *le-ʿolam* |

**1. Le het se rend `ḥ`.** Le `ch` avait été choisi pour séparer le het du khaf
(`kh`), et il le faisait. Mais l'œil français lit `ch` comme « chat », et le
§2.12 devait le combattre à chaque fiche. Le point souscrit dit exactement ce
qu'il faut : ==un *h* qui n'en est pas un==. Avec lui, `ch` sort du système ; le
khaf garde `kh`. Le pipeline protège déjà `ḥ` dans ses clés (`LETTRES_SAVANTES`).
