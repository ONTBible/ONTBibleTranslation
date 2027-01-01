#!/usr/bin/env python3
"""Ranger dans le dépôt le texte des manuscrits grecs, tel que l'INTF l'a transcrit.

    python3 scripts/greek_transcriptions.py --telecharger   prendre à Münster ce qui manque
    python3 scripts/greek_transcriptions.py --ecrire        en faire sources/grc-manuscripts/

Un fichier par manuscrit, une ligne par verset : {"ref":"Jn.1.18","c":1,"v":18,"t":"…"}.
Un verset que le manuscrit saute porte "omis":true ; un titre, "ref":"Jn.titre" ou "Jn.fin".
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
from collections.abc import Iterator
from pathlib import Path

REPOSITORY = Path(__file__).resolve().parent.parent
TRANSCRIPTIONS = REPOSITORY / "sources/grc-manuscripts"
LIBRARY = Path(os.environ.get("ONT_MANUSCRIPTS", Path.home() / "ONTBible/manuscrits")) / "grec/entiers"
SERVICE = "https://ntvmr.uni-muenster.de/community/vmr/api/"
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
    "05": "Bezæ", "06": "Claromontanus", "032": "Washingtonianus",
}
# Versets que l'INTF range sous un faux numéro, trouvés en confrontant chaque verset à
# sources/grc-sblgnt/. None : le même texte est déjà transcrit sous le bon numéro.
MISNUMBERED = {
    "P41": {"Ac.28.28": "Ac.20.28", "Ac.28.29": "Ac.20.29", "Ac.28.30": None},
    "0209": {"2Co.6.2": None, "2Pe.1.2": None, "2Pe.1.3": None},
}
LOST = " [… perdu …] "
EMPTY_TAGS = {"lb", "cb", "pb", "gap", "space"}
# L'INTF a parfois tapé l'omicron avec le o latin, et laissé des espaces sans largeur.
LATIN_LOOKALIKES = str.maketrans({"o": "ο", "O": "Ο", "b": "β", "s": "ς", "\u200b": None, "↵": None})
ROMAN = {"I": 1, "V": 5, "X": 10}


def read_tei(source: str) -> str:
    """Le texte d'un bloc TEI, dans la notation du dépôt.

    L'INTF laisse parfois une balise ouverte, ou croise deux balises : un lecteur XML
    refuserait le verset entier. Ici, une fermeture clôt aussi ce qui restait ouvert dedans,
    et une fermeture sans ouverture est ignorée. Les balises de mots (`w`) n'apportent rien.
    """
    opened: list[tuple[str, dict[str, str], str]] = [("", {}, "")]

    def write(text: str) -> None:
        tag, attributes, inside = opened[-1]
        opened[-1] = tag, attributes, inside + text

    def close() -> None:
        write_closed = notation(*opened.pop())
        write(write_closed)

    for text, markup in re.findall(r"([^<]*)(<!--.*?-->|<[^<>]*>?)?", source, re.DOTALL):
        if "\0" not in text:  # restes d'un traitement de texte, collés dans une transcription
            write(html.unescape(text).translate(LATIN_LOOKALIKES))
        named = re.match(r"<(/?)(\w+)", markup)
        if not named or named[2] == "w":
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
    text = re.sub(r"(\[… perdu …\][ |]*)+(?=\[… perdu …\])", "", text)
    text = re.sub(r"\|( \|)+", "|", text)
    return text if any(letter.isalpha() for letter in text.replace("perdu", "")) else ""


def verses(tei: str) -> Iterator[dict]:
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
        elif text := tidy(read_tei(block)):
            yield row | {"t": text}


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


def titles(tei: str) -> Iterator[dict]:
    """Le titre qu'un manuscrit donne au livre, au début ou à la fin."""
    for place, number, block in re.findall(r'<div type="(incipit|explicit)" n="B(\d\d)\w+"[^>]*>(.*?)</div>', tei, re.DOTALL):
        text = tidy(read_tei(block))
        if text and text != "null":
            yield {"ref": f"{BOOKS[int(number) - 1]}.{'titre' if place == 'incipit' else 'fin'}", "t": text}
    for number, chapter, block in re.findall(r'<ab\b[^<>]*n="B(\d\d)K([01])V0"[^<>]*>(.*?)</ab>', tei, re.DOTALL):
        if text := tidy(read_tei(block)):
            yield {"ref": f"{BOOKS[int(number) - 1]}.{'titre' if chapter == '0' else 'fin'}", "t": text}


def century(dating: str) -> int | None:
    """Le premier siècle que la datation de l'INTF nomme : « III/IV » donne 3."""
    numeral = re.search(r"[IVX]+", dating)
    if not numeral:
        return None
    values = [ROMAN[letter] for letter in numeral[0]]
    return sum(-value if value < max(values[place:]) else value for place, value in enumerate(values))


def request(service: str, **parameters) -> bytes:
    url = SERVICE + service + "?" + urllib.parse.urlencode(parameters)
    question = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(question, timeout=600).read()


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


def write() -> None:
    TRANSCRIPTIONS.mkdir(parents=True, exist_ok=True)
    for stale in TRANSCRIPTIONS.glob("*.jsonl"):
        stale.unlink()
    written, silent, refused = {}, [], []
    for manuscript in catalogue():
        name, path = siglum(manuscript), LIBRARY / f"{manuscript['docID']}.xml"
        content = path.read_text("utf-8") if path.exists() else ""
        found = one_row_per_verse(renumbered(verses(content), name))
        if not found:
            silent.append(name)
            continue
        if LICENCE not in content:
            refused.append(name)
            continue
        named = one_row_per_verse(titles(content))
        rows = [json.dumps(row, ensure_ascii=False, separators=(",", ":")) for row in named + found]
        (TRANSCRIPTIONS / f"{name}.jsonl").write_text("\n".join(rows) + "\n", "utf-8")
        written[name] = {
            "intf": manuscript["docID"], "nom": GREAT_CODICES.get(name), "date": manuscript["orig"],
            "siecle": century(manuscript["orig"]), "livres": list(dict.fromkeys(row["ref"].split(".")[0] for row in found)),
            "versets": sum("t" in row for row in found), "omis": sum("omis" in row for row in found),
        }
    (TRANSCRIPTIONS / "catalog.json").write_text(json.dumps({
        "oeuvre": "New Testament Virtual Manuscript Room, transcriptions",
        "attribution": "Institut für Neutestamentliche Textforschung, Münster (INTF), CC BY 4.0. Converti du TEI par l'ONT : le texte n'est pas changé, sa notation l'est.",
        "licence": "CC BY 4.0", "url": LICENCE, "depot_amont": SERVICE + "transcript/get/",
        "manuscrits": written, "sans_transcription": silent,
    }, ensure_ascii=False, indent=1) + "\n", "utf-8")
    print(f"{len(written)} manuscrits, {sum(entry['versets'] for entry in written.values())} versets ; {len(silent)} sans transcription ; sans licence : {refused}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--telecharger", action="store_true")
    parser.add_argument("--ecrire", action="store_true")
    options = parser.parse_args()
    if not (options.telecharger or options.ecrire):
        parser.error("choisir --telecharger ou --ecrire")
    if options.telecharger:
        download()
    if options.ecrire:
        write()
