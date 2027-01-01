#!/usr/bin/env python3
"""Ranger dans le dépôt le texte des manuscrits grecs, tel que l'INTF et l'IGNTP l'ont transcrit.

    python3 scripts/greek_transcriptions.py --telecharger   prendre ce qui manque
    python3 scripts/greek_transcriptions.py --ecrire        en faire sources/grc-manuscripts/

Un fichier par manuscrit, une ligne par verset : {"ref":"Jn.1.18","c":1,"v":18,"t":"…"}.
Un verset que le manuscrit saute porte "omis":true ; un titre, "ref":"Jn.titre" ou "Jn.fin".
Münster (INTF) passe d'abord ; Birmingham (IGNTP) donne les livres que Münster n'a pas ;
une édition du domaine public, recopiée dans `editions/`, donne les versets que ni l'un ni l'autre n'a.
La notation de `t` est décrite dans sources/README.md. Les XML d'origine restent dans
`~/ONTBible/manuscrits/grec/entiers/` (ou `$ONT_MANUSCRIPTS`).
"""
import argparse
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from collections.abc import Iterator
from pathlib import Path

REPOSITORY = Path(__file__).resolve().parent.parent
TRANSCRIPTIONS = REPOSITORY / "sources/grc-manuscripts"
# Les manuscrits que personne n'a transcrits librement, recopiés d'une édition ancienne.
EDITIONS = TRANSCRIPTIONS / "editions"
# La transcription de Münster s'arrête au bas d'une page, au milieu de ces versets ; l'édition les donne entiers.
STOPS_SHORT = {"024": {"Jn.1.34"}, "025": {"1Jn.1.6", "1Jn.2.2"}}
LIBRARY = Path(os.environ.get("ONT_MANUSCRIPTS", Path.home() / "ONTBible/manuscrits")) / "grec/entiers"
SERVICE = "https://ntvmr.uni-muenster.de/community/vmr/api/"
# Le serveur de Birmingham ne répond pas toujours : on prend la copie des archives du web.
WEB_ARCHIVE = "http://web.archive.org/web/"
BIRMINGHAM = "https://itseeweb.cal.bham.ac.uk/"
BIRMINGHAM_JOHN = f"{WEB_ARCHIVE}2024id_/{BIRMINGHAM}iohannes/downloads/IGNTP_greek_john_transcriptions.zip"
BIRMINGHAM_PAUL = (
    "http://web.archive.org/cdx/search/cdx?url=itseeweb.cal.bham.ac.uk/epistulae/&matchType=prefix"
    "&collapse=urlkey&filter=statuscode:200&filter=original:.*/NT_GRC_.*xml&fl=original,timestamp"
)
ZACYNTHIUS = (
    "https://raw.githubusercontent.com/itsee-birmingham/codex-zacynthius-xml/"
    "1dceaa3f798abda1b2df74ffbc0ed47abce40a7f/Zacynthius-gospel.xml"
)
LICENCE = "https://creativecommons.org/licenses/by/4.0/"
SECONDS_BETWEEN_REQUESTS = 2

# L'INTF numérote les livres B01 à B27 ; les noms sont ceux de sources/grc-sblgnt/.
BOOKS = [
    "Mt", "Mk", "Lk", "Jn", "Ac", "Ro", "1Co", "2Co", "Ga", "Eph", "Php", "Col", "1Th", "2Th", "1Ti", "2Ti",
    "Tit", "Phm", "Heb", "Jas", "1Pe", "2Pe", "1Jn", "2Jn", "3Jn", "Jud", "Re",
]
OSIS_BOOKS = dict(zip([
    "Matt", "Mark", "Luke", "John", "Acts", "Rom", "1Cor", "2Cor", "Gal", "Eph", "Phil", "Col", "1Thess", "2Thess",
    "1Tim", "2Tim", "Titus", "Phlm", "Heb", "Jas", "1Pet", "2Pet", "1John", "2John", "3John", "Jude", "Rev",
], BOOKS))
GREAT_CODICES = {
    "01": "Sinaiticus", "02": "Alexandrinus", "03": "Vaticanus", "04": "Ephræmi rescriptus",
    "05": "Bezæ", "06": "Claromontanus", "040": "Zacynthius", "032": "Washingtonianus",
}
# Versets que l'INTF range sous un faux numéro, trouvés en confrontant chaque verset à
# sources/grc-sblgnt/. None : le même texte est déjà transcrit sous le bon numéro.
MISNUMBERED = {
    "P41": {"Ac.28.28": "Ac.20.28", "Ac.28.29": "Ac.20.29", "Ac.28.30": None},
    "0209": {"2Co.6.2": None, "2Pe.1.2": None, "2Pe.1.3": None},
}
LOST = " [… perdu …] "
OMITTED = re.compile(r"\s*(?:&om;|om|OM)\s*(?=<|$)")  # le mot d'éditeur de Birmingham
EMPTY_TAGS = {"lb", "cb", "pb", "gap", "space"}
# Fautes de saisie : l'omicron tapé avec le o latin, des espaces sans largeur, un w égaré.
# Le chevron du scribe (`>` chez Birmingham) marque une citation ou remplit une fin de ligne.
LATIN_LOOKALIKES = str.maketrans({"o": "ο", "O": "Ο", "b": "β", "s": "ς", "\u200b": None, "↵": None, ">": "›", "w": None})
ROMAN = {"I": 1, "V": 5, "X": 10}


