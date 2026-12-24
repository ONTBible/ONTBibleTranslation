#!/usr/bin/env python3
"""Importe le syriaque du *Ḥazon Barukh* — 2 Baruch, chapitres 1-77.

    ./scripts/importer-le-syriaque-de-chazon-barukh.py

Rend **1** si le fichier amont n'est plus celui qui a été relu.

## Pourquoi le syriaque

L'*Apocalypse syriaque de Baruch* ne survit, entière, que dans ==un seul
manuscrit== : le Codex Ambrosianus de Milan (B 21 inf., VIᵉ-VIIᵉ siècle), sigle
`7a1`. Son hébreu est perdu ; son grec n'a laissé qu'un fragment de papyrus (Oxyrhynque 403).
Le manuscrit le dit lui-même dans sa suscription, que ce script garde au
manifeste : *« le livre de la révélation de Baruch fils de Nériah, traduit du
grec en syriaque »*.

C'est donc un ==témoin de second degré==, comme le guèze de *Ḥanokh* et le
latin du *Ḥazon Ezra* : le syriaque traduit un grec, qui traduisait
vraisemblablement un hébreu. Le dire fait partie de l'honnêteté de la couche.

## Les chapitres 1 à 77, et pourquoi pas la Lettre

Les chapitres 78-87 — la Lettre de Baruch aux neuf tribus et demie — ont eu
leur propre transmission, beaucoup plus large, et le fichier amont ne les porte
pas. ==Ce fichier s'arrête donc à 77==, et le manifeste le déclare. La question
de leur place dans l'ONT reste celle de la session qui écrira le livre.

## Ce que porte le fichier amont, et ce qu'on en prend

`2Bar-Syr.xml` de l'*Online Critical Pseudepigrapha* (OCP) est une édition à
apparat : chaque verset est découpé en unités, et chaque unité porte une ou
plusieurs leçons. ==La leçon `option="0"` est le texte que l'éditeur a
établi== — celle du manuscrit le plus souvent (2 264 unités sur 2 365), une
correction savante parfois (Dedering 48 fois, Ceriani une trentaine, Charles 6…). C'est elle
qu'on prend, et elle seule : le texte établi, non l'apparat.

**La suscription n'est pas un verset.** Le fichier la range sous le chapitre 1,
dans une division nommée `Superscript`. La numéroter `1:0` donnerait au
pipeline un verset que rien ne désigne ; elle va au manifeste, champ
`suscription`, où elle se lit.

**Les signes de l'éditeur ne sont pas des mots.** Le texte établi porte des
points restitués `[.]`, deux rubriques entre chevrons (*« prière de Baruch fils
de Nériah »*, 20:6 et 53:12), une crux `†…†` (62:8), des blancs `_ _ _ _`
(27:8). La rubrique est dans le manuscrit : ses mots restent. Les signes
eux-mêmes tombent au découpage en mots, comme la ponctuation partout dans
`sources/`.

**Le verset 27:8 n'a pas de ligne.** Le manuscrit n'y porte que des blancs, et
l'édition garde le numéro. Un verset vide ne se montre pas : il se déclare, au
manifeste (`versets_sans_texte`).

## La permission, et pourquoi elle est double

Le dépôt de l'OCP est publié sous **CC BY 4.0**, et Ken Penner, qui le dirige,
nous a donné le 2 septembre 2026 une permission écrite pour ce fichier précis
(issue #34 de leur dépôt ; `context/etat-des-sources.md`). ==Une licence suffit
juridiquement ; la permission nommée dit que l'usage est voulu.== Les deux sont
au manifeste.

Le fichier est épinglé par commit, et son empreinte est vérifiée : un amont qui
change sous nos pieds arrête l'import au lieu de le suivre en silence.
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
CHEMIN = "static/docs/2Bar-Syr.xml"
URL = f"https://raw.githubusercontent.com/{DEPOT}/{COMMIT}/{CHEMIN}"
EMPREINTE = "dfe78f7281d807c4a174881c63e71ad538bde3853bb2959cfd5dfd1545b4f340"

CLE, SLUG, NUMERO_ONT = "ChazonBarukh", "chazon-barukh", 43
CHAPITRES, VERSETS = 77, 612        # relevés le 24 décembre 2026
# Un verset que l'édition numérote et dont le manuscrit n'a gardé que des
# blancs (« _ _ _ _ »). Il n'a pas de ligne : un verset vide ne se montre pas,
# il se déclare.
VIDES = ["27:8"]

# Les lettres syriaques (U+0710-072F, U+074D-074F). Un mot en porte au moins une ;
# les points et les signes diacritiques (U+0730-074A) restent collés au mot.
def est_lettre_syriaque(c: str) -> bool:
    return "\u0710" <= c <= "\u072f" or "\u074d" <= c <= "\u074f"


# Tout ce qui borde un mot sans en être : ponctuation syriaque et latine, signes
# d'édition, tatweel, paseq. Rien de ce qui est à l'intérieur d'un mot.
BORDS = " .,:;!?܀܁܂܃܄܅܆܇܈܉܊܋܌܍[]<>()\"'†_׀ـ"


def mots_du(texte: str):
    """`w` est une liste de mots partout dans `sources/` — ici comme ailleurs."""
    mots = []
    for brut in texte.replace("[.]", " ").split():
        m = brut.strip(BORDS)
        if any(est_lettre_syriaque(c) for c in m):
            mots.append({"t": m})
    return mots


def telecharger(depuis: Path | None) -> bytes:
    if depuis:
        return depuis.read_bytes()
    req = urllib.request.Request(URL, headers={"User-Agent": "ONT-corpus/1.0"})
    return urllib.request.urlopen(req, timeout=60).read()


def lire(octets: bytes):
    racine = ET.fromstring(octets)
    texte = racine.find("version/text")
    if texte is None:
        raise ValueError("aucun <version><text> — le fichier a changé de forme.")
    suscription, versets = [], []
    for chapitre in texte.findall("div"):
        c = int(chapitre.get("number"))
        for division in chapitre.findall("div"):
            lecons = []
            for unite in division.findall("unit"):
                etablie = [r for r in unite.findall("reading") if r.get("option") == "0"]
                if len(etablie) != 1:
                    raise ValueError(f"{c}:{division.get('number')} : une unité "
                                     f"sans texte établi unique.")
                lecons.append((etablie[0].text or "").strip())
            phrase = " ".join(x for x in lecons if x)
            if division.get("number") == "Superscript":
                suscription.append(phrase)
                continue
            versets.append((c, int(division.get("number")), phrase))
    nb_chapitres = len({c for c, _, _ in versets})
    if (nb_chapitres, len(versets)) != (CHAPITRES, VERSETS):
        raise ValueError(f"{nb_chapitres} chapitres et {len(versets)} versets, "
                         f"quand le relevé en comptait {CHAPITRES} et {VERSETS}.")
    return " ".join(suscription), versets


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sortie", type=Path,
                    default=Path(__file__).resolve().parent.parent / "sources"
                            / "syr-ocp")
    ap.add_argument("--depuis", type=Path,
                    help="un 2Bar-Syr.xml déjà téléchargé, au lieu du réseau")
    a = ap.parse_args()

    octets = telecharger(a.depuis)
    trouvee = hashlib.sha256(octets).hexdigest()
    if trouvee != EMPREINTE:
        print(f"L'amont n'est plus celui qui a été relu : {trouvee}.",
              file=sys.stderr)
        return 1
    suscription, versets = lire(octets)

    a.sortie.mkdir(parents=True, exist_ok=True)
    total_m, ecrits, vides = 0, 0, []
    with (a.sortie / f"{CLE}.jsonl").open("w", encoding="utf-8") as f:
        for c, v, phrase in versets:
            mots = mots_du(phrase)
            if not mots:
                vides.append(f"{c}:{v}")
                continue
            total_m += len(mots)
            ecrits += 1
            f.write(json.dumps({"ref": f"{CLE}.{c}.{v}", "c": c, "v": v,
                                "w": mots}, ensure_ascii=False,
                               separators=(",", ":")) + "\n")
    if vides != VIDES:
        raise ValueError(f"versets sans un mot : {vides}, quand le relevé "
                         f"n'en comptait que {VIDES}.")

    manif = a.sortie.parent / "MANIFEST.json"
    doc = json.loads(manif.read_text(encoding="utf-8"))
    doc["sources"]["syr-ocp"] = {
        "nom": "Ḥazon Barukh — le syriaque de l'Ambrosianus",
        "langue": "syr",
        "temoin": "second degré : le syriaque traduit un grec perdu, qui "
                  "traduisait vraisemblablement un hébreu perdu. Le manuscrit "
                  "le dit lui-même dans sa suscription.",
        "texte": {"oeuvre": "Codex Ambrosianus B 21 inf. (Milan, VIᵉ-VIIᵉ s.), "
                            "sigle 7a1 — le seul témoin complet",
                  "licence": "domaine public"},
        "saisie": {"oeuvre": "Online Critical Pseudepigrapha, 2Bar-Syr.xml — "
                             "texte établi avec apparat (Ceriani, Dedering, "
                             "Charles, Violet…)",
                   "url": f"https://github.com/{DEPOT}/blob/{COMMIT}/{CHEMIN}",
                   "commit": COMMIT,
                   "sha256": EMPREINTE,
                   "licence": "CC BY 4.0",
                   "permission": "accordée par Ken Penner le 2 septembre 2026, "
                                 "pour l'app et le site de l'ONT (issue #34 de "
                                 "leur dépôt)"},
        "analyse": {"champ": None, "oeuvre": None,
                    "licence": "aucune — ce témoin ne porte pas de morphologie",
                    "copyleft": False},
        "attribution": "Texte syriaque de 2 Baruch, Online Critical "
                       "Pseudepigrapha (dir. Ken Penner), CC BY 4.0, employé "
                       "avec sa permission ; d'après le Codex Ambrosianus.",
        "perimetre": "chapitres 1-77, l'apocalypse. La Lettre de Baruch "
                     "(78-87), transmise à part, n'est pas dans le fichier "
                     "amont.",
        "lecon": "le texte établi par l'éditeur (option 0 de chaque unité) ; "
                 "l'apparat n'est pas importé.",
        "suscription": suscription,
        "decoupage": "les versets de l'édition, tels quels ; les signes "
                     "d'édition ([.], <…>, †…†, _) tombent au découpage en "
                     "mots, les mots d'une rubrique restent.",
        "versets_sans_texte": {v: "le manuscrit n'y porte que des blancs, "
                                  "et l'édition les garde" for v in vides},
        "totaux": {"livres": 1, "versets": ecrits, "mots": total_m,
                   "chapitres": CHAPITRES},
        "livres": {CLE: {"ont": NUMERO_ONT, "slug": SLUG,
                         "versets": ecrits, "mots": total_m,
                         "chapitres": CHAPITRES}},
    }
    manif.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n",
                     encoding="utf-8")

    print(f"{CHAPITRES} chapitres  {ecrits} versets  {total_m} mots  "
          f"(sans texte : {', '.join(vides)})")
    print(f"amont épinglé : {COMMIT[:12]}, empreinte vérifiée")
    return 0


if __name__ == "__main__":
    sys.exit(main())
