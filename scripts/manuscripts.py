#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = ["pillow>=11"]
# ///
"""Voir un verset dans les manuscrits, avant de le traduire.

    uv run scripts/manuscripts.py Isa 9:5        tout ce qui existe pour ce verset
    uv run scripts/manuscripts.py Gen 20:1       la page du codex, et Qumrân s'il en reste
    uv run scripts/manuscripts.py Isa 9:5 --sans-image
    uv run scripts/manuscripts.py Jn 1:18        les papyrus et les grands codex grecs
    uv run scripts/manuscripts.py Jn 1:18 --jusqu-au-siecle 10

Les livres prennent le nom du témoin : `sources/he-wlc/` pour l'hébreu (Gen, Exod,
1Sam, Isa…), `sources/grc-sblgnt/` pour le grec (Mt, Jn, Ro, 1Co…).
Les versets prennent la numérotation du témoin.

Les images vont dans `~/ONTBible/manuscrits/` (ou `$ONT_MANUSCRIPTS`), jamais dans le
dépôt : plusieurs ne se redistribuent pas. Les textes viennent de `sources/`.
"""
import argparse
import hashlib
import json
import os
import re
import sys
import urllib.parse
import urllib.request
from functools import cached_property
from pathlib import Path

from greek_transcriptions import BOOKS as GREEK_BOOKS
from greek_transcriptions import OSIS_BOOKS, TRANSCRIPTIONS, century, siglum

REPOSITORY = Path(__file__).resolve().parent.parent
CATALOG = json.loads((REPOSITORY / "sources/manuscripts/catalog.json").read_text("utf-8"))["manuscripts"]
JUDEAN_DESERT = REPOSITORY / "sources/he-judean-desert"
LIBRARY = Path(os.environ.get("ONT_MANUSCRIPTS", Path.home() / "ONTBible/manuscrits"))

HEBREW_BOOKS = {
    "בראשית": "Gen", "שמות": "Exod", "ויקרא": "Lev", "במדבר": "Num", "דברים": "Deut",
    "יהושע": "Josh", "שופטים": "Judg", 'שמ"א': "1Sam", 'שמ"ב': "2Sam", 'מל"א': "1Kgs", 'מל"ב': "2Kgs",
    "ישעיהו": "Isa", "ירמיהו": "Jer", "יחזקאל": "Ezek", "הושע": "Hos", "יואל": "Joel", "עמוס": "Amos",
    "עֹבדיה": "Obad", "יונה": "Jonah", "מיכה": "Mic", "נחום": "Nah", "חבקוק": "Hab", "צפניה": "Zeph",
    "חגי": "Hag", "זכריה": "Zech", "מלאכי": "Mal", 'דה"א': "1Chr", 'דה"ב': "2Chr", "תהלים": "Ps",
    "איוב": "Job", "משלי": "Prov", "רות": "Ruth", "שיר השירים": "Song", "שה״ש": "Song", 'שה"ש': "Song",
    "קהלת": "Eccl", "קֹהלת": "Eccl", "איכה": "Lam", "אסתר": "Esth", "דניאל": "Dan", "עזרא": "Ezra", "נחמיה": "Neh",
}
ALEPPO_BOOKS = {"1Sam": "1 Sam", "2Sam": "2 Sam", "1Kgs": "1 Kgs", "2Kgs": "2 Kgs", "1Chr": "1 Chron", "2Chr": "2 Chron"}
LETTER_VALUES = dict(zip("אבגדהוזחטיכלמנסעפצקרשת", [*range(1, 10), *range(10, 100, 10), 100, 200, 300, 400]))


def fetch(url: str, target: Path, sha1: str | None = None) -> Path:
    if target.exists():
        return target
    target.parent.mkdir(parents=True, exist_ok=True)
    print(f"  téléchargement : {target.name}", file=sys.stderr)
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    content = urllib.request.urlopen(request, timeout=300).read()
    if sha1 and hashlib.sha1(content).hexdigest() != sha1:
        raise SystemExit(f"{target.name} : l'image a changé à la source, empreinte inattendue")
    target.write_bytes(content)
    return target


def hebrew_number(letters: str) -> int:
    return sum(LETTER_VALUES[letter] for letter in letters if letter in LETTER_VALUES)


