#!/usr/bin/env python3
"""Un texte en draft ou en locked ne porte plus ses notes de fin.

    python3 scripts/end_notes.py                                   contrôle
    python3 scripts/end_notes.py --strip FICHIER… --archive DOSSIER --state locked

Décision de l'auteur du 30 décembre 2026. Les notes servent à écrire : elles
restent en in-writing, et partent quand le texte passe en draft ou en locked.
Ce qui relie le texte au corpus reste (« Ce que la ḥuqqāh engage dans le
corpus », « Ancrages », « Parallèles bibliques »), comme la ligne d'état.

`--archive` garde d'abord la copie complète, sous `<id>/<date>-<état>.md`. Le
dossier est dans le dépôt privé : une note d'atelier peut nommer ce qui n'est
pas public.
"""
import argparse
import re
import sys
from datetime import date
from pathlib import Path

from vault_trees import DRAFTS, LOCKED

ROOT = Path(__file__).resolve().parent.parent
PUBLISHED = (*LOCKED, *DRAFTS, "huqqot/locked", "huqqot/drafts", "huqqot/brouillons")
NOTES_SECTION = re.compile(r"^#{2,3} Notes\b.*?(?=^#{1,3} |^---$|\Z)", re.M | re.S)
RULE = "\n---\n"
STATUS = re.compile(r"version|verrouill|à valider", re.I)


def without_end_notes(text, is_introduction=False):
    text = NOTES_SECTION.sub("", text)
    text = re.sub(r"^---\n\n+(?=---$)", "", text, flags=re.M)
    body, rule, footer = text.rpartition(RULE)
    # Le dernier filet d'une introduction peut ouvrir ses sections, non un pied.
    if not rule or is_introduction:
        return text
    lines = footer.strip().split("\n")
    return f"{body}{rule}\n{lines[0]}\n" if STATUS.search(lines[0]) else text


def stripped(path):
    return without_end_notes(path.read_text(encoding="utf-8"), "-0-intro" in path.stem)


def check():
    offenders = [
        path.relative_to(ROOT)
        for folder in PUBLISHED
        for path in sorted((ROOT / folder).rglob("*.md"))
        if stripped(path).strip() != path.read_text(encoding="utf-8").strip()
    ]
    if offenders:
        print("Notes de fin dans un texte en draft ou en locked, à archiver puis retirer :")
        print(*offenders, sep="\n")
        return 1
    print("Aucune note de fin dans les textes en draft ou en locked.")
    return 0


def archive_then_strip(paths, archive, state):
    for path in paths:
        text = path.read_text(encoding="utf-8")
        copy = archive / path.stem / f"{date.today().isoformat()}-{state}.md"
        if copy.exists() and copy.read_text(encoding="utf-8") != text:
            sys.exit(f"{copy} existe déjà et diffère : rien n'est retiré de {path}")
        copy.parent.mkdir(parents=True, exist_ok=True)
        copy.write_text(text, encoding="utf-8")
        path.write_text(stripped(path), encoding="utf-8")
        print(f"{path.stem} → {copy}")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--strip", nargs="+", type=Path, metavar="FICHIER")
    parser.add_argument("--archive", type=Path, metavar="DOSSIER")
    parser.add_argument("--state", choices=("drafts", "locked"))
    args = parser.parse_args()
    if not args.strip:
        sys.exit(check())
    if not args.archive or not args.state:
        parser.error("--strip demande --archive et --state : les notes se gardent avant d'être retirées")
    archive_then_strip(args.strip, args.archive, args.state)


if __name__ == "__main__":
    main()
