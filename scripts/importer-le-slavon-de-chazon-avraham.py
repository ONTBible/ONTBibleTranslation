#!/usr/bin/env python3
"""Importe le slavon du *Ḥăzōn ʾAvřāhām*, ses deux recensions.

    ./scripts/importer-le-slavon-de-chazon-avraham.py

Le livre ne nous est parvenu qu'en slavon d'église, traduit d'un grec perdu.
Gloire demande depuis le 31 décembre 2026 que tout texte dont un livre se sert
soit récupéré dans sa langue ; aucune édition libre n'existait sous une forme
lisible par une machine. L'ONT a donc transcrit celle de Nikolaï Tikhonravov
(Saint-Pétersbourg, 1863, domaine public), d'après les images de la Bibliothèque
d'État de Bavière.

L'entrée est cette transcription, page par page et ligne par ligne, notes de
l'éditeur comprises : `context/chazon-avraham/slavon-de-tikhonravov/`. Sa notice
dit comment elle a été faite et contrôlée. Une faute de lecture se corrige là,
puis on relance ce script : le JSONL ne s'édite pas à la main.

On garde ce que le manuscrit écrit : ni les corrections que Tikhonravov propose
en note, ni ses parenthèses, qui marquent un mot de trop. Une ligne du JSONL par
chapitre (`v: 0`). Les chapitres sont la division moderne en 32, absente des
manuscrits ; les marques `⟦12⟧` de la transcription la portent.
"""

from __future__ import annotations

import json
import re
import sys
import unicodedata
from pathlib import Path

VAULT = Path(__file__).resolve().parent.parent
TRANSCRIPTION = VAULT / "context" / "chazon-avraham" / "slavon-de-tikhonravov"
BOOK_KEY = "ChazonAvraham"
ONT_NUMBER = 39
SLUG = "chazon-avraham"
SCAN_URL = "https://archive.org/details/10224165bsb"
SCAN_SHA256 = "f09f88a7de27d9ffa8708332412692ab703ec68d3219cfc68d11e604aaf13e87"

PAGE_HEADER = re.compile(r"^== \d+ ==$")
NOTES_START = "---"
EDITOR_HEADING = "# "
NOTE_CALL = re.compile(r"\[\d+\]")
CHAPTER_MARK = re.compile(r"⟦(\d+)⟧")
EDGE_MARKS = ".,:·"

RECENSIONS = {
    "cu-silvestre": {
        "file": "silvestre.txt",
        "chapters": list(range(0, 32)),
        "nom": "Apocalypse d'Abraham — le slavon du recueil de Sylvestre",
        "temoin": (
            "médiéval : l'Apocalypse d'Abraham ne survit qu'en slavon d'église, traduite d'un grec "
            "perdu. Ce manuscrit sur parchemin, du XIVᵉ siècle, est le plus ancien. Il s'arrête "
            "au milieu du chapitre 31."
        ),
        "pages": "p. 32-53",
    },
    "cu-volokolamsk": {
        "file": "volokolamsk.txt",
        "chapters": list(range(1, 33)),
        "nom": "Apocalypse d'Abraham, Palaea de Volokolamsk — la seconde recension slavonne",
        "temoin": (
            "médiéval : au XVᵉ siècle, un copiste a versé l'Apocalypse d'Abraham dans une Palaea, "
            "un recueil d'histoire sainte. Le texte y est retouché, mais il garde la fin et "
            "plusieurs phrases que le recueil de Sylvestre a perdues."
        ),
        "pages": "p. 54-77",
    },
}


def running_text(raw: str) -> str:
    """Le texte suivi : sans en-têtes, notes ni appels, les mots coupés recollés."""
    lines, in_notes = [], False
    for line in raw.splitlines():
        if PAGE_HEADER.match(line):
            in_notes = False
        elif line == NOTES_START:
            in_notes = True
        elif not in_notes and line and not line.startswith(EDITOR_HEADING):
            lines.append(NOTE_CALL.sub("", line))
    text = re.sub(r"-\n", "", "\n".join(lines))
    return text.replace("(", "").replace(")", "")


def words_of(text: str) -> list[dict]:
    stripped = (word.strip(EDGE_MARKS) for word in text.split())
    return [{"t": unicodedata.normalize("NFC", word)} for word in stripped if word]


def read_chapters(path: Path, expected: list[int]) -> list[dict]:
    parts = CHAPTER_MARK.split(running_text(path.read_text(encoding="utf-8")))
    if parts[0].strip():
        raise SystemExit(f"{path.name} : du texte avant la première marque de chapitre")
    numbers = [int(number) for number in parts[1::2]]
    if numbers != expected:
        raise SystemExit(f"{path.name} : chapitres inattendus — {numbers}")
    lines = [
        {"ref": f"{BOOK_KEY}.{number}.0", "c": number, "v": 0, "w": words_of(text)}
        for number, text in zip(numbers, parts[2::2])
    ]
    empty = [line["c"] for line in lines if not line["w"]]
    if empty:
        raise SystemExit(f"{path.name} : chapitres sans un mot — {empty}")
    return lines


def manifest_entry(key: str, lines: list[dict]) -> dict:
    recension = RECENSIONS[key]
    counts = {"versets": len(lines), "mots": sum(len(line["w"]) for line in lines)}
    return {
        "nom": recension["nom"],
        "langue": "cu",
        "temoin": recension["temoin"],
        "texte": {
            "oeuvre": (
                "Николай Тихонравов, Памятники отреченной русской литературы, t. I "
                f"(Saint-Pétersbourg, 1863), {recension['pages']}"
            ),
            "licence": "domaine public",
        },
        "saisie": {
            "oeuvre": (
                "transcription de l'ONT, 31 décembre 2026, d'après l'exemplaire numérisé de la "
                "Bayerische Staatsbibliothek ; deux lectures indépendantes, comparées"
            ),
            "url": SCAN_URL,
            "sha256": SCAN_SHA256,
        },
        "analyse": {
            "champ": None,
            "oeuvre": None,
            "licence": "aucune — ce témoin ne porte pas de morphologie",
            "copyleft": False,
        },
        "attribution": (
            "Texte slavon de l'Apocalypse d'Abraham, éd. N. Tikhonravov (1863), "
            "transcrit par l'ONT."
        ),
        "lecon": (
            "le texte du manuscrit tel que l'éditeur l'imprime ; ses corrections, "
            "données en note, restent dans la transcription."
        ),
        "decoupage": (
            "une ligne par chapitre, sans versets (v: 0) ; les chapitres sont la division "
            f"moderne, absente du manuscrit. La table sources/vis-a-vis/{key}/ dit quel verset "
            "ONT fait face à quel chapitre."
        ),
        "totaux": {"livres": 1, **counts},
        "livres": {BOOK_KEY: {"ont": ONT_NUMBER, "slug": SLUG, **counts}},
    }


def main() -> int:
    manifest_path = VAULT / "sources" / "MANIFEST.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    for key, recension in RECENSIONS.items():
        lines = read_chapters(TRANSCRIPTION / recension["file"], recension["chapters"])
        out_dir = VAULT / "sources" / key
        out_dir.mkdir(parents=True, exist_ok=True)
        with (out_dir / f"{BOOK_KEY}.jsonl").open("w", encoding="utf-8") as out:
            for line in lines:
                out.write(json.dumps(line, ensure_ascii=False, separators=(",", ":")) + "\n")
        manifest["sources"][key] = manifest_entry(key, lines)
        totals = manifest["sources"][key]["totaux"]
        print(f"{key}/{BOOK_KEY} : {totals['versets']} blocs, {totals['mots']} mots")
    manifest_path.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