def read_tei(source: str, words_are_tagged: bool = False) -> str:
    """Le texte d'un bloc TEI, dans la notation du dépôt.

    L'INTF laisse parfois une balise ouverte, ou croise deux balises : un lecteur XML
    refuserait le verset entier. Ici, une fermeture clôt aussi ce qui restait ouvert dedans,
    et une fermeture sans ouverture est ignorée. Un mot écrit dans la marge n'est pas le
    verset, sauf quand un correcteur l'y a mis.
    """
    opened: list[tuple[str, dict[str, str], str]] = [("", {}, "")]

    def write(text: str) -> None:
        tag, attributes, inside = opened[-1]
        opened[-1] = tag, attributes, inside + text

    def close() -> None:
        tag, attributes, inside = opened.pop()
        in_correction = any(name == "rdg" for name, *_ in opened)
        beside_text = tag == "num" or (tag == "seg" and attributes.get("type") == "margin")
        if in_correction or not beside_text:
            write(notation(tag, attributes, inside))

    for text, markup in re.findall(r"([^<]*)(<!--.*?-->|<[^<>]*>?)?", source, re.DOTALL):
        if "\0" not in text and not OMITTED.fullmatch(text):  # restes d'un traitement de texte, collés dans une transcription
            write(html.unescape(text).translate(LATIN_LOOKALIKES))
        named = re.match(r"<(/?)(\w+)", markup)
        if not named:
            continue
        if named[2] == "w":
            # Birmingham n'écrit pas l'espace entre deux mots : c'est la balise qui le dit.
            if not named[1] and words_are_tagged:
                write(" ")
            continue
        tag = "lb" if named[2].startswith("lb") else named[2]
        if named[1]:
            if tag in (name for name, *_ in opened):
                while opened[-1][0] != tag:
                    close()
                close()
            continue
        opened.append((tag, dict(re.findall(r'([\w:]+)="([^"]*)"', markup)), ""))
        if markup.endswith("/>") or tag in EMPTY_TAGS:
            close()
    while len(opened) > 1:
        close()
    return opened[0][2]


def notation(tag: str, attributes: dict[str, str], inside: str) -> str:
    match tag:
        case "supplied":
            return f"[{inside}]"
        case "unclear":
            return mark_letters(inside, "\u0323")
        case "hi" if attributes.get("rend") == "overline":
            return mark_letters(inside, "\u0305")
        case "ex":
            return f"({inside})"
        case "gap":
            return LOST
        case "space":
            return " ▢▢▢ "
        case "lb":
            return "|" if attributes.get("break") == "no" else " | "
        case "note" | "fw":
            return ""
        case "rdg":
            reading = "rien" if inside.strip() in ("", "ΟM") else inside.strip()
            return f" {name_hand(attributes.get('type'), attributes.get('hand', ''))} : {reading} ;"
        case "app":
            return f" ⟨{inside.strip().rstrip(';').strip()}⟩ "
    return inside


def name_hand(kind: str, hand: str) -> str:
    """Qui a écrit cette lecture. Le V de l'INTF, *ut videtur*, veut dire « à ce qu'il semble »."""
    doubt = " ?" if hand.endswith("V") else ""
    hand = hand.rstrip("V").removeprefix("corrector")
    if kind == "orig":
        return f"1re main{doubt}"
    writer = "la même main" if hand == "firsthand" else f"correcteur {hand}".strip()
    return f"{'ou, ' if kind == 'altZ' else ''}{writer}{doubt}"


