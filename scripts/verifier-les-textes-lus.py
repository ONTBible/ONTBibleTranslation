#!/usr/bin/env python3
"""Refuse dans ce qu'un lecteur lit : nos règles internes, un lien coupé par un
tableau, et un rendu de glossaire resté dans une ancienne graphie.

    python3 scripts/verifier-les-textes-lus.py

Un « (§2.12) » ne dit rien à qui lit l'app : c'est un numéro de `CLAUDE.md`.
Décision de l'auteur du 23 décembre 2026.
"""
import re
import sys
from pathlib import Path

from vault_trees import DRAFTS, IN_WRITING, LOCKED

ROOT = Path(__file__).resolve().parent.parent
READ = LOCKED + DRAFTS + IN_WRITING + ("huqqot", "lexique")
INTERNAL = re.compile(r"§\s?[\dA-Z]|CLAUDE\.md|qui est la règle générale")
# Le pipeline découpe une ligne de tableau à chaque `|` : `[[Clé|Nom]]` y sort en
# crochets bruts. Vu sur ontbible.com le 23 décembre 2026.
LINK_CUT_BY_TABLE = re.compile(r"^\|.*\[\[[^\]]*\|")
NESTED_EMPHASIS = re.compile(r"====")
GLOSSARY_ROW = re.compile(r"^\|[^|]*[\u05d0-\u05ea][^|]*\|([^|]+)\|([^|]+)\|")


def report(message, found):
    if found:
        print(message)
        print(*found, sep="\n")
    return bool(found)


def stale_renderings():
    """Le lexique affiche le rendu sous le titre de la fiche quand ils diffèrent."""
    stale = []
    for line in (ROOT / "CLAUDE.md").read_text(encoding="utf-8").splitlines():
        row = GLOSSARY_ROW.match(line)
        if not row:
            continue
        lemmas = [cell.strip(" *") for cell in row[1].split("/")]
        for lemma, rendering in zip(lemmas, row[2].split("/")):
            sheet = ROOT / "lexique" / f"{lemma.replace(' ', '-')}.md"
            untranslated = re.fullmatch(r"\s*\*\*(.+)\*\*\s*", rendering)
            if not untranslated or not sheet.exists():
                continue
            title = sheet.read_text(encoding="utf-8").splitlines()[0].removeprefix("# ").strip()
            if untranslated[1] != title:
                stale.append(f"{lemma} : « {untranslated[1]} », la fiche dit « {title} »")
    return stale


def matches(pattern):
    return [
        f"{path.relative_to(ROOT)}:{number}: {line[max(0, m.start() - 40) : m.end() + 40]}"
        for folder in READ
        for path in sorted((ROOT / folder).rglob("*.md"))
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1)
        for m in pattern.finditer(line)
    ]


def main():
    failures = [
        report("Un lecteur verrait nos règles internes. Dire ce que la règle dit :", matches(INTERNAL)),
        report("Un lien à barre dans un tableau : écrire le nom seul :", matches(LINK_CUT_BY_TABLE)),
        report("Une accentuation dans une autre, ses `==` s'affichent :", matches(NESTED_EMPHASIS)),
        report("Rendus du glossaire (CLAUDE.md, §3) à aligner sur la fiche :", stale_renderings()),
    ]
    if any(failures):
        sys.exit(1)
    print("Aucun renvoi interne dans les textes lus.")


if __name__ == "__main__":
    main()
