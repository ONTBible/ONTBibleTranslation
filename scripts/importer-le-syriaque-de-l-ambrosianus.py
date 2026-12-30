#!/usr/bin/env python3
"""Importe le syriaque de l'Ambrosianus : *Ḥazon Barukh* et *Ḥazon Ezra*.

    ./scripts/importer-le-syriaque-de-l-ambrosianus.py

Rend **1** si un fichier amont n'est plus celui qui a été relu.

## Un manuscrit, deux livres

Le Codex Ambrosianus de Milan (B 21 inf., VIᵉ-VIIᵉ siècle), sigle `7a1`, est une
Bible syriaque qui porte aussi deux apocalypses que l'ONT range dans les
**Nistarot** :

- ==2 Baruch==, le *Ḥazon Barukh* (n° 43). C'en est le ==seul témoin complet== :
  l'hébreu est perdu, et le grec n'a laissé qu'un fragment de papyrus
  (Oxyrhynque 403). Le manuscrit le dit lui-même dans sa suscription, gardée au
  manifeste : *« le livre de la révélation de Baruch fils de Nériah, traduit du
  grec en syriaque »* ;
- ==4 Esdras==, le *Ḥazon Ezra* (n° 42), à côté du latin de `lat-vulgata/`. Le
  latin a perdu 7:36-105, retranché au Moyen Âge parce que le passage refusait
  l'intercession pour les morts ; ==le syriaque l'a gardé==.

Dans les deux cas c'est un ==témoin de second degré== : le syriaque traduit un
grec, qui traduisait vraisemblablement un hébreu.

## La saisie, et la permission

Les deux fichiers viennent de l'*Online Critical Pseudepigrapha* (OCP), dont le
dépôt `static/docs/` est publié sous **CC BY 4.0**. Ken Penner, qui le dirige,
nous a en plus donné le 2 septembre 2026 une permission écrite nommant
`2Bar-Syr.xml` (issue #34 de leur dépôt ; `context/etat-des-sources.md`). Le
syriaque de 4 Esdras, saisi par Andy Chi Kit Wong d'après le manuscrit et
l'édition de Bidawid, relève de la licence du dépôt.

Chaque fichier est épinglé par commit, et son empreinte est vérifiée : un amont
qui change sous nos pieds arrête l'import au lieu de le suivre en silence.

## Ce qu'on prend de chaque fichier

Une édition de l'OCP découpe chaque verset en unités, et chaque unité porte une
ou plusieurs leçons. ==La leçon `option="0"` est le texte que l'éditeur a
établi== — le manuscrit presque toujours, une correction savante parfois. C'est
elle qu'on prend, et elle seule : l'apparat n'est pas importé. `4Ezra.xml` porte
aussi un latin et des traductions ; on n'en prend que la version `Syriac`.

Les signes de l'éditeur (`[.]`, `<…>`, `†…†`, `_`) tombent au découpage en mots,
comme la ponctuation partout dans `sources/`. Les mots d'une rubrique restent :
ils sont dans le manuscrit.

## Ce qui est déclaré plutôt que masqué

**2 Baruch.** Les chapitres 1-77 seulement : la Lettre de Baruch (78-87) a eu
sa propre transmission, et le fichier amont ne la porte pas. Le verset 27:8 n'a
pas de ligne, le manuscrit n'y portant que des blancs. La suscription n'est pas
un verset ; elle va au manifeste.

**4 Esdras.** Les chapitres 3-14, comme le latin : les chapitres 1-2 et 15-16
sont des additions chrétiennes que l'ONT écarte, et le syriaque ne les a pas.
La numérotation est ==celle des éditions modernes==, la même que `lat-vulgata/`,
pour qu'un renvoi désigne le même verset dans les deux témoins. Trois écarts de
l'amont y sont ramenés, chacun vérifié contre la traduction anglaise que l'OCP
publie à côté :

    10:4 (second)   →  10:44     le numéro a perdu un chiffre : « La femme que
                                  tu as vue, c'est Sion » est 10:44
    7:139           →  7:139 + 7:140   défusionné à « ܘܐܠܐ ܠܐ ܡܫܬܚܪ », « sinon,
                                  il ne resterait », comme le latin l'est à
                                  « non fortassis »
    14:11-12        absents      le syriaque ne porte pas ces deux versets ;
                                  ils n'ont pas de ligne
"""

