#!/usr/bin/env python3
"""Écrire le bet sans dagesh `v` et non plus `ḇ` — décision de l'auteur du
16 décembre 2026, l'après-midi (§2.9, réforme, règle 2).

    python3 scripts/convert-bet-to-v.py                    l'essai : ce qui changerait
    python3 scripts/convert-bet-to-v.py --apply            écrit, et renomme les fiches
    python3 scripts/convert-bet-to-v.py --apply --root ARBRE   un autre arbre (le privé)

Le `ḇ` n'a jamais rendu qu'une seule lettre, le ב sans dagesh : le remplacer
par `v` ne demande aucune lecture de l'hébreu. Le vav s'écrit `w` depuis la
réforme, donc un `v` ne peut pas se confondre avec lui.

Ce qui n'est pas touché, et pourquoi :
- les journaux et les propositions (`SYNCHRONISATION*.md`, `PROPOSITIONS.md`,
  `JOURNAL*.md`) : ils racontent ce qui a été fait, avec la graphie du jour ;
- `context/chantier-de-la-graphie.md` et l'outil de la réforme
  (`reformer-la-graphie.py`, ses tests et ses corrections) : l'histoire de la
  réforme du matin ;
- ce qui se réengendre (`DECISIONS.md`, `passages/`) : on le réengendre ;
- `knowledge/` : la base de connaissances a sa session ; seuls ses chemins de
  fiches suivent les renommages ;
- dans `CLAUDE.md` et `README.md`, un `ḇ` isolé (`ḇ` cité comme lettre) et la
  section « Le `ḇ` est décidé et il attend l'app » : ce sont des récits de
  décision, réécrits à la main.
"""

import argparse
import json
import pathlib
import re
import subprocess
import sys
import unicodedata

SKIP_FILES = {
    "SYNCHRONISATION.md", "SYNCHRONISATION-locale.md", "PROPOSITIONS.md",
    "DECISIONS.md", "JOURNAL-PRIVE.md",
    "context/chantier-de-la-graphie.md", "context/renommages-de-la-graphie.json",
    "scripts/reformer-la-graphie.py", "scripts/test_reformer_la_graphie.py",
    "scripts/corrections-expertes.json", "scripts/convert-bet-to-v.py",
}
SKIP_DIRS = ("passages/", "sessions/", "knowledge/", "utilities/", ".git/")
WORD_INTERNAL_ONLY = {"CLAUDE.md", "README.md"}
PROTECTED_SECTION = "#### Le `ḇ` est décidé et il attend l'app"

# Phrases de prononciation qui expliquaient le trait souscrit : elles deviennent
# fausses, on les réécrit avant le remplacement lettre à lettre.
SENTENCES = [
    ("Le *ḇ* est un ==bet sans dagesh== — ==la même lettre que le *b*==, le **ב**, "
     "avec ou sans un point à l'intérieur. Le trait souscrit, sous le *ḇ*, signale "
     "==le son *v*== : sans lui, on lirait un *b*. Et c'est ==notre *v*==, celui de "
     "« vase ». Si l'ONT ne l'écrit pas simplement *v*, c'est pour que la lettre se "
     "voie : un bet, et non un vav, qui s'écrit *w*.",
     "Le *v* est un ==bet sans dagesh== — ==la même lettre que le *b*==, le **ב**, "
     "avec ou sans un point à l'intérieur. C'est ==notre *v*==, celui de « vase ». "
     "Et c'est toujours un bet : le vav, lui, s'écrit *w*."),
    ("Le *ḇ* est un ==bet sans dagesh== — ==la même lettre que le *b*==, le **ב**, "
     "avec ou sans un point à l'intérieur. Le trait souscrit, sous le *ḇ*, signale "
     "==le son *v*== : sans lui, on lirait un *b*. Si l'ONT ne l'écrit pas simplement "
     "*v*, c'est pour que la lettre se voie : un bet, et non un vav, qui s'écrit *w*.",
     "Le *v* est un ==bet sans dagesh== — ==la même lettre que le *b*==, le **ב**, "
     "avec ou sans un point à l'intérieur. Et c'est toujours un bet : le vav, lui, "
     "s'écrit *w*."),
    (" ; le trait souscrit signale ==le son *v*==", ""),
    (" — le trait souscrit signale ==le son *v*== —,", ","),
    (" : le trait souscrit signale ==le son *v*==.", "."),
    (", et le trait souscrit le signale.", "."),
    (" — un *b* qui s'est ouvert ; le trait souscrit signale ce son *v*.",
     " — un *b* qui s'est ouvert : le son *v*."),
    (", et le trait souscrit signale ==le son `v`==.", ", qui se dit ==`v`==."),
    (", le bet sans dagesh, que signale le trait souscrit —", ", le bet sans dagesh —"),
]

