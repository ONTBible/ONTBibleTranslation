#!/usr/bin/env python3
"""Majuscule du nom de Dieu dans les noms qui le portent : ŘāfāʾÉl, YəshaʿYāhū.

    python3 scripts/theophoric.py              montre ce qui changerait
    python3 scripts/theophoric.py --ecrire     réécrit les textes et les fiches
    python3 scripts/theophoric.py --verifier   échoue si un nom garde l'ancienne casse

Décision de Gloire du 1er janvier 2027 (CLAUDE.md, §2.10). Une finale ne prouve
rien : ʾAyyāh est le faucon, Mōʾăviyyāh la Moabite. Les noms que la finale
désignerait à tort, et ceux dont on ne sait pas s'ils portent ʾÉl ou YHWH, sont
dans `theophoric-exceptions.json`, avec leur numéro de Strong et la raison.
"""
from __future__ import annotations

import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXCEPTIONS = json.loads((Path(__file__).resolve().parent / "theophoric-exceptions.json").read_text(encoding="utf-8"))
EXCLUDED_FORMS = {form for entry in EXCEPTIONS for form in entry["formes"]}
EXCLUDED_LEMMAS = {lemma for entry in EXCEPTIONS for lemma in entry["strong"]}

READ_TREES = ("corpus", "lexique", "huqqot")
READ_FILES = ("corpus-order.md", "context/mises-a-jour-du-corpus.json")

WORD = re.compile(r"[\wʾʿ]+")
SUFFIX = r"(?=(?:ī|īm|īth|ith|āh)?$)"
EL_SOUNDED = re.compile(r"(?<=.)ʾ([éè])l" + SUFFIX)
EL_SILENT_ALEF = re.compile(r"(?<=.)([éè])ʾl" + SUFFIX)
YAH_FINAL = re.compile(r"(?<=.)(yy|y)(?=āh(?:ū)?$)")
YAH_INSIDE = re.compile(r"(?<=^ʾÈl)y(?=ə?hō|ō)")


def capitalize_divine_name(word: str) -> str:
    """Un seul mot ; rendu tel quel s'il n'est pas un nom qui porte ʾÉl ou YHWH."""
    if word in EXCLUDED_FORMS or not word.lstrip("ʾʿ")[:1].isupper():
        return word
    word = EL_SOUNDED.sub(lambda m: "ʾ" + m[1].upper() + "l", word)
    word = EL_SILENT_ALEF.sub(lambda m: m[1].upper() + "ʾl", word)
    word = YAH_FINAL.sub(lambda m: m[1].upper(), word)
    return YAH_INSIDE.sub("Y", word)


def capitalize_in_text(text: str) -> str:
    return WORD.sub(lambda m: capitalize_divine_name(m[0]), text)


def capitalize_proper_noun(text: str, lemma: str | None) -> str:
    """Pour le générateur : le témoin donne le lemme, qui vaut mieux que la forme."""
    return text if lemma in EXCLUDED_LEMMAS else capitalize_in_text(text)


def read_files(root: Path = ROOT):
    for tree in READ_TREES:
        yield from sorted((root / tree).rglob("*.md"))
    yield from (root / name for name in READ_FILES if (root / name).exists())


def main() -> int:
    write, check = "--ecrire" in sys.argv[1:], "--verifier" in sys.argv[1:]
    occurrences = files = 0
    for path in read_files():
        before = path.read_text(encoding="utf-8")
        text = unicodedata.normalize("NFC", before)
        after = capitalize_in_text(text)
        if after == text:
            continue
        changed = sum(a != b for a, b in zip(WORD.findall(text), WORD.findall(after)))
        occurrences, files = occurrences + changed, files + 1
        if check:
            print(f"ancienne casse : {path.relative_to(ROOT)} ({changed})", file=sys.stderr)
        elif write:
            path.write_text(after, encoding="utf-8")
    print(f"{occurrences} noms dans {files} fichiers" + (" réécrits" if write else " à réécrire" if not check else ""))
    return 1 if check and files else 0


if __name__ == "__main__":
    sys.exit(main())