class Leningrad:
    """Le codex complet : l'index donne, pour chaque page, le passage qu'elle porte."""

    @cached_property
    def pages(self) -> list[tuple[int, str, tuple[int, int], tuple[int, int]]]:
        index = CATALOG["leningrad"]["index"]
        text = fetch(index["url"], LIBRARY / "leningrad/index.mediawiki").read_text("utf-8")
        pages, book = [], None
        for leaf, label in re.findall(r"Leningrad_Codex_Color_Images/page/n(\d+)/mode/1up\?view=theater ([^\]]+)\]", text):
            for segment in label.replace("'''", "").split(";"):
                segment = segment.strip()
                for name in sorted(HEBREW_BOOKS, key=len, reverse=True):
                    if segment.startswith(name):
                        book, segment = HEBREW_BOOKS[name], segment[len(name):].strip()
                        break
                passage = re.match(r"([א-ת\"]+),([א-ת\"]+)\d?(?:–(?:([א-ת\"]+),)?([א-ת\"]+)\d?)?$", segment)
                if not (book and passage):
                    continue
                chapter, verse, last_chapter, last_verse = passage.groups()
                start = (hebrew_number(chapter), hebrew_number(verse))
                end = (hebrew_number(last_chapter) if last_chapter else start[0], hebrew_number(last_verse) if last_verse else start[1])
                pages.append((int(leaf), book, start, end))
        return pages

    def leaves(self, book: str, verse: tuple[int, int]) -> list[int]:
        return sorted({leaf for leaf, name, start, end in self.pages if name == book and start <= verse <= end})

    def image(self, leaf: int) -> Path:
        return fetch(CATALOG["leningrad"]["image"].format(leaf=leaf), LIBRARY / f"leningrad/page-{leaf:03}.jpg")


def judean_desert_rows(book: str, verse: tuple[int, int], context: int) -> dict[str, list[dict]]:
    """Par rouleau : le verset, et les versets voisins que le rouleau a gardés."""
    chapter, number = verse
    found = {}
    for path in sorted(JUDEAN_DESERT.glob("*.jsonl")):
        rows = [json.loads(line) for line in path.read_text("utf-8").splitlines()]
        rank = next((rank for rank, row in enumerate(rows) if row["ref"] == f"{book}.{chapter}.{number}"), None)
        if rank is not None:
            found[path.stem] = rows[max(0, rank - context):rank + context + 1]
    return found


def aleppo_pages(book: str, verse: tuple[int, int]) -> list[str]:
    path = fetch(CATALOG["aleppo"]["index"]["url"], LIBRARY / "aleppo/index.json")
    found = []
    for page in json.loads(path.read_text("utf-8"))["body"]:
        start, end = (edge["vtrads"]["vtbhs"] if isinstance(edge, dict) else edge for edge in page["de_text_range"])
        name = ALEPPO_BOOKS.get(book, book)
        after_start = start[0] != name or tuple(start[1:]) <= verse
        before_end = end[0] != name or verse <= tuple(end[1:])
        if name in (start[0], end[0]) and after_start and before_end:
            found.append(page["de_url"])
    return found


def as_list(value) -> list:
    return value if isinstance(value, list) else [value] if value else []


