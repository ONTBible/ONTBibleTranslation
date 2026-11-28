#!/usr/bin/env python3
"""Compter les fiches de `lexique/` qu'un lecteur peut réellement toucher.

Pourquoi ce script existe
-------------------------
Le chiffre « 441 fiches, dont 389 atteignables » a été mesuré le 29 septembre
2026, puis cité dans une lettre à un chercheur. Le 28 novembre, en voulant le
revérifier, trois compteurs écrits dans la même heure ont rendu **418**, puis
**388**, puis **389** — sur un vault identique à l'octet près.

Les trois étaient « mesurés ». Un seul répondait à la question posée. Ce qui
manquait n'était pas la mesure : c'était la **définition**, qui n'était écrite
nulle part. Elle est écrite ici, et elle est exécutable.

    une fiche est atteignable quand le corpus émis la nomme — par son propre
    lemme, par une forme fléchie déclarée qui y mène, ou par un fichier de
    sortie qui la porte.

Les deux autres compteurs, et pourquoi ils se trompent
------------------------------------------------------
* **trop indulgent (418)** — parcourir toutes les chaînes de `dist/`. Un nom de
  fiche cité dans une glose en prose y passe pour atteignable, alors que le
  lecteur ne peut rien toucher. Il mesure « le nom apparaît quelque part ».
* **trop sévère (380)** — n'accepter que le lemme propre. Il écarte les fiches
  qu'une forme déclarée mène correctement, et `prononciation.md`, que le
  pipeline émet par son nom de fichier et non par un lemme.

Le reste est inerte : des fiches **en avance sur le corpus** — `bayit`, `yom`,
`mayim`, `kol`, `yad`, `ʾav` —, des mots que les unités traduites n'ont pas
encore rencontrés. Ce n'est pas un retard, c'est une réserve.

Un piège de slug, pour mémoire
------------------------------
Le pipeline ôte les demi-anneaux **sans séparateur** (`naviʾ` → `navi`) et
rend l'espace par un trait d'union (`YHWH Elohim.md` → `yhwh-elohim`). Un slug
qui oublie la seconde règle accuse `ʾAdonai YHWH` et `YHWH Elohim` de n'avoir
pas de lemme propre — ce qui contredirait la décision de l'auteur du
16 septembre 2026. C'était le compteur qui avait tort.

Emploi
------
    python3 scripts/compter-les-fiches-atteignables.py --dist ../ONTBibleApp/dist
    python3 scripts/compter-les-fiches-atteignables.py --dist /tmp/d --detail

Construire un `dist/` sans écrire chez un voisin :

    ONT_VAULT=<ce vault> ONT_OUT=/tmp/mon-dist ont-pipeline
"""

from __future__ import annotations

import argparse
import glob
import json
import os
import re
import unicodedata

# Les demi-anneaux de l'alef et du ayin, ôtés sans séparateur par le pipeline.
DEMI_ANNEAUX = ("ʾ", "ʿ", "’", "'")

# Les sorties qui portent des lemmes. Les autres fichiers de `dist/` comptent
# par leur nom (voir `noms_de_fichiers`), non par leur contenu.
SORTIES_A_LEMMES = ("glossary", "shemot")


def slug(texte: str) -> str:
    """Rendre la clé sous laquelle le pipeline retrouve une fiche."""
    for anneau in DEMI_ANNEAUX:
        texte = texte.replace(anneau, "")
    texte = unicodedata.normalize("NFD", texte)
    texte = "".join(c for c in texte if unicodedata.category(c) != "Mn")
    texte = texte.lower()
    texte = re.sub(r"[\s_]+", "-", texte)
    return re.sub(r"-{2,}", "-", texte).strip("-")


def cles_emises(dist: str) -> tuple[set[str], set[str], set[str]]:
    """Les trois façons dont une sortie peut nommer une fiche."""
    lemmes: set[str] = set()
    formes: set[str] = set()
    fichiers: set[str] = set()

    for nom in SORTIES_A_LEMMES:
        chemin = os.path.join(dist, f"{nom}.json")
        if not os.path.exists(chemin):
            continue
        with open(chemin, encoding="utf-8") as f:
            for entree in json.load(f)["entries"]:
                if entree.get("lemma"):
                    lemmes.add(slug(entree["lemma"]))
                for forme in entree.get("forms") or []:
                    brut = forme if isinstance(forme, str) else forme.get("form", "")
                    if brut:
                        formes.add(slug(brut))

    for chemin in glob.glob(os.path.join(dist, "*.json")):
        fichiers.add(slug(os.path.basename(chemin)[: -len(".json")]))

    return lemmes, formes, fichiers


def mesurer(dist: str, lexique: str) -> dict[str, list[str]]:
    lemmes, formes, fichiers = cles_emises(dist)
    classement: dict[str, list[str]] = {
        "lemme": [],     # la fiche a son propre lemme — le cas franc
        "forme": [],     # une forme déclarée y mène
        "fichier": [],   # un fichier de sortie la porte (prononciation)
        "inerte": [],    # écrite, pas encore touchable
    }
    for chemin in sorted(glob.glob(os.path.join(lexique, "*.md"))):
        nom = os.path.basename(chemin)[: -len(".md")]
        cle = slug(nom)
        if cle in lemmes:
            classement["lemme"].append(nom)
        elif cle in formes:
            classement["forme"].append(nom)
        elif cle in fichiers:
            classement["fichier"].append(nom)
        else:
            classement["inerte"].append(nom)
    return classement


def main() -> int:
    ici = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    args = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    args.add_argument("--dist", default=os.path.join(ici, "..", "ONTBibleApp", "dist"),
                      help="le dossier dist/ à lire (défaut : celui de l'app voisine)")
    args.add_argument("--lexique", default=os.path.join(ici, "lexique"),
                      help="le dossier des fiches (défaut : lexique/ de ce vault)")
    args.add_argument("--detail", action="store_true",
                      help="lister les fiches inertes et celles menées par une forme")
    opts = args.parse_args()

    dist = os.path.normpath(opts.dist)
    lexique = os.path.normpath(opts.lexique)

    if not os.path.isdir(dist):
        print(f"dist/ introuvable : {dist}")
        print("Le construire : ONT_VAULT=<vault> ONT_OUT=<sortie> ont-pipeline")
        return 2
    if not os.path.isdir(lexique):
        print(f"lexique/ introuvable : {lexique}")
        return 2

    c = mesurer(dist, lexique)
    atteignables = len(c["lemme"]) + len(c["forme"]) + len(c["fichier"])
    total = atteignables + len(c["inerte"])

    print(f"  référence   dist = {dist}")
    print(f"              lexique = {lexique}")
    print()
    print(f"  {total} fiches · {atteignables} atteignables · {len(c['inerte'])} inertes")
    print(f"     dont  {len(c['lemme']):>4} par leur propre lemme")
    print(f"           {len(c['forme']):>4} par une forme déclarée")
    print(f"           {len(c['fichier']):>4} par un fichier de sortie")

    if opts.detail:
        for cle, titre in (("forme", "menées par un autre lemme"),
                           ("inerte", "inertes — écrites, pas encore touchables")):
            if not c[cle]:
                continue
            print()
            print(f"  {titre} ({len(c[cle])}) :")
            for i in range(0, len(c[cle]), 6):
                print("    " + " · ".join(c[cle][i:i + 6]))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
