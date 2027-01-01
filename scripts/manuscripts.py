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

Les images et les transcriptions vont dans `~/ONTBible/manuscrits/` (ou
`$ONT_MANUSCRIPTS`), jamais dans le dépôt : plusieurs ne se redistribuent pas.
"""
import argparse
import hashlib
import json
import os
import re
import sys
import unicodedata
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ElementTree
from functools import cached_property
from pathlib import Path

REPOSITORY = Path(__file__).resolve().parent.parent
CATALOG = json.loads((REPOSITORY / "sources/manuscripts/catalog.json").read_text("utf-8"))["manuscripts"]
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
GREEK_BOOKS = {
    "Mt": "Matt", "Mk": "Mark", "Lk": "Luke", "Jn": "John", "Ac": "Acts", "Ro": "Rom", "1Co": "1Cor", "2Co": "2Cor",
    "Ga": "Gal", "Eph": "Eph", "Php": "Phil", "Col": "Col", "1Th": "1Thess", "2Th": "2Thess", "1Ti": "1Tim",
    "2Ti": "2Tim", "Tit": "Titus", "Phm": "Phlm", "Heb": "Heb", "Jas": "Jas", "1Pe": "1Pet", "2Pe": "2Pet",
    "1Jn": "1John", "2Jn": "2John", "3Jn": "3John", "Jud": "Jude", "Re": "Rev",
}
GREAT_CODICES = {
    20001: "Sinaiticus", 20002: "Alexandrinus", 20003: "Vaticanus", 20004: "Ephræmi rescriptus",
    20005: "Bezæ", 20006: "Claromontanus", 20032: "Washingtonianus",
}
QUMRAN_BOOKS = {"Exod": "Ex", "Isa": "Is"}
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


class Qumran:
    """Les transcriptions d'Abegg : ce qui est lu, ce qui est restitué, et les blancs."""

    def feature(self, name: str) -> dict[int, str]:
        path = fetch(CATALOG["qumran"]["features"].format(feature=name), LIBRARY / f"qumran/{name}.tf")
        values, node = {}, 0
        for row in path.read_text("utf-8").split("\n\n", 1)[1].split("\n"):
            nodes, tab, value = row.rpartition("\t")
            span = self.nodes(nodes) if tab else [node + 1]
            values.update(dict.fromkeys(span, value))
            node = span[-1]
        return values

    @staticmethod
    def nodes(text: str) -> list[int]:
        found: list[int] = []
        for part in text.split(","):
            first, _, last = part.partition("-")
            found.extend(range(int(first), int(last or first) + 1))
        return found

    def lines(self, book: str, verse: tuple[int, int], context: int) -> list[tuple[str, str, str, str]]:
        ranges = {value: (nodes[0], nodes[-1]) for value, nodes in self._types().items()}
        slots, glyphs, kinds = self.feature("oslots"), self.feature("glyph"), self.feature("type")
        restored, blanks, after = self.feature("rec"), self.feature("vac"), self.feature("after")
        books, chapters, verses = self.feature("book"), self.feature("chapter"), self.feature("verse")
        scrolls, fragments, numbers = self.feature("scroll"), self.feature("fragment"), self.feature("line")
        name, (chapter, number) = QUMRAN_BOOKS.get(book, book), verse
        wanted = set()
        for word in range(ranges["word"][0], ranges["word"][1] + 1):
            if books.get(word) == name and chapters.get(word) == str(chapter) and verses.get(word) == str(number):
                wanted.update(self.nodes(slots[word]))
        rows = []
        first, last = ranges["line"]
        for line in range(first, last + 1):
            if wanted.isdisjoint(self.nodes(slots[line])):
                continue
            for near in range(max(first, line - context), min(last, line + context) + 1):
                if (scrolls.get(near), fragments.get(near)) != (scrolls.get(line), fragments.get(line)):
                    continue
                text = ""
                for sign in self.nodes(slots[near]):
                    if sign in blanks:
                        text += " ▢▢▢ "
                    elif kinds.get(sign) == "cons":
                        text += f"[{glyphs[sign]}]" if sign in restored else glyphs.get(sign, "")
                    text += after.get(sign) or ""
                row = (scrolls[near], fragments[near], numbers[near], re.sub(r"\]\[", "", re.sub(r"\s+", " ", text)).strip())
                if row not in rows:
                    rows.append(row)
        return rows

    def _types(self) -> dict[str, list[int]]:
        path = fetch(CATALOG["qumran"]["features"].format(feature="otype"), LIBRARY / "qumran/otype.tf")
        rows = (row.split("\t") for row in path.read_text("utf-8").split("\n\n", 1)[1].split("\n") if "\t" in row)
        return {value: [int(bound) for bound in nodes.split("-")] for nodes, value in rows}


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
    """Le catalogue et les transcriptions de l'INTF, à Münster : papyrus et codex à majuscules."""

    # L'INTF numérote les papyrus à partir de 10001, les majuscules de 20001, les minuscules de 30001.
    FIRST_MINUSCULE = 30000
    PAGE_SIZE = 120

    def __init__(self, book: str, verse: tuple[int, int]):
        self.book, self.verse = GREEK_BOOKS[book], verse
        self.reference = f"{self.book}.{verse[0]}.{verse[1]}"

    @staticmethod
    def _get(service: str, reference: str, cached: str, **parameters) -> bytes:
        url = CATALOG["greek"][service] + "?" + urllib.parse.urlencode(parameters)
        return fetch(url, LIBRARY / "grec" / reference / cached).read_bytes()

    def witnesses(self, last_century: int) -> list[dict]:
        """Ceux qui portent le verset, et ceux qui s'arrêtent juste avant : une omission n'est pas au catalogue."""
        chapter, number = self.verse
        found = {witness["docID"]: witness for witness in self._listed(self.reference, last_century)}
        if number > 1:
            for witness in self._listed(f"{self.book}.{chapter}.{number - 1}", last_century):
                found.setdefault(witness["docID"], witness)
        return [found[document] for document in sorted(found)]

    def _listed(self, reference: str, last_century: int) -> list[dict]:
        found, last_id = [], 0
        while last_id < self.FIRST_MINUSCULE:
            answer = self._get(
                "search", reference, f"temoins-{last_id}.json", biblicalContent=reference,
                detail="page", limit=self.PAGE_SIZE, format="json", afterDocID=last_id,
            )
            batch = as_list(json.loads(answer)["data"]["manuscripts"].get("manuscript"))
            if not batch:
                break
            found += batch
            last_id = batch[-1]["docID"]
        return [
            witness for witness in found
            if witness["docID"] < self.FIRST_MINUSCULE
            and (witness.get("originYear") or {}).get("early", 0) < last_century * 100
        ]

    def text(self, document: int, reference: str | None = None) -> str:
        reference = reference or self.reference
        answer = self._get(
            "transcript", reference, f"{document}.xml", docID=document, indexContent=reference, format="teiraw",
        )
        tei = "{http://www.tei-c.org/ns/1.0}"
        verses = ElementTree.fromstring(answer).iter(f"{tei}ab")
        text = " ".join(re.sub(r"\s+", " ", self._read(verse)).replace("][", "").strip() for verse in verses)
        return text if any(letter.isalpha() for letter in text) else ""

    def silence(self, document: int) -> str:
        """Un verset sans texte est omis, perdu, ou pas transcrit : les versets voisins départagent."""
        chapter, number = self.verse
        for neighbour in (number - 1, number + 1):
            if neighbour and self.text(document, f"{self.book}.{chapter}.{neighbour}"):
                return f"AUCUN TEXTE, alors que {chapter}:{neighbour} est transcrit : verset omis, ou perdu à cet endroit"
        return "aucun texte, ni aux versets voisins : page perdue, ou pas transcrite"

    def _read(self, element) -> str:
        tag = element.tag.rpartition("}")[2]
        inside = (element.text or "") + "".join(self._read(child) + (child.tail or "") for child in element)
        match tag:
            case "supplied":
                return f"[{inside}]"
            case "unclear":
                return self._marked(inside, "\u0323")
            case "hi" if element.get("rend") == "overline":
                return self._marked(inside, "\u0305")
            case "gap":
                return " [… perdu …] "
            case "space":
                return " ▢▢▢ "
            case "lb":
                return "|" if element.get("break") == "no" else " | "
            case "note" | "fw":
                return ""
            case "rdg":
                hand = "1re main" if element.get("type") == "orig" else element.get("hand", "").replace("corrector", "correcteur ").strip()
                return f" {hand} : {inside.strip() or 'rien'} ;"
            case "app":
                return f" ⟨{inside.strip().rstrip(';').strip()}⟩ "
        return inside

    @staticmethod
    def _marked(text: str, mark: str) -> str:
        return "".join(letter + mark if unicodedata.category(letter).startswith("L") else letter for letter in text)


