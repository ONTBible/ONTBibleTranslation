#!/usr/bin/env python3
"""Relever les blancs du scribe — petuḥot et setumot — du témoin hébreu.

    ./scripts/import-scribal-breaks.py --repo <clone de morphhb>

Le témoin `sources/he-wlc/` vient de morphhb par
`importer-les-textes-sources.py`, qui ne garde que les `<w>` et les `<note>`.
Les `<seg type="x-pe">` et `<seg type="x-samekh">` tombaient : le blanc qu'un
scribe laisse pour ouvrir une section, *petuḥah* (la ligne s'arrête) ou
*setumah* (un espace au milieu de la ligne). C'est la division native du texte,
celle qui donne son nom à la **parashah** (§2.3 du CLAUDE.md).

Ce script les relève au **même commit amont** que le témoin — il refuse un
clone qui n'y est pas — et les écrit à part, dans
`sources/he-wlc/scribal-breaks.json`. Les fichiers du témoin ne bougent pas : le
manifeste ne déclare pas ce fichier, et `sources.rs` n'émet que ce qu'il
déclare. C'est un outil de travail pour découper la lecture en paragraphes,
décision de l'auteur du 16 décembre 2026 (les blancs du scribe, plus des
paragraphes de sens), pas une couche pour le lecteur.

Un blanc peut tomber **au milieu d'un verset** (1 Ch 1:34, par exemple) : la
position se donne donc en mots, `words_before`, et non par un drapeau de fin de
verset.
"""
import argparse
import json
import pathlib
import subprocess
import sys
import xml.etree.ElementTree as ET

VAULT = pathlib.Path(__file__).resolve().parent.parent
MANIFEST = VAULT / "sources" / "MANIFEST.json"
OUTPUT = VAULT / "sources" / "he-wlc" / "scribal-breaks.json"
BREAK_KINDS = {"x-pe": "pe", "x-samekh": "samekh"}


def scan_book(xml_path: pathlib.Path) -> list[dict]:
    """Les blancs d'un livre, dans l'ordre du texte."""
    root = ET.parse(xml_path).getroot()
    # Le namespace OSIS se lit sur la racine, comme dans l'importeur du témoin.
    ns = root.tag.split("}")[0] + "}" if root.tag.startswith("{") else ""
    breaks = []
    for verse in root.iter(f"{ns}verse"):
        _, chapter, number = verse.get("osisID").split(".")
        words_before = 0
        for child in verse:
            tag = child.tag.removeprefix(ns)
            if tag == "w":
                words_before += 1
            elif tag == "seg" and child.get("type") in BREAK_KINDS:
                breaks.append({
                    "c": int(chapter),
                    "v": int(number),
                    "words_before": words_before,
                    "verse_words": None,  # rempli après le parcours du verset
                    "kind": BREAK_KINDS[child.get("type")],
                })
        for entry in breaks:
            if entry["verse_words"] is None:
                entry["verse_words"] = words_before
    return breaks


def upstream_commit(repo: pathlib.Path) -> str:
    return subprocess.run(["git", "-C", str(repo), "rev-parse", "HEAD"],
                          capture_output=True, text=True, check=True).stdout.strip()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo", type=pathlib.Path, required=True,
                        help="clone de morphhb, au commit déclaré par le manifeste")
    args = parser.parse_args()

    source = json.loads(MANIFEST.read_text(encoding="utf-8"))["sources"]["he-wlc"]
    expected = source["commit_amont"]
    found = upstream_commit(args.repo)
    if found != expected:
        print(f"Le clone est à {found}, le témoin à {expected}. "
              f"Relever ailleurs donnerait des blancs d'un autre texte.", file=sys.stderr)
        return 1

    books = {}
    for book in source["livres"]:
        xml_path = args.repo / "wlc" / f"{book}.xml"
        if not xml_path.is_file():
            print(f"{xml_path} : absent.", file=sys.stderr)
            return 1
        books[book] = scan_book(xml_path)

    totals = {"pe": 0, "samekh": 0}
    for breaks in books.values():
        for entry in breaks:
            totals[entry["kind"]] += 1

    document = {
        "schema": 1,
        "upstream_repo": source["depot_amont"],
        "upstream_commit": expected,
        "attribution": "Westminster Leningrad Codex (domaine public), "
                       "balisage OSIS d'Open Scriptures (morphhb).",
        "totals": totals,
        "books": books,
    }
    OUTPUT.write_text(json.dumps(document, ensure_ascii=False, indent=1) + "\n",
                      encoding="utf-8")
    print(f"{OUTPUT.relative_to(VAULT)} : {totals['pe']} petuḥot, "
          f"{totals['samekh']} setumot, {len(books)} livres.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