def mark_letters(text: str, mark: str) -> str:
    """Poser le signe sous ou sur chaque lettre du manuscrit, pas sur nos mots « perdu »."""
    marked = ("".join(letter + mark if letter.isalpha() else letter for letter in part) for part in text.split(LOST))
    return LOST.join(marked)


def tidy(text: str) -> str:
    text = re.sub(r"\s+", " ", text).replace("][", "").strip()
    text = re.sub(r"\[ (?=[^…])", " [", text).replace("  ", " ").strip()
    text = re.sub(r"(?<!…)\] \[(?!…)", " ", text)
    text = re.sub(r"(\[… perdu …\][ |]*)+(?=\[… perdu …\])", "", text)
    text = re.sub(r"\|( \|)+", "|", text)
    text = re.sub(r"(?<![:;]) +(?=[·˙,.])", "", text)
    text = re.sub(r" +", " ", text)
    return text if any(letter.isalpha() for letter in text.replace("perdu", "")) else ""


def verses(tei: str, words_are_tagged: bool = False) -> Iterator[dict]:
    """Chaque verset transcrit ; un bloc vide est un verset que l'INTF note omis par le manuscrit."""
    for label, attributes, block in re.findall(
        r'<ab\b[^<>]*?\bn="([^"]+)"([^<>]*)>(.*?)(?:</ab>|(?=<ab\b)|(?=</div>))', tei, re.DOTALL,
    ):
        place = re.fullmatch(r"B(\d\d)K(\d+)V(\d+)", label) or re.fullmatch(r"(\w+)\.(\d+)\.(\d+)", label)
        if not place:
            continue
        book = OSIS_BOOKS.get(place[1]) or BOOKS[int(place[1]) - 1]
        chapter, number = int(place[2]), int(place[3])
        row = {"ref": f"{book}.{chapter}.{number}", "c": chapter, "v": number}
        if number == 0:
            continue
        if attributes.endswith("/"):
            yield row | {"omis": True}
        elif text := tidy(read_tei(block, words_are_tagged)):
            yield row | {"t": text}
        elif words_are_tagged and re.search(rf"(?:^|>){OMITTED.pattern}", block):
            yield row | {"omis": True}


def renumbered(rows: Iterator[dict], name: str) -> Iterator[dict]:
    corrections = MISNUMBERED.get(name, {})
    for row in rows:
        reference = corrections.get(row["ref"], row["ref"])
        if reference is None:
            continue
        book, chapter, number = reference.split(".")
        yield row | {"ref": reference, "c": int(chapter), "v": int(number)}


def one_row_per_verse(rows: Iterator[dict]) -> list[dict]:
    """Recoller un verset coupé par un changement de page (‖), et n'écrire qu'une fois ce qui est saisi deux fois."""
    merged: dict[str, dict] = {}
    for row in rows:
        known = merged.setdefault(row["ref"], row)
        if known is row or "t" not in row:
            continue
        if "t" not in known:
            merged[row["ref"]] = row
        elif row["t"] not in known["t"].split(" ‖ "):
            known["t"] += f" ‖ {row['t']}"
    return list(merged.values())


def in_book_order(rows: list[dict]) -> list[dict]:
    return sorted(rows, key=lambda row: BOOKS.index(row["ref"].split(".")[0]))


def books_of(rows: list[dict]) -> list[str]:
    return list(dict.fromkeys(row["ref"].split(".")[0] for row in rows))


def titles(tei: str, words_are_tagged: bool = False) -> Iterator[dict]:
    """Le titre qu'un manuscrit donne au livre, au début ou à la fin."""
    for place, number, block in re.findall(r'<div type="(incipit|explicit)" n="B(\d\d)\w+"[^>]*>(.*?)</div>', tei, re.DOTALL):
        text = tidy(read_tei(block, words_are_tagged))
        if text and text != "null":
            yield {"ref": f"{BOOKS[int(number) - 1]}.{'titre' if place == 'incipit' else 'fin'}", "t": text}
    for number, chapter, block in re.findall(r'<ab\b[^<>]*n="B(\d\d)K([01])V0"[^<>]*>(.*?)</ab>', tei, re.DOTALL):
        if text := tidy(read_tei(block, words_are_tagged)):
            yield {"ref": f"{BOOKS[int(number) - 1]}.{'titre' if chapter == '0' else 'fin'}", "t": text}


