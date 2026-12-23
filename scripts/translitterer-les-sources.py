#!/usr/bin/env python3
"""Écrit la translittération de chaque mot du texte hébreu, verset par verset.

    python3 scripts/translitterer-les-sources.py            réécrit les tables
    python3 scripts/translitterer-les-sources.py --verifier  échoue si une table est périmée

Une entrée par mot de `sources/he-wlc/<Livre>.jsonl`, dans le même ordre : la
place du mot est la clé. Une table « forme → translittération » ne suffirait
pas : l'accent change parfois la lecture d'une même graphie.

`null` : le mot est écrit sans points (ketiv), on ne devine pas ses voyelles.
"""

from __future__ import annotations

import json
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import translitterer as T

ROOT = Path(__file__).resolve().parent.parent
WITNESS = ROOT / "sources" / "he-wlc"
TABLES = ROOT / "sources" / "translitterations" / "he-wlc"
BOOKS = tuple(sorted(path.stem for path in WITNESS.glob("*.jsonl")))

# Les emplois où אלהים, אל, אלוה et אלה disent les dieux d'un autre, ou « un dieu » :
# {verset: [place du mot]}. La minuscule est celle du §2.5 ; la liste a été relue
# emploi par emploi, aucune forme ne permet de la déduire.
FOREIGN_GODS = json.loads((ROOT / "scripts" / "foreign-gods.json").read_text(encoding="utf-8"))

REFAIM_LEMMAS = {"7497 a", "7497 b"}


def transliterate_word(word: dict, ref: str, place: int, last_in_verse: bool) -> str | None:
    text = unicodedata.normalize("NFC", word["t"])
    if not any(ch in T.VOWEL_POINTS or ch == T.DAGESH for ch in text):   # הוּא n'a que son shuruq
        return None
    if last_in_verse and T.METEG in text:
        k = text.rindex(T.METEG)
        text = text[:k] + T.SILLUQ + text[k + 1:]
    tags = word.get("oshb") or {}
    whole_morph = tags.get("morph", "")
    prefixes, proper, lemma, morph, suffix = T._segments(
        unicodedata.normalize("NFC", tags.get("seg", "")), whole_morph, tags.get("lem", ""))
    if lemma in T.TETRAGRAM_LEMMAS:
        read = T._transliterate_segmented(text, prefixes, True, False, lemma).text
        return (read.rsplit("-", 1)[0] + "-" if prefixes else "") + "YHWH"
    divine = lemma in T.DIVINE_LEMMAS and place not in FOREIGN_GODS.get(ref, ())
    # hā-ʾĔmořī, ha-Yəvūsī ; mais řəfāʾīm, catégorie d'êtres, garde sa minuscule (§2.5)
    named = (proper or morph.startswith("Ng")) and lemma not in REFAIM_LEMMAS
    return T._transliterate_segmented(text, prefixes, True, named or divine, lemma, morph, suffix,
                                      bare_preposition=T._ends_with_bare_preposition(whole_morph, prefixes)).text


def table_of(book: str) -> str:
    lines = []
    for raw in (WITNESS / f"{book}.jsonl").read_text(encoding="utf-8").splitlines():
        verse = json.loads(raw)
        words = verse["w"]
        read = [transliterate_word(w, verse["ref"], i, i == len(words) - 1) for i, w in enumerate(words)]
        lines.append(f'{json.dumps(verse["ref"])}: {json.dumps(read, ensure_ascii=False)}')
    return "{\n" + ",\n".join(lines) + "\n}\n"


def main() -> int:
    check = "--verifier" in sys.argv[1:]
    stale = []
    for book in BOOKS:
        path, table = TABLES / f"{book}.json", table_of(book)
        if check:
            if not path.exists() or path.read_text(encoding="utf-8") != table:
                stale.append(path.relative_to(ROOT).as_posix())
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(table, encoding="utf-8")
            print(f"  écrit : {path.relative_to(ROOT)}")
    for path in stale:
        print(f"périmée : {path} — relancer scripts/translitterer-les-sources.py", file=sys.stderr)
    return 1 if stale else 0


if __name__ == "__main__":
    sys.exit(main())