class GreekManuscripts:
    """Le texte vient de sources/grc-manuscripts/ ; le service de Münster n'ajoute que l'adresse des photos."""

    # L'INTF numérote les papyrus à partir de 10001, les majuscules de 20001, les minuscules de 30001.
    FIRST_MINUSCULE = 30000
    PAGE_SIZE = 120

    def __init__(self, book: str, verse: tuple[int, int], last_century: int):
        self.book, (self.chapter, self.number), self.last_century = book, verse, last_century
        catalog = json.loads((TRANSCRIPTIONS / "catalog.json").read_text("utf-8"))
        self.manuscripts = {
            name: entry for name, entry in catalog["manuscrits"].items()
            if book in entry["livres"] and (entry["siecle"] or 0) <= last_century
        }

    def readings(self) -> dict[str, str]:
        here, before, after = (f"{self.book}.{self.chapter}.{self.number + step}" for step in (0, -1, 1))
        found = {}
        for name in self.manuscripts:
            rows = {row["ref"]: row for row in self._rows(name)}
            row = rows.get(here, {})
            if "t" in row:
                found[name] = row["t"] + (f"\n    attention : {row['main']}" if "main" in row else "")
            elif "omis" in row:
                found[name] = "OMET ce verset, selon ses éditeurs"
            elif neighbour := next((ref for ref in (before, after) if "t" in rows.get(ref, {})), None):
                found[name] = f"aucun texte, alors que {neighbour} est transcrit : omis, ou perdu à cet endroit"
        return found

    def corrections(self, name: str) -> list[str]:
        """Ce que l'éditeur dit, en latin, des mots grattés, ajoutés ou changés dans ce verset."""
        here = f"{self.book}.{self.chapter}.{self.number}"
        rows = (line.split("\t") for path in (REPOSITORY / "sources/grc-manuscripts/editions").glob(f"{name}-*-notes.tsv") for line in path.read_text("utf-8").splitlines())
        return [row[3] for row in rows if len(row) == 4 and row[2] == here]

    @staticmethod
    def _rows(name: str) -> list[dict]:
        return [json.loads(line) for line in (TRANSCRIPTIONS / f"{name}.jsonl").read_text("utf-8").splitlines()]

    def photographs(self) -> dict[int, tuple[str, str, list[str]]]:
        """Numéro INTF → nom, date, adresses. Vide sans réseau : le texte, lui, reste lisible."""
        osis = {book: name for name, book in OSIS_BOOKS.items()}[self.book]
        found, last_id = {}, 0
        while last_id < self.FIRST_MINUSCULE:
            query = urllib.parse.urlencode({
                "biblicalContent": f"{osis}.{self.chapter}.{self.number}", "detail": "page",
                "limit": self.PAGE_SIZE, "format": "json", "afterDocID": last_id,
            })
            cached = LIBRARY / f"grec/photos/{osis}.{self.chapter}.{self.number}-{last_id}.json"
            try:
                answer = fetch(CATALOG["greek"]["search"] + "?" + query, cached)
            except OSError as error:
                print(f"  photos introuvables : {error}", file=sys.stderr)
                break
            batch = as_list(json.loads(answer.read_text("utf-8"))["data"]["manuscripts"].get("manuscript"))
            if not batch:
                break
            for witness in batch:
                dating = str((witness.get("originYear") or {}).get("content", ""))
                if witness["docID"] < self.FIRST_MINUSCULE and (century(dating) or 0) <= self.last_century:
                    pages = as_list((witness.get("pages") or {}).get("page"))
                    images = [as_list((page.get("images") or {}).get("image"))[:1] for page in pages]
                    addresses = [image["viewURL"] for first in images for image in first]
                    found[witness["docID"]] = (siglum({"gaNum": witness["primaryName"]}), dating, addresses)
            last_id = batch[-1]["docID"]
        return found


def show_greek(book: str, verse: tuple[int, int], last_century: int) -> None:
    print(f"\nMANUSCRITS GRECS, jusqu'au {last_century}e siècle — transcriptions de Münster (INTF) et de Birmingham (IGNTP), CC BY 4.0")
    print("θ̅ς̅ nom sacré abrégé   [ ] lettre restituée, non vue   α̣ lettre incertaine   | fin de ligne   ‖ fin de page   ⟨ ⟩ texte corrigé")
    greek = GreekManuscripts(book, verse, last_century)
    readings, photographs = greek.readings(), greek.photographs()
    for name, reading in readings.items():
        entry = greek.manuscripts[name]
        print(f"\n  {name} {entry['nom'] or ''} — siècle : {entry['date']}\n    {reading}".replace("  —", " —"))
        if book in entry.get("livres_de_l_edition", []):
            print(f"    recopié de : {entry['edition']}")
            for note in greek.corrections(name):
                print(f"    note : {note}")
        for address in photographs.get(entry["intf"], ("", "", []))[2]:
            print(f"    photo : {address}")
    for name, dating, addresses in photographs.values():
        if name not in readings:
            print(f"\n  {name} — siècle : {dating}\n    au catalogue, mais pas de texte transcrit")
            print("\n".join(f"    photo : {address}" for address in addresses))
    if not (readings or photographs):
        print("  aucun témoin pour ce verset")


