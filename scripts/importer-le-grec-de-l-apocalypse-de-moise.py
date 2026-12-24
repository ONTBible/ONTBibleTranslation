#!/usr/bin/env python3
"""Importe le grec de l'*Apocalypse de Moïse*, témoin de *Tōlədōth ʾĀdām wə-Ḥawwāh*.

    ./scripts/importer-le-grec-de-l-apocalypse-de-moise.py [--depuis <dossier>]

Rend **1** si le fichier amont n'est plus celui qui a été relu.

## Ce que le lecteur verra

Gloire l'a décidé le 24 décembre 2026, au sélecteur : « Oui, avec
l'avertissement ». Le livre 36 montre le grec, et la phrase sur les témoins
médiévaux (`corpus-order.md`) reste affichée au-dessus. Le livre garde donc sa
`transmission` *et* reçoit un témoin.

## Un témoin sans versets

L'édition de Tischendorf (*Apocalypses apocryphae*, 1866, domaine public),
saisie par l'*Online Critical Pseudepigrapha* (`AdamEve.xml`, CC BY 4.0,
permission de Ken Penner du 2 septembre 2026), n'a ==pas de versets== : chacun
de ses 43 chapitres est un seul bloc. On écrit donc une ligne par chapitre,

    {"ref": "ToledotAdam.12.0", "c": 12, "v": 0, "w": [{"t": "…"}]}

où `v: 0` veut dire « bloc sans verset ». Il ne sort jamais vers les clients :
le pipeline lit `c`, et la table `sources/vis-a-vis/grc-tischendorf/` dit quel
verset ONT fait face à quel chapitre. ==C'est l'existence de cette table qui
dit au pipeline que le témoin s'accroche par blocs== — aucun drapeau au
manifeste, qui serait une seconde source de vérité (décision d'iOS).

Le prologue (« Διήγησις καὶ πολιτεία… ») est le chapitre 0. Le titre latin que
l'OCP met en tête (« APOCALYPSIS MOSIS ») est de l'éditeur : il n'est pas
importé.

## Ce qu'on prend

La version `Greek` seulement. Les deux latins (Meyer, Mozley) sont une autre
recension, et les couches anglaise et française de l'OCP ont été versées sans
relecture. De chaque unité, le texte établi par l'éditeur (`option="0"`) ;
l'apparat n'est pas importé.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

COMMIT = "95da2588e0bf9caaf3dce924ecd55d187c139f49"
FILE = "AdamEve.xml"
SHA256 = "b5e20471d7e1b531df49d81acd19462ee92192c3e20019cb110215611d7b9817"
URL = (
    "https://raw.githubusercontent.com/OnlineCriticalPseudepigrapha/"
    f"Online-Critical-Pseudepigrapha/{COMMIT}/static/docs/{FILE}"
)

SOURCE_KEY = "grc-tischendorf"
BOOK_KEY = "ToledotAdam"
ONT_NUMBER = 36
SLUG = "toledot-adam-ve-chavah"
VERSION_TITLE = "Greek"

# Les divisions de l'OCP et le numéro de bloc qu'on leur donne.
SKIPPED_DIVISIONS = {"Title"}
PROLOGUE = "Prologus"
EXPECTED_CHAPTERS = list(range(0, 44))

# Ponctuation grecque et signes d'édition qui ne font pas partie d'un mot.
EDGE_MARKS = " .,:;·;!?[]<>()\"'†_«»"

VAULT = Path(__file__).resolve().parent.parent


def download(source_dir: Path | None) -> bytes:
    if source_dir is not None:
        return (source_dir / FILE).read_bytes()
    request = urllib.request.Request(URL, headers={"User-Agent": "ont-sources"})
    return urllib.request.urlopen(request, timeout=60).read()


def words_of(text: str) -> list[dict]:
    words = []
    for raw in text.split():
        word = raw.strip(EDGE_MARKS)
        if word:
            words.append({"t": word})
    return words


def established_text(division) -> str:
    readings = []
    for unit in division.iter("unit"):
        reading = unit.find("reading[@option='0']")
        if reading is not None and reading.text:
            readings.append(reading.text.strip())
    return " ".join(readings)


def read_blocks(data: bytes) -> list[dict]:
    root = ET.fromstring(data)
    versions = [v for v in root.findall("version") if v.get("title") == VERSION_TITLE]
    if len(versions) != 1:
        raise SystemExit(f"{FILE} : version « {VERSION_TITLE} » introuvable ou ambiguë")
    lines = []
    for chapter in versions[0].find("text").findall("div"):
        name = chapter.get("number")
        if name in SKIPPED_DIVISIONS:
            continue
        number = 0 if name == PROLOGUE else int(name)
        words = words_of(established_text(chapter))
        if not words:
            raise SystemExit(f"{FILE} : chapitre {name} sans un mot")
        lines.append({"ref": f"{BOOK_KEY}.{number}.0", "c": number, "v": 0, "w": words})
    chapters = [line["c"] for line in lines]
    if chapters != EXPECTED_CHAPTERS:
        raise SystemExit(f"{FILE} : chapitres inattendus — {chapters}")
    return lines


def manifest_entry(lines: list[dict]) -> dict:
    word_count = sum(len(line["w"]) for line in lines)
    return {
        # La liseuse affiche « Chapitre 12 · Apocalypse de Moïse » : elle coupe
        # ce nom à sa première part avant « — », « + » ou « - ». L'œuvre doit
        # donc rester en tête, et sans trait d'union.
        "nom": "Apocalypse de Moïse — le grec de Tischendorf",
        "langue": "grc",
        "temoin": (
            "médiéval : la Vie d'Adam et Ève ne survit dans aucun manuscrit antique. "
            "Le grec, consigné entre le Iᵉʳ et le Vᵉ siècle, ne nous vient que par des "
            "copies médiévales ; qu'il y ait eu un original sémitique est discuté."
        ),
        "texte": {
            "oeuvre": "Constantin von Tischendorf, Apocalypses apocryphae (Leipzig, 1866)",
            "licence": "domaine public",
        },
        "saisie": {
            "oeuvre": "Online Critical Pseudepigrapha — AdamEve.xml, version grecque ; texte établi avec apparat",
            "url": (
                "https://github.com/OnlineCriticalPseudepigrapha/"
                f"Online-Critical-Pseudepigrapha/blob/{COMMIT}/static/docs/{FILE}"
            ),
            "commit": COMMIT,
            "sha256": SHA256,
            "licence": "CC BY 4.0",
            "permission": (
                "accordée par Ken Penner le 2 septembre 2026, pour l'app et le site de "
                "l'ONT (issue #34 de leur dépôt), en nommant AdamEve.xml"
            ),
        },
        "analyse": {
            "champ": None,
            "oeuvre": None,
            "licence": "aucune — ce témoin ne porte pas de morphologie",
            "copyleft": False,
        },
        "attribution": (
            "Texte grec de l'Apocalypse de Moïse, éd. C. von Tischendorf (1866), "
            "saisi par l'Online Critical Pseudepigrapha (dir. Ken Penner), CC BY 4.0."
        ),
        "lecon": "le texte établi par l'éditeur (option 0 de chaque unité) ; l'apparat n'est pas importé.",
        "decoupage": (
            "une ligne par chapitre, sans versets (v: 0) ; le prologue est le chapitre 0, "
            "et le compte « versets » compte ces lignes. "
            "La table sources/vis-a-vis/grc-tischendorf/ dit quel verset ONT fait face "
            "à quel chapitre."
        ),
        "totaux": {"livres": 1, "versets": len(lines), "mots": word_count},
        "livres": {
            BOOK_KEY: {
                "ont": ONT_NUMBER,
                "slug": SLUG,
                "versets": len(lines),
                "mots": word_count,
            }
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--depuis", type=Path, help="lire une copie locale du fichier amont")
    args = parser.parse_args()

    data = download(args.depuis)
    digest = hashlib.sha256(data).hexdigest()
    if digest != SHA256:
        print(f"{FILE} a changé : {digest}, attendu {SHA256}", file=sys.stderr)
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

    entry = manifest["sources"][SOURCE_KEY]
    print(f"{SOURCE_KEY}/{BOOK_KEY} : {entry['totaux']['versets']} blocs, {entry['totaux']['mots']} mots")
    return 0


if __name__ == "__main__":
    sys.exit(main())
