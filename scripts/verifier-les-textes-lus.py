#!/usr/bin/env python3
"""Refuse les renvois à nos règles internes dans ce qu'un lecteur lit.

    python3 scripts/verifier-les-textes-lus.py

Un « (§2.12) » ne dit rien à qui lit l'app : c'est un numéro de `CLAUDE.md`.
Décision de l'auteur du 23 décembre 2026.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
READ = ("locked", "brouillons", "in-writing", "huqqot", "lexique")
INTERNAL = re.compile(r"§\s?[\dA-Z]|CLAUDE\.md|qui est la règle générale")


def main():
    found = [
        f"{path.relative_to(ROOT)}:{number}: {line[max(0, m.start() - 40) : m.end() + 40]}"
        for folder in READ
        for path in sorted((ROOT / folder).rglob("*.md"))
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1)
        for m in INTERNAL.finditer(line)
    ]
    if found:
        print("Un lecteur verrait nos règles internes. Dire ce que la règle dit :")
        print(*found, sep="\n")
        sys.exit(1)
    print("Aucun renvoi interne dans les textes lus.")


if __name__ == "__main__":
    main()