import argparse
import hashlib
import json
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

DEPOT = "OnlineCriticalPseudepigrapha/Online-Critical-Pseudepigrapha"
COMMIT = "95da2588e0bf9caaf3dce924ecd55d187c139f49"

# Ce que chaque fichier doit rendre, relevé le 24 décembre 2026. Un compte qui
# bouge arrête l'import : un amont modifié en silence est pire qu'un import qui
# s'arrête.
LIVRES = {
    "ChazonBarukh": {
        "fichier": "2Bar-Syr.xml",
        # Le syriaque est la version sans titre ; les deux autres traduisent.
        "version": "",
        "sha256": "dfe78f7281d807c4a174881c63e71ad538bde3853bb2959cfd5dfd1545b4f340",
        "ont": 43, "slug": "chazon-barukh",
        "chapitres": list(range(1, 78)),
        "versets": 611,
        # Un verset que l'édition numérote et dont le manuscrit n'a gardé que
        # des blancs (« _ _ _ _ »). Un verset vide ne se montre pas : il se
        # déclare.
        "sans_texte": {"27:8": "le manuscrit n'y porte que des blancs, et "
                               "l'édition garde le numéro"},
        "renumeroter": {},
        "defusionner": {},
        "perimetre": "chapitres 1-77, l'apocalypse. La Lettre de Baruch "
                     "(78-87), transmise à part, n'est pas dans le fichier "
                     "amont.",
    },
    "ChazonEzra": {
        "fichier": "4Ezra.xml",
        "version": "Syriac",
        "sha256": "cc7cf5787d1764b8a5307164f9f6cb8573429dd76a2cb8873c03fc9a9d5ad9aa",
        "ont": 42, "slug": "chazon-ezra",
        "chapitres": list(range(3, 15)),
        "versets": 713,
        "sans_texte": {"14:11": "le syriaque ne porte pas ce verset",
                       "14:12": "le syriaque ne porte pas ce verset"},
        # (chapitre, numéro amont, rang de l'occurrence) → numéro moderne
        "renumeroter": {(10, 4, 2): 44},
        # (chapitre, verset) → (ancre du second, numéro du second)
        "defusionner": {(7, 139): ("ܘܐܠܐ ܠܐ ܡܫܬܚܪ", 140)},
        "perimetre": "chapitres 3-14, comme le latin. Les ch. 1-2 et 15-16 "
                     "sont des additions chrétiennes que l'ONT écarte, et le "
                     "syriaque ne les porte pas.",
        "numerotation": "moderne, la même que lat-vulgata/. Ramenés : le "
                        "second 10:4 de l'amont est 10:44 ; 7:139 est "
                        "défusionné en 139 + 140 à « ܘܐܠܐ ܠܐ ܡܫܬܚܪ » ; "
                        "14:11-12 n'existent pas dans le syriaque. Vérifié "
                        "contre la traduction anglaise de l'OCP.",
        "lacune_comblee": "7:36-105, que le latin a perdu, est ici.",
    },
}


# Les lettres syriaques (U+0710-072F, U+074D-074F). Un mot en porte au moins une ;
# les points et les signes diacritiques (U+0730-074A) restent collés au mot.
def est_lettre_syriaque(c: str) -> bool:
    return "\u0710" <= c <= "\u072f" or "\u074d" <= c <= "\u074f"


# Tout ce qui borde un mot sans en être : ponctuation syriaque et latine, signes
# d'édition, tatweel, paseq, marque de fin de section. Rien de ce qui est à
# l'intérieur d'un mot.
BORDS = " .,:;!?܀܁܂܃܄܅܆܇܈܉܊܋܌܍[]<>()\"'†_׀ـ݊"