def century(dating: str) -> int | None:
    """Le premier siècle que la datation de l'INTF nomme : « III/IV » donne 3."""
    numeral = re.search(r"[IVX]+", dating)
    if not numeral:
        return None
    values = [ROMAN[letter] for letter in numeral[0]]
    return sum(-value if value < max(values[place:]) else value for place, value in enumerate(values))


def fetch(url: str) -> bytes:
    return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=600).read()


def request(service: str, **parameters) -> bytes:
    return fetch(SERVICE + service + "?" + urllib.parse.urlencode(parameters))


def catalogue() -> list[dict]:
    """Papyrus (10001 et suivants) et codex à majuscules (20001 et suivants)."""
    path = LIBRARY / "liste.json"
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(request("metadata/liste/get/", detail="header", format="json"))
    listed = json.loads(path.read_text("utf-8"))["data"]["manuscripts"]["manuscript"]
    return [manuscript for manuscript in listed if 10000 < manuscript["docID"] < 30000]


def siglum(manuscript: dict) -> str:
    name = str(manuscript["gaNum"])
    return name if name.startswith(("P", "0")) or not name[0].isdigit() else f"0{name}"


def download() -> None:
    manuscripts = catalogue()
    for rank, manuscript in enumerate(manuscripts, 1):
        target = LIBRARY / f"{manuscript['docID']}.xml"
        if target.exists():
            continue
        try:
            content = request(
                "transcript/get/", docID=manuscript["docID"], indexContent="Matt-Rev", format="teiraw", joinParts="true",
            )
        except (urllib.error.URLError, TimeoutError) as error:
            print(f"{siglum(manuscript)} : {error}", file=sys.stderr)
            continue
        target.write_bytes(content)
        print(f"{rank}/{len(manuscripts)} {siglum(manuscript)} {len(content)}", flush=True)
        time.sleep(SECONDS_BETWEEN_REQUESTS)


def download_birmingham() -> None:
    shelf = LIBRARY.parent / "igntp"
    (shelf / "paul").mkdir(parents=True, exist_ok=True)
    if not (shelf / "john-greek.zip").exists():
        (shelf / "john-greek.zip").write_bytes(fetch(BIRMINGHAM_JOHN))
    if not (shelf / "zacynthius.xml").exists():
        (shelf / "zacynthius.xml").write_bytes(fetch(ZACYNTHIUS))
    for line in fetch(BIRMINGHAM_PAUL).decode().splitlines():
        address, timestamp = line.split()
        target = shelf / "paul" / address.rsplit("/", 1)[1]
        if target.exists() or not re.match(r"NT_GRC_(0|P)", target.name):
            continue
        try:
            target.write_bytes(fetch(f"{WEB_ARCHIVE}{timestamp}id_/{address}"))
        except (urllib.error.URLError, TimeoutError) as error:
            print(f"{target.name} : {error}", file=sys.stderr)
        time.sleep(SECONDS_BETWEEN_REQUESTS)


def birmingham_files() -> dict[str, list[str]]:
    """Par manuscrit, les fichiers TEI de l'IGNTP dont l'en-tête dit CC BY 4.0."""
    shelf = LIBRARY.parent / "igntp"
    files: dict[str, list[str]] = {}
    if (shelf / "john-greek.zip").exists():
        with zipfile.ZipFile(shelf / "john-greek.zip") as archive:
            for path in archive.namelist():
                if named := re.search(r"(?:^|/)04_((?:0|P)\w*)\.xml$", path):
                    files.setdefault(named[1], []).append(archive.read(path).decode("utf-8"))
    if (shelf / "zacynthius.xml").exists():
        files["040"] = [(shelf / "zacynthius.xml").read_text("utf-8")]
    for path in sorted((shelf / "paul").glob("*.xml")):
        files.setdefault(path.stem.split("_")[2], []).append(path.read_text("utf-8"))
    return {name: free for name, contents in files.items() if (free := [tei for tei in contents if "CC BY 4.0" in tei])}