def on_black(source: Path, target: Path, box: tuple[int, int, int, int] | None = None, width: int = 2600) -> Path:
    """Lettres claires sur fond noir : le fond local est retiré, puis l'image est inversée."""
    from PIL import Image, ImageChops, ImageFilter

    Image.MAX_IMAGE_PIXELS = None
    image = Image.open(source)
    image = (image.crop(box) if box else image).convert("L")
    background = image.filter(ImageFilter.GaussianBlur(image.width / 60))
    ink = ImageChops.subtract(background, image).point(lambda level: 0 if level < 12 else min(255, int((level - 12) * 3.4)))
    target.parent.mkdir(parents=True, exist_ok=True)
    ink.resize((width, round(width * ink.height / ink.width)), Image.LANCZOS).save(target)
    return target


def isaiah_column(number: int) -> tuple[Path, tuple[int, int, int, int]]:
    scroll = CATALOG["1QIsaa"]
    part, left, right = scroll["columns"][str(number)]
    image = scroll["files"][str(part)]
    path = fetch(image["url"], LIBRARY / f"1QIsaa/Isaiah_Scroll_{part}.jpg", image["sha1"])
    return path, (max(0, left - 60), 0, right + 60, 4540)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("book")
    parser.add_argument("verse", help="chapitre:verset, numérotation du témoin")
    parser.add_argument("--sans-image", action="store_true", help="dire où c'est, sans rien dessiner")
    parser.add_argument("--contexte", type=int, default=1, help="versets voisins, dans les rouleaux (1)")
    parser.add_argument("--jusqu-au-siecle", type=int, default=6, dest="last_century", help="manuscrits grecs (6)")
    options = parser.parse_args()
    if options.book in GREEK_BOOKS:
        chapter, number = (int(part) for part in options.verse.split(":"))
        return show_greek(options.book, (chapter, number), options.last_century)
    if not (REPOSITORY / f"sources/he-wlc/{options.book}.jsonl").exists():
        raise SystemExit(f"« {options.book} » n'est pas un livre du témoin : voir sources/he-wlc/ et sources/grc-sblgnt/")
    chapter, number = (int(part) for part in options.verse.split(":"))
    verse, slug = (chapter, number), f"{options.book}-{chapter}-{number}"
    views = LIBRARY / "vues"

    print("\nCODEX DE LENINGRAD, 1008")
    leningrad = Leningrad()
    for leaf in leningrad.leaves(options.book, verse) or print("  page introuvable dans l'index") or []:
        print(f"  page n{leaf} — https://archive.org/details/Leningrad_Codex_Color_Images/page/n{leaf}/mode/1up")
        if not options.sans_image:
            print("  ", on_black(leningrad.image(leaf), views / f"{slug}-leningrad-n{leaf}.png"))

    print("\nCODEX D'ALEP, vers 930")
    print("\n".join(f"  {url}" for url in aleppo_pages(options.book, verse)) or "  ce passage est perdu, ou hors de l'index")

    print("\nDÉSERT DE JUDA — transcriptions de M. Abegg (ETCBC/dss), CC BY-NC 4.0")
    print("▢▢▢ blanc du scribe   […] perdu   א֯ lettre incertaine   ⁽ ⁾ ajouté au-dessus de la ligne   ⟨ ⟩ corrigé   ⟦ ⟧ effacé   | fin de ligne")
    rows = judean_desert_rows(options.book, verse, options.contexte)
    for scroll, near in rows.items():
        print(f"\n  {scroll}")
        for row in near:
            print(f"    {row['c']}:{row['v']}  ({row['ou']})  {row['t']}")
    if not rows:
        print("  rien de conservé pour ce verset")
    if not options.sans_image:
        here = f"{options.book}.{chapter}.{number}"
        places = [row["ou"] for row in rows.get("1Qisaa", []) if row["ref"] == here]
        for column in sorted({int(place.split(":")[0]) for spot in places for place in spot.split(" ‖ ")}):
            path, box = isaiah_column(column)
            print("  ", on_black(path, views / f"{slug}-1QIsaa-colonne-{column}.png", box))


if __name__ == "__main__":
    main()
