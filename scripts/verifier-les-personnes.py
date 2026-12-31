#!/usr/bin/env python3
"""La carte des personnes tient-elle ? `sources/personnes/he-wlc/<Livre>.json`

Pour chaque verset hébreu, une liste alignée sur les mots du témoin : la clé de
la fiche de la personne nommée, ou `null`. Ce contrôle refuse une clé sans
fiche, un verset inconnu, une liste d'une autre longueur que le verset, et deux
fiches dont le nom ne diffère que par la casse : sur APFS, `Malkah.md` et
`malkah.md` sont un seul fichier. Il refuse aussi une fiche qui prend l'ancienne adresse
d'une autre : `ʿAnav`, la ville, recevait les vieux liens de `ʿanav`, l'humble.
"""
import json
import pathlib
import sys
import unicodedata
from collections import defaultdict

VAULT = pathlib.Path(__file__).resolve().parent.parent
PEOPLE = VAULT / "sources/personnes/he-wlc"
WITNESS = VAULT / "sources/he-wlc"
RENAMED = VAULT / "context/renommages-de-la-graphie.json"


def nfc(text):
    return unicodedata.normalize("NFC", text)


def entry_keys():
    return {nfc(path.stem) for path in (VAULT / "lexique").glob("*.md")}


def word_counts(book):
    counts = {}
    for line in (WITNESS / f"{book}.jsonl").read_text("utf-8").splitlines():
        verse = json.loads(line)
        counts[verse["ref"]] = len(verse["w"])
    return counts


def map_errors(keys):
    for path in sorted(PEOPLE.glob("*.json")):
        counts = word_counts(path.stem)
        for ref, people in json.loads(path.read_text("utf-8")).items():
            if ref not in counts:
                yield f"{ref} : verset inconnu du témoin"
            elif len(people) != counts[ref]:
                yield f"{ref} : {len(people)} places pour {counts[ref]} mots"
            for key in people:
                if key and nfc(key) not in keys:
                    yield f"{ref} : « {key} » n'a pas de fiche"


def twin_errors(keys):
    twins = defaultdict(set)
    for key in keys:
        twins[key.casefold()].add(key)
    for group in twins.values():
        if len(group) > 1:
            yield "même clé à la casse près : " + ", ".join(sorted(group))


def retired_address_errors(keys):
    by_address = {key.casefold().replace(" ", "-"): key for key in keys}
    for renamed in json.loads(RENAMED.read_text("utf-8"))["lexicon"]:
        taker = by_address.get(nfc(renamed["from"]).casefold())
        if taker:
            yield f"« {taker} » prend l'ancienne adresse de « {renamed['to']} »"


def main():
    keys = entry_keys()
    errors = [*map_errors(keys), *twin_errors(keys), *retired_address_errors(keys)]
    print(*errors, sep="\n", end="\n" if errors else "")
    print(f"personnes : {len(errors)} erreur(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