def write() -> None:
    TRANSCRIPTIONS.mkdir(parents=True, exist_ok=True)
    for stale in TRANSCRIPTIONS.glob("*.jsonl"):
        stale.unlink()
    written, silent, withdrawn, refused = {}, [], [], []
    birmingham = birmingham_files()
    editions = json.loads((EDITIONS / "catalog.json").read_text("utf-8"))
    for manuscript in catalogue():
        name, path = siglum(manuscript), LIBRARY / f"{manuscript['docID']}.xml"
        content = path.read_text("utf-8") if path.exists() else ""
        found = one_row_per_verse(renumbered(verses(content), name))
        if found and LICENCE not in content:
            refused.append(name)
            found = []
        from_munster = books_of(found)
        named = one_row_per_verse(titles(content)) if found else []
        for tei in birmingham.get(name, []):
            found += [row for row in one_row_per_verse(verses(tei, words_are_tagged=True)) if row["ref"].split(".")[0] not in from_munster]
            named += [row for row in one_row_per_verse(titles(tei, words_are_tagged=True)) if row["ref"].split(".")[0] not in from_munster]
        transcribed, from_edition = books_of(found), []
        if name in editions:
            rows = [json.loads(line) for line in (EDITIONS / f"{name}.jsonl").read_text("utf-8").splitlines()]
            stops_short = STOPS_SHORT.get(name, set())
            found = [row for row in found if row["ref"] not in stops_short]
            known = {row["ref"] for row in found + named}
            rows = [row for row in rows if row["ref"] not in known]
            completed = {row["ref"].split(".")[0] for row in rows if "v" in row} & set(transcribed)
            named += [row for row in rows if "v" not in row]
            from_edition = books_of([row for row in rows if "v" in row])
            found = in_book_order(found + [row for row in rows if "v" in row]) if transcribed else [row for row in rows if "v" in row]
            if completed:
                found.sort(key=lambda row: (BOOKS.index(row["ref"].split(".")[0]), *((row["c"], row["v"]) if row["ref"].split(".")[0] in completed else (0, 0))))
        if not found:
            (silent if manuscript["orig"] else withdrawn).append(name)
            continue
        date = manuscript["orig"] or editions.get(name, {}).get("date", "")
        rows = [json.dumps(row, ensure_ascii=False, separators=(",", ":")) for row in named + found]
        (TRANSCRIPTIONS / f"{name}.jsonl").write_text("\n".join(rows) + "\n", "utf-8")
        written[name] = {
            "intf": manuscript["docID"], "nom": GREAT_CODICES.get(name), "date": date,
            "siecle": century(date), "livres": books_of(found),
            "igntp": [book for book in transcribed if book not in from_munster],
            "versets": sum("t" in row for row in found), "omis": sum("omis" in row for row in found),
        }
        if from_edition:
            written[name] |= editions[name] | {"livres_de_l_edition": from_edition}
    (TRANSCRIPTIONS / "catalog.json").write_text(json.dumps({
        "oeuvre": "Transcriptions de l'INTF (New Testament Virtual Manuscript Room) et de l'IGNTP",
        "attribution": (
            "Institut für Neutestamentliche Textforschung, Münster (INTF), et International Greek New Testament Project, "
            "Birmingham (IGNTP, les livres listés sous « igntp »), CC BY 4.0 ; ou l'édition du domaine public nommée sous « edition ». Converti du TEI par l'ONT : le texte n'est pas changé, sa notation l'est."
        ),
        "licence": "CC BY 4.0", "url": LICENCE, "depot_amont": SERVICE + "transcript/get/", "depot_igntp": BIRMINGHAM + "igntp/transcriptions.html",
        "manuscrits": written, "sans_transcription": silent,
        # L'INTF garde un numéro sans date quand il l'a retiré : le morceau porte maintenant le numéro d'un autre manuscrit.
        "numeros_retires": withdrawn,
    }, ensure_ascii=False, indent=1) + "\n", "utf-8")
    print(f"{len(written)} manuscrits, {sum(entry['versets'] for entry in written.values())} versets ; {len(silent)} sans transcription ; {len(withdrawn)} numéros retirés ; sans licence : {refused}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--telecharger", action="store_true")
    parser.add_argument("--ecrire", action="store_true")
    options = parser.parse_args()
    if not (options.telecharger or options.ecrire):
        parser.error("choisir --telecharger ou --ecrire")
    if options.telecharger:
        download()
        download_birmingham()
    if options.ecrire:
        write()
