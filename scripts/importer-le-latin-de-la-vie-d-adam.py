#!/usr/bin/env python3
"""Importe le latin de la *Vita Adae et Evae*, second témoin de *Tōlədōth*.

    ./scripts/importer-le-latin-de-la-vie-d-adam.py [--depuis <dossier>]

Rend **1** si le fichier amont n'est plus celui qui a été relu.

Quatre unités de *Tōlədōth ʾĀdām wə-Ḥawwāh* (1, 2, 7 et 10) suivent le latin et
non le grec : la cabane et la faim, la **təshūvāh** dans les eaux, la vision
d'ʾĀdām, les tablettes de Shéth. Gloire demande depuis le 31 décembre 2026 que
tout texte dont un livre se sert soit récupéré dans sa langue.

L'édition est celle de Wilhelm Meyer (Munich, 1878, domaine public), dans le
fichier `AdamEve.xml` de l'Online Critical Pseudepigrapha, le même que pour le
grec : même commit, même empreinte, même permission. Le découpage aussi est le
même, une ligne par chapitre (`v: 0`). Le second latin du fichier (Mozley,
1929) est une autre recension, plus tardive : il n'est pas importé.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

VAULT = Path(__file__).resolve().parent.parent
GREEK_IMPORTER = VAULT / "scripts" / "importer-le-grec-de-l-apocalypse-de-moise.py"

SOURCE_KEY = "lat-meyer"
BOOK_KEY = "VitaAdae"
VERSION_TITLE = "Latin (Meyer)"
CHAPTER_COUNT = 51

# Fautes de reconnaissance optique présentes dans le fichier amont lui-même :
# (chapitre, ce qu'il écrit) → le mot latin. Toute autre forme passe telle quelle.
UPSTREAM_SLIPS = {
    (42, "aetemam"): "aeternam",
    (50, "nosbllum"): "nostrum",
}


def load_greek_importer():
    spec = importlib.util.spec_from_file_location("greek_importer", GREEK_IMPORTER)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


greek = load_greek_importer()


def read_blocks(data: bytes) -> list[dict]:
    versions = [
        v for v in greek.ET.fromstring(data).findall("version")
        if v.get("title") == VERSION_TITLE
    ]
    if len(versions) != 1:
        raise SystemExit(f"version « {VERSION_TITLE} » introuvable ou ambiguë")
    lines = []
    for chapter in versions[0].find("text").findall("div"):
        number = int(chapter.get("number"))
        words = greek.words_of(greek.established_text(chapter))
        for word in words:
            word["t"] = UPSTREAM_SLIPS.get((number, word["t"]), word["t"])
        if not words:
            raise SystemExit(f"chapitre {number} sans un mot")
        lines.append({"ref": f"{BOOK_KEY}.{number}.0", "c": number, "v": 0, "w": words})
    if [line["c"] for line in lines] != list(range(1, CHAPTER_COUNT + 1)):
        raise SystemExit("chapitres inattendus")
    return lines


def manifest_entry(lines: list[dict]) -> dict:
    entry = greek.manifest_entry(lines)
    entry["nom"] = "Vie d'Adam et Ève — le latin de Meyer"
    entry["langue"] = "lat"
    entry["temoin"] = (
        "médiéval : la Vie latine d'Adam et Ève ne nous vient que par des copies du Moyen Âge. "
        "Elle garde des scènes que le grec n'a pas, comme le retour dans les eaux du Jourdain."
    )
    entry["texte"] = {
        "oeuvre": "Wilhelm Meyer, Vita Adae et Evae (Munich, 1878)",
        "licence": "domaine public",
    }
    entry["saisie"]["oeuvre"] = "Online Critical Pseudepigrapha — AdamEve.xml, version « Latin (Meyer) »"
    entry["attribution"] = (
        "Texte latin de la Vita Adae et Evae, éd. W. Meyer (1878), "
        "saisi par l'Online Critical Pseudepigrapha (dir. Ken Penner), CC BY 4.0."
    )
    entry["decoupage"] = (
        "une ligne par chapitre, sans versets (v: 0). La table sources/vis-a-vis/lat-meyer/ "
        "dit quel verset ONT fait face à quel chapitre."
    )
    entry["livres"] = {BOOK_KEY: entry["livres"][greek.BOOK_KEY]}
    return entry


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--depuis", type=Path, help="lire une copie locale du fichier amont")
    args = parser.parse_args()

    data = greek.download(args.depuis)
    if hashlib.sha256(data).hexdigest() != greek.SHA256:
        print(f"{greek.FILE} a changé", file=sys.stderr)
        return 1

    lines = read_blocks(data)
    out_dir = VAULT / "sources" / SOURCE_KEY
    out_dir.mkdir(parents=True, exist_ok=True)
    with (out_dir / f"{BOOK_KEY}.jsonl").open("w", encoding="utf-8") as out:
        for line in lines:
            out.write(json.dumps(line, ensure_ascii=False, separators=(",", ":")) + "\n")

    manifest_path = VAULT / "sources" / "MANIFEST.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["sources"][SOURCE_KEY] = manifest_entry(lines)
    manifest_path.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"{SOURCE_KEY}/{BOOK_KEY} : {len(lines)} blocs")
    return 0


if __name__ == "__main__":
    sys.exit(main())
