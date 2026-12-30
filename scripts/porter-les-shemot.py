#!/usr/bin/env python3
"""Porte les noms propres d'une unité vers la couche des Shemot — §2.10.

Convertit `==Nom==` en `[[Nom]]`, et `[[cible|Nom]]` quand le nom est un
homonyme dont il faut désigner le porteur.

## Les zones qu'il ne touche jamais

L'ordre est celui du tokeniseur du pipeline, et c'est ce qui rend l'opération
sûre :

- **le niveau 3** — `(*Cham* / חָם)`. Le nom y est déjà porté ; le baliser une
  seconde fois ferait deux signaux pour une information (§2.5) ;
- **l'intérieur d'une translittération en italique** — `*Eretz Cham*`. Le §2.5
  écarte explicitement ces zones, et la conversion y produit en plus une
  **rupture de balisage** : `]]` suivi du `*` de fermeture se lit comme le `]*`
  d'une fin de glose, et la glose entière se casse. Constaté le 29 août 2026 sur
  `bereshit-9.md`, où le contrôle a rendu deux marqueurs déséquilibrés ;
- **les intraduisibles** — `**Shem**` reste un intraduisible. C'est ce qui règle
  l'homographie sans avoir à la deviner.

## Ce qu'il ne décide pas

Les homonymes. `Shem` le fils de Noach et `**Shem**` l'acte d'existence, `Adam`
le personnage et le générique : la casse ne les sépare pas, et le §2.5 bis
réserve cet arbitrage à l'auteur. Le script prend une table explicite et ne
devine rien.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

from vault_trees import DRAFTS, IN_WRITING, LOCKED, is_under

# Les homonymes, et le porteur que chaque occurrence désigne dans ce fichier.
# Rien ici n'est déduit : la table est écrite à la main, unité par unité.
HOMONYMES = {
    "Lamekh": "Lamekh-fils-de-Metoushelach",
    "Chanokh": "Chanokh-qui-marche-avec-Elohim",
    "Shem": "Shem-fils-de-Noach",
    "Mechouyaël": "Mechouyael",
    "Metoushaël": "Metoushael",
    # Un même porteur, deux **Shem** — la reformulation covenantale de
    # *Bereshit* 17. Les deux mènent à la même fiche, qui raconte le passage.
    "Sarai": "Sarai",
    "Sarah": "Sarai",
    "Avram": "Avraham",
}

# Un nom propre commence par une capitale. Ce qui suit est de l'apparat, pas un
# nom — le §2.5 bis les garde en accentuation.
APPARAT = ("Candidat", "Premier", "Avertissement", "Décision", "Version")


def lemmes_du_glossaire() -> set[str]:
    """Les intraduisibles déjà déclarés — ils ne sont jamais des Shemot.

    Les pieds de page portent leurs décisions terminologiques en têtes de puce
    accentuées : `==El Shaddai==`, `==Milah==`, `==Orlah==`, `==Karet==`. Ce
    sont des **intraduisibles** ou des rendus, pas des noms propres — mais ils
    commencent par une capitale, et un script qui ne regarde que la casse les
    convertit. C'est arrivé deux fois, sur *Bereshit* 16 et 17.

    La parade n'est pas une liste à tenir à la main, qui se périmerait : c'est
    de **demander au glossaire**. Un mot qui a déjà une entrée au §3 relève de
    la couche des intraduisibles, et le §2.10 dit que les deux couches ne se
    recouvrent pas.
    """
    # **La source est le §2.5, pas le dossier `lexique/`.** Celui-ci contient
    # désormais les deux couches — les fiches d'intraduisibles *et* celles des
    # Shemot —, et l'interroger reviendrait à exclure tous les noms propres,
    # c'est-à-dire exactement ce qu'on veut convertir. Éprouvé : `==Noach==`
    # cessait d'être converti dès que sa fiche existait.
    claude = Path(__file__).resolve().parent.parent / "CLAUDE.md"
    if not claude.exists():
        return set()
    texte = claude.read_text(encoding="utf-8")
    connus = set()
    for m in re.finditer(r"`\*\*([^*`]+)\*\*`", texte):
        forme = m.group(1).strip().lower()
        connus.add(forme)
        connus.add(forme.replace("'", ""))
    return connus


def zones_protegees(texte: str) -> list[tuple[int, int]]:
    """Les intervalles où la conversion ne doit pas entrer."""
    zones = []
    # le niveau 3
    zones += [(m.start(), m.end())
              for m in re.finditer(r"\(\*[^*]+\*\s*/\s*[^)]*\)", texte)]
    # une translittération en italique — `*Eretz Cham*`.
    #
    # Le motif doit exclure l'**ouverture de glose** `*[`, sans quoi il avale la
    # glose entière et protège des noms qui, eux, doivent être convertis : le
    # §2.10 s'applique dans les gloses. Une translittération ne contient donc ni
    # crochet, ni `[`, et reste courte.
    #
    # Et l'ouverture ne doit pas non plus suivre un `]` : le `*` qui **ferme**
    # une glose — `]*` — se laisse sinon apparier avec le `*` suivant, et tout
    # ce qui les sépare passe pour une italique. Sur `bereshit-10.md`, où chaque
    # nom est suivi d'un niveau 3, ce seul oubli a protégé **72 occurrences**
    # sur 409 — silencieusement, puisqu'un nom non converti ne lève rien.
    zones += [(m.start(), m.end())
              for m in re.finditer(r"(?<![*\]])\*(?!\[)[^*\n\[\]]{1,40}\*(?!\*)", texte)]
    # les intraduisibles
    zones += [(m.start(), m.end()) for m in re.finditer(r"\*\*[^*\n]+\*\*", texte)]
    return zones


def porter(chemin: Path, homonymes: dict[str, str] | None = None) -> int:
    texte = chemin.read_text(encoding="utf-8")
    table = {**HOMONYMES, **(homonymes or {})}
    glossaire = lemmes_du_glossaire()
    protege = zones_protegees(texte)

    def dans_zone(i: int) -> bool:
        return any(a <= i < b for a, b in protege)

    # On remplace de la fin vers le début : les indices des zones restent bons.
    faits = 0
    for m in reversed(list(re.finditer(r"==([^=\n]{2,32})==", texte))):
        nom = m.group(1)
        if not nom[:1].isupper() or nom.startswith(APPARAT) or nom.startswith(("«", "*")):
            continue
        # Un intraduisible déjà déclaré n'est pas un Shem — voir ci-dessus.
        if nom.lower() in glossaire or nom.lower().replace("'", "") in glossaire:
            continue
        if dans_zone(m.start()):
            continue
        cible = table.get(nom)
        lien = f"[[{cible}|{nom}]]" if cible else f"[[{nom}]]"
        # **Deux collisions de balisage à refuser.** Un lien collé à un `*`
        # produit une séquence que le tokeniseur lit autrement :
        #
        #   `*[[Nom]] …*`  →  `*[` ouvre une **glose**, jamais refermée ;
        #   `*… [[Nom]]*`  →  `]]*` se lit `]*`, une glose se **ferme** ici.
        #
        # Les deux cassent la ligne entière, et le contrôle ne les voit qu'après
        # coup. Constaté deux fois — `bereshit-9.md` puis
        # `toledot-adam-ve-chavah-0-intro.md`, où un nom ouvrait une italique.
        avant = texte[m.start() - 1 : m.start()]
        apres = texte[m.end() : m.end() + 1]
        if avant == "*" or apres == "*":
            continue
        texte = texte[: m.start()] + lien + texte[m.end() :]
        faits += 1

    chemin.write_text(texte, encoding="utf-8")
    return faits


def main() -> int:
    if len(sys.argv) < 2:
        print("usage : porter-les-shemot.py <unité.md> [...]")
        return 2
    for arg in sys.argv[1:]:
        for chemin in Path(".").rglob(arg if arg.endswith(".md") else f"{arg}.md"):
            if not is_under(chemin, LOCKED + DRAFTS + IN_WRITING):
                continue
            print(f"  {chemin.name:<32} {porter(chemin):>4} conversions")
    return 0


if __name__ == "__main__":
    sys.exit(main())