def mots_du(texte: str):
    """`w` est une liste de mots partout dans `sources/` — ici comme ailleurs."""
    mots = []
    for brut in texte.replace("[.]", " ").split():
        m = brut.strip(BORDS)
        if any(est_lettre_syriaque(c) for c in m):
            mots.append({"t": m})
    return mots


def telecharger(fichier: str, depuis: Path | None) -> bytes:
    if depuis:
        return (depuis / fichier).read_bytes()
    url = (f"https://raw.githubusercontent.com/{DEPOT}/{COMMIT}/"
           f"static/docs/{fichier}")
    req = urllib.request.Request(url, headers={"User-Agent": "ONT-corpus/1.0"})
    return urllib.request.urlopen(req, timeout=60).read()


def texte_etabli(division, ou: str) -> str:
    lecons = []
    for unite in division.findall("unit"):
        etablie = [r for r in unite.findall("reading") if r.get("option") == "0"]
        if len(etablie) != 1:
            raise ValueError(f"{ou} : une unité sans texte établi unique.")
        lecons.append((etablie[0].text or "").strip())
    return " ".join(x for x in lecons if x)


def lire(octets: bytes, livre: dict):
    racine = ET.fromstring(octets)
    versions = racine.findall("version")
    if livre["version"] is not None:
        versions = [v for v in versions if v.get("title") == livre["version"]]
    if len(versions) != 1 or versions[0].find("text") is None:
        raise ValueError(f"{livre['fichier']} : version introuvable ou ambiguë.")
    suscription, versets, vus = [], [], {}
    for chapitre in versions[0].find("text").findall("div"):
        c = int(chapitre.get("number"))
        for division in chapitre.findall("div"):
            n = division.get("number")
            phrase = texte_etabli(division, f"{c}:{n}")
            if n == "Superscript":
                suscription.append(phrase)
                continue
            n = int(n)
            vus[(c, n)] = vus.get((c, n), 0) + 1
            n = livre["renumeroter"].get((c, n, vus[(c, n)]), n)
            if (c, n) in livre["defusionner"]:
                ancre, second = livre["defusionner"][(c, n)]
                i = phrase.find(ancre)
                if i < 0:
                    raise ValueError(f"{c}:{n} : l'ancre « {ancre} » a disparu — "
                                     f"la défusion n'est plus sûre.")
                versets += [(c, n, phrase[:i].strip()), (c, second, phrase[i:].strip())]
                continue
            versets.append((c, n, phrase))
    refs = [(c, v) for c, v, _ in versets]
    if len(refs) != len(set(refs)):
        raise ValueError(f"{livre['fichier']} : un numéro de verset reste en double.")
    if sorted({c for c, _ in refs}) != livre["chapitres"]:
        raise ValueError(f"{livre['fichier']} : les chapitres ne sont plus ceux du relevé.")
    return " ".join(suscription), sorted(versets)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sortie", type=Path,
                    default=Path(__file__).resolve().parent.parent / "sources"
                            / "syr-ocp")
    ap.add_argument("--depuis", type=Path,
                    help="un dossier où les fichiers de l'OCP sont déjà téléchargés")
    a = ap.parse_args()
    a.sortie.mkdir(parents=True, exist_ok=True)

    livres_du_manifeste, total_v, total_m = {}, 0, 0
    for cle, livre in LIVRES.items():
        octets = telecharger(livre["fichier"], a.depuis)
        trouvee = hashlib.sha256(octets).hexdigest()
        if trouvee != livre["sha256"]:
            print(f"{livre['fichier']} n'est plus celui qui a été relu : {trouvee}.",
                  file=sys.stderr)
            return 1
        suscription, versets = lire(octets, livre)
        ecrits, mots_du_livre, vides = 0, 0, []
        with (a.sortie / f"{cle}.jsonl").open("w", encoding="utf-8") as f:
            for c, v, phrase in versets:
                mots = mots_du(phrase)
                if not mots:
                    vides.append(f"{c}:{v}")
                    continue
                ecrits += 1
                mots_du_livre += len(mots)
                f.write(json.dumps({"ref": f"{cle}.{c}.{v}", "c": c, "v": v,
                                    "w": mots}, ensure_ascii=False,
                                   separators=(",", ":")) + "\n")
        presents = {f"{c}:{v}" for c, v, _ in versets}
        sans_ligne = sorted(set(vides) | {k for k in livre["sans_texte"]
                                          if k not in presents})
        attendus = sorted(livre["sans_texte"])
        if ecrits != livre["versets"] or sans_ligne != attendus:
            raise ValueError(f"{cle} : {ecrits} versets écrits et sans texte "
                             f"{sans_ligne}, quand le relevé disait "
                             f"{livre['versets']} et {attendus}.")
        entree = {"ont": livre["ont"], "slug": livre["slug"],
                  "fichier_amont": livre["fichier"],
                  "sha256": livre["sha256"],
                  "versets": ecrits, "mots": mots_du_livre,
                  "chapitres": len(livre["chapitres"]),
                  "perimetre": livre["perimetre"],
                  "versets_sans_texte": livre["sans_texte"]}
        for champ in ("numerotation", "lacune_comblee"):
            if champ in livre:
                entree[champ] = livre[champ]
        if suscription:
            entree["suscription"] = suscription
        livres_du_manifeste[cle] = entree
        total_v += ecrits
        total_m += mots_du_livre
        print(f"{cle:13} {len(livre['chapitres']):3} chapitres  {ecrits:4} versets  "
              f"{mots_du_livre:5} mots  sans ligne : {', '.join(attendus) or '—'}")

    manif = a.sortie.parent / "MANIFEST.json"
    doc = json.loads(manif.read_text(encoding="utf-8"))
    doc["sources"]["syr-ocp"] = {
        "nom": "Le syriaque de l'Ambrosianus — 2 Baruch et 4 Esdras",
        "langue": "syr",
        "temoin": "second degré : le syriaque traduit un grec perdu, qui "
                  "traduisait vraisemblablement un hébreu perdu. Le manuscrit "
                  "le dit lui-même pour Baruch, dans sa suscription.",
        "texte": {"oeuvre": "Codex Ambrosianus B 21 inf. (Milan, VIᵉ-VIIᵉ s.), "
                            "sigle 7a1",
                  "licence": "domaine public"},
        "saisie": {"oeuvre": "Online Critical Pseudepigrapha — 2Bar-Syr.xml, et "
                             "la version syriaque de 4Ezra.xml (Andy Chi Kit "
                             "Wong) ; texte établi avec apparat",
                   "url": f"https://github.com/{DEPOT}/tree/{COMMIT}/static/docs",
                   "commit": COMMIT,
                   "licence": "CC BY 4.0",
                   "permission": "accordée par Ken Penner le 2 septembre 2026, "
                                 "pour l'app et le site de l'ONT (issue #34 de "
                                 "leur dépôt), en nommant 2Bar-Syr.xml"},
        "analyse": {"champ": None, "oeuvre": None,
                    "licence": "aucune — ce témoin ne porte pas de morphologie",
                    "copyleft": False},
        "attribution": "Texte syriaque de 2 Baruch et de 4 Esdras, Online "
                       "Critical Pseudepigrapha (dir. Ken Penner ; 4 Esdras "
                       "saisi par Andy Chi Kit Wong), CC BY 4.0 ; d'après le "
                       "Codex Ambrosianus.",
        "lecon": "le texte établi par l'éditeur (option 0 de chaque unité) ; "
                 "l'apparat n'est pas importé.",
        "decoupage": "les versets de l'édition ; les signes d'édition ([.], "
                     "<…>, †…†, _) tombent au découpage en mots, les mots "
                     "d'une rubrique restent.",
        "totaux": {"livres": len(LIVRES), "versets": total_v, "mots": total_m,
                   "chapitres": sum(len(l["chapitres"]) for l in LIVRES.values())},
        "livres": livres_du_manifeste,
    }
    manif.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n",
                     encoding="utf-8")
    print(f"amont épinglé : {COMMIT[:12]}, empreintes vérifiées")
    return 0


if __name__ == "__main__":
    sys.exit(main())