def is_letter(ch):
    return bool(ch) and unicodedata.category(ch)[0] in "LM"


def to_v(text, word_internal_only=False):
    """Replace ḇ/Ḇ by v/V; optionally only where the letter sits inside a word."""
    out = []
    for i, ch in enumerate(text):
        if ch in "ḇḆ":
            inside = is_letter(text[i - 1] if i else "") or is_letter(text[i + 1] if i + 1 < len(text) else "")
            if word_internal_only and not inside:
                out.append(ch)
                continue
            out.append("v" if ch == "ḇ" else "V")
        else:
            out.append(ch)
    return "".join(out)


def convert(rel, text):
    for old, new in SENTENCES:
        text = text.replace(old, new)
    if rel not in WORD_INTERNAL_ONLY:
        return to_v(text)
    if PROTECTED_SECTION in text:
        start = text.index(PROTECTED_SECTION)
        end = text.find("\n#### ", start + len(PROTECTED_SECTION))
        end = len(text) if end < 0 else end
        return to_v(text[:start], True) + text[start:end] + to_v(text[end:], True)
    return to_v(text, True)


def tracked_files(root):
    out = subprocess.run(["git", "-C", str(root), "-c", "core.quotepath=off", "ls-files", "-z"],
                         capture_output=True, check=True).stdout.decode().split("\0")
    return [f for f in out if f]


def key(stem):
    return unicodedata.normalize("NFC", stem).lower()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--rename-table", help="met à jour cette table de renommages (JSON du vault)")
    args = ap.parse_args()
    root = pathlib.Path(args.root).resolve()

    changed, letters = [], 0
    for rel in tracked_files(root):
        if rel in SKIP_FILES or rel.startswith(SKIP_DIRS):
            continue
        path = root / rel
        try:
            text = path.read_text()
        except (UnicodeDecodeError, IsADirectoryError, FileNotFoundError):
            continue
        if "ḇ" not in text and "Ḇ" not in text:
            continue
        new = convert(rel, text)
        if new != text:
            letters += sum(text.count(c) - new.count(c) for c in "ḇḆ")
            changed.append(rel)
            if args.apply:
                path.write_text(new)

    renames = []
    for path in sorted((root / "lexique").glob("*.md")):
        stem = unicodedata.normalize("NFC", path.stem)
        if "ḇ" in stem or "Ḇ" in stem:
            new_stem = to_v(stem)
            target = path.with_name(new_stem + ".md")
            if target.exists():
                sys.exit(f"collision : {stem} → {new_stem} existe déjà")
            renames.append((stem, new_stem))
            if args.apply:
                subprocess.run(["git", "-C", str(root), "mv", str(path), str(target)], check=True)

    if args.apply:
        contents = root / "knowledge" / "contenus.json"
        if contents.exists():
            text = contents.read_text()
            for old, new in renames:
                text = text.replace(f"lexique/{old}.md", f"lexique/{new}.md")
            contents.write_text(text)

    if args.rename_table:
        table_path = root / args.rename_table
        table = json.loads(table_path.read_text())
        pairs = {}
        for p in table["lexicon"]:
            pairs[p["from"]] = to_v(p["to"])
        for old, new in renames:
            pairs[key(old)] = key(new)
        pairs = {f: t for f, t in pairs.items() if f != t}
        # Une cible doit être finale : aucune ne doit être elle-même une source.
        for f, t in pairs.items():
            if t in pairs:
                sys.exit(f"chaîne de renommage : {f} → {t} → {pairs[t]}")
        table["lexicon"] = [{"from": f, "to": t} for f, t in sorted(pairs.items())]
        if args.apply:
            table_path.write_text(json.dumps(table, ensure_ascii=False, indent=2) + "\n")
        print(f"table : {len(table['lexicon'])} paires")

    print(f"{len(changed)} fichiers, {letters} lettres ; {len(renames)} fiches renommées"
          + ("" if args.apply else " (essai, rien d'écrit)"))


if __name__ == "__main__":
    main()