def show_greek(book: str, verse: tuple[int, int], last_century: int) -> None:
    print(f"\nMANUSCRITS GRECS, jusqu'au {last_century}e siècle — transcriptions de l'INTF, Münster, CC BY 4.0")
    print("θ̅ς̅ nom sacré abrégé   [ ] lettre restituée, non vue   α̣ lettre incertaine   | fin de ligne   ⟨ ⟩ texte corrigé")
    manuscripts = GreekManuscripts(book, verse)
    witnesses = manuscripts.witnesses(last_century)
    for witness in witnesses:
        document, siglum = witness["docID"], str(witness["primaryName"])
        name = siglum if siglum.startswith("P") else f"0{siglum}"
        title = f"{name} {GREAT_CODICES[document]}" if document in GREAT_CODICES else name
        print(f"\n  {title} — siècle : {witness['originYear']['content']}")
        print(f"    {manuscripts.text(document) or manuscripts.silence(document)}")
        for page in as_list((witness.get("pages") or {}).get("page")):
            for image in as_list((page.get("images") or {}).get("image"))[:1]:
                print(f"    photo : {image['viewURL']}")
    if not witnesses:
        print("  aucun témoin au catalogue pour ce verset")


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
    parser.add_argument("--contexte", type=int, default=2, help="lignes de Qumrân autour du verset (2)")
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

    print("\nDÉSERT DE JUDA   ▢▢▢ un blanc du scribe   [ ] une lettre restituée, non vue")
    rows = Qumran().lines(options.book, verse, options.contexte)
    for scroll, fragment, line, text in rows:
        print(f"  {scroll} {fragment}, {line} : {text}")
    if not rows:
        print("  rien de conservé pour ce verset dans les rouleaux transcrits")
    if not options.sans_image:
        for column in sorted({int(fragment) for scroll, fragment, _, _ in rows if scroll == "1Qisaa"}):
            path, box = isaiah_column(column)
            print("  ", on_black(path, views / f"{slug}-1QIsaa-colonne-{column}.png", box))


if __name__ == "__main__":
    main()
