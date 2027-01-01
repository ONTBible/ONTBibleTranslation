#!/usr/bin/env python3
"""Ranger dans le dépôt le texte biblique des rouleaux du désert de Juda.

    python3 scripts/judean_desert_scrolls.py

Il vient des transcriptions de Martin Abegg (ETCBC/dss, CC BY-NC 4.0). La clause non
commerciale est tenue : l'app et le site sont gratuits et le resteront.

Un fichier par rouleau, une ligne par verset :
{"ref":"Isa.9.5","c":9,"v":5,"ou":"8:23-24","t":"…"}. `ou` dit le fragment ou la colonne,
puis les lignes. La notation de `t` est décrite dans sources/README.md.

==On ne prend que ce que le cuir porte.== Les lettres que les éditeurs modernes restituent
deviennent « […] » : elles sont leur travail, non celui du scribe.
"""
import hashlib
import json
import os
import re
import sys
import urllib.request
from collections.abc import Iterator
from itertools import groupby
from pathlib import Path

REPOSITORY = Path(__file__).resolve().parent.parent
SCROLLS = REPOSITORY / "sources/he-judean-desert"
LIBRARY = Path(os.environ.get("ONT_MANUSCRIPTS", Path.home() / "ONTBible/manuscrits")) / "qumran/2.0.10"
COMMIT = "10eef762bdad862305947e17e8c34b29c0a86604"
UPSTREAM = f"https://raw.githubusercontent.com/ETCBC/dss/{COMMIT}/tf/2.0.10/"
SHA256 = {
    "otype": "4f313ee84bb61c9a3adb1fa15acddac781807b7fa59df9d02fb38014174e069a",
    "oslots": "582165e4f8450677d457816b78225a2d35ad1617e9e97fb98abd9d70ebfd3818",
    "scroll": "e39d8d38b3f616a4054af682c6191ce1b9acd977f3369fb8f567b6182dbeaf2a",
    "fragment": "5d1a3177113f4623cb7960af4a589c3a7f375d611f24660d20ff6f74af570bae",
    "line": "41c82b80c5230491dc4081e266c7c2ebe01ce3ecfb12c696f3eda82ac1c39f0b",
    "book": "8f075ca9c34167260a911c6bc33fe09088a6cb6abfa19fe50592df58a546d773",
    "chapter": "4b25d3fef227f30b85ba203f10145e0ae072be7547fed6282c64aeddfc78b4f8",
    "verse": "d8ad61f1cb0690792b31115c24105d240a4fc5fb0cbea719c1d7a8adc4eab251",
    "after": "8032b08c993a20ce3516c7a9058a26db452c008aaa096506a60243cfd94c705e",
    "glyph": "b6dc988801e7145791db68c3004c0c39f30544c97bf3a473a3e18ab96e8d2b92",
    "type": "0df955242141dc68f2cf161e7abacf2758adad072196019d38990e23712e7a49",
    "rec": "6ff8311ff809584081f9dd66c5570e353a552b16583bcb30a6c245b5e6fcf335",
    "rem": "921e78e2dca9607254675b432faca8e44742e7aec571267c8ce9c4cb2326cdf9",
    "cor": "fd1f6897a43b242b5ca75823cadb8adfd9a74bff92aaec0a4412dd3c7a11b2d7",
    "unc": "cc7a591edc46c0b38c3aa279fb23051cf2701bccee46cd1f451f0e0cccbb952e",
    "vac": "f193cf146850d34030e6c12e19f7b6f8cf3f96eb586214532f554ed7c92555f9",
}

# Les noms d'Abegg → ceux de sources/he-wlc/. Le reste (4Q57, PAM43113…) est du texte sans verset.
BOOKS = {
    "Gen": "Gen", "Ex": "Exod", "Lev": "Lev", "Num": "Num", "Deut": "Deut", "Josh": "Josh", "Judg": "Judg",
    "1Sam": "1Sam", "2Sam": "2Sam", "1Kgs": "1Kgs", "2Kgs": "2Kgs", "Is": "Isa", "Jer": "Jer", "Ezek": "Ezek",
    "Hos": "Hos", "Joel": "Joel", "Amos": "Amos", "Obad": "Obad", "Jonah": "Jonah", "Mic": "Mic", "Nah": "Nah",
    "Hab": "Hab", "Zeph": "Zeph", "Hag": "Hag", "Zech": "Zech", "Mal": "Mal", "Ps": "Ps", "Job": "Job",
    "Prov": "Prov", "Ruth": "Ruth", "Song": "Song", "Eccl": "Eccl", "Lam": "Lam", "Esth": "Esth", "Dan": "Dan",
    "Ezra": "Ezra", "Neh": "Neh", "1Chr": "1Chr", "2Chr": "2Chr",
}
LOST, BLANK = "[…]", "▢▢▢"
UNCERTAIN = "\u05af"  # le petit cercle des éditions, au-dessus de la lettre


def expand(nodes: str) -> list[int]:
    numbers: list[int] = []
    for part in nodes.split(","):
        first, _, last = part.partition("-")
        numbers.extend(range(int(first), int(last or first) + 1))
    return numbers


class AbeggTranscriptions:
    """Text-Fabric : chaque trait (`glyph`, `rec`, `line`…) est un fichier, une valeur par nœud."""

    FEATURES = (
        "otype", "oslots", "scroll", "fragment", "line", "book", "chapter", "verse", "after",
        "glyph", "type", "rec", "rem", "cor", "unc", "vac",
    )

    def __init__(self) -> None:
        self.values = {name: self._read(name) for name in self.FEATURES if name != "otype"}
        self.ranges = {}
        for row in self._body("otype"):
            nodes, _, kind = row.partition("\t")
            if kind:
                first, _, last = nodes.partition("-")
                self.ranges[kind] = range(int(first), int(last) + 1)

    def _body(self, name: str) -> list[str]:
        path = LIBRARY / f"{name}.tf"
        if not path.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
            question = urllib.request.Request(UPSTREAM + path.name, headers={"User-Agent": "Mozilla/5.0"})
            path.write_bytes(urllib.request.urlopen(question, timeout=300).read())
        content = path.read_bytes()
        if hashlib.sha256(content).hexdigest() != SHA256[name]:
            raise SystemExit(f"{path} n'est pas le fichier relu : empreinte inattendue")
        return content.decode("utf-8").split("\n\n", 1)[1].rstrip("\n").split("\n")

    def _read(self, name: str) -> dict[int, str]:
        values, node = {}, self._first_node(name)
        for row in self._body(name):
            nodes, tab, value = row.rpartition("\t")
            span = expand(nodes) if tab else [node + 1]
            values.update(dict.fromkeys(span, value))
            node = span[-1]
        return values

    def _first_node(self, name: str) -> int:
        """Les signes sont les premiers nœuds ; `oslots` commence juste après le dernier signe."""
        if name != "oslots":
            return 0
        signs = next(row for row in self._body("otype") if row.endswith("\tsign"))
        return int(signs.partition("\t")[0].partition("-")[2])

    def owner_of_sign(self, kind: str) -> dict[int, int]:
        return {sign: node for node in self.ranges[kind] for sign in expand(self.values["oslots"][node])}


def letter(source: AbeggTranscriptions, sign: int) -> str:
    """Ce que le cuir porte à cet endroit, dans la notation du dépôt."""
    value = source.values
    kind = value["type"].get(sign)
    if sign in value["vac"]:
        return f" {BLANK} "
    if kind in ("sep", "punct", "empty", "term", "add"):
        return ""
    by_modern_editor = sign in value["rec"] or value["cor"].get(sign) == "1"
    if by_modern_editor or kind in ("missing", "unc"):
        return LOST
    written = value["glyph"].get(sign, "")
    if sign in value["unc"]:
        written += UNCERTAIN
    if value["rem"].get(sign) == "2":
        return f"⟦{written}⟧"
    if value["cor"].get(sign) == "3":
        return f"⁽{written}⁾"
    if value["cor"].get(sign) == "2":
        return f"⟨{written}⟩"
    return written


def tidy(text: str) -> str:
    text = re.sub(r"⟧⟦|⁾⁽|⟩⟨", "", text)
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"(\[…\])(?:[ |]*\[…\])+", r"\1", text)
    return text.strip(" |‖")


def has_letter(text: str) -> bool:
    return any("א" <= sign <= "ת" for sign in text)


def verses(source: AbeggTranscriptions) -> Iterator[tuple[str, dict]]:
    value = source.values
    scroll_of, fragment_of, line_of, word_of = (source.owner_of_sign(kind) for kind in ("scroll", "fragment", "line", "word"))
    last_sign_of_word = {word: expand(value["oslots"][word])[-1] for word in source.ranges["word"]}

    def place(sign: int) -> tuple | None:
        word = word_of.get(sign)
        book = BOOKS.get(value["book"].get(word, ""))
        chapter, number = value["chapter"].get(word, ""), value["verse"].get(word, "")
        if book and chapter.isdigit() and number.isdigit():
            return scroll_of[sign], book, int(chapter), int(number)
        return None

    places, current = [], None
    for sign in source.ranges["sign"]:
        # Un blanc ou une fin de ligne n'est dans aucun mot : il reste au verset en cours.
        between_words = sign not in word_of and current and scroll_of.get(sign) == current[0]
        current = current if between_words else place(sign)
        places.append((current, sign))
    for where, signs in groupby(places, key=lambda pair: pair[0]):
        if where is None:
            continue
        text, spans, previous = "", [], None
        for _, sign in signs:
            written, line = letter(source, sign), line_of.get(sign)
            if written and line != previous:
                fragment = value["fragment"][fragment_of[sign]].removeprefix("f")
                number = value["line"].get(line, "?")
                if spans and spans[-1][0] == fragment:
                    spans[-1][2] = number
                    text += " | "
                else:
                    text += " ‖ " if spans else ""
                    spans.append([fragment, number, number])
                previous = line
            text += written
            word = word_of.get(sign)
            if word and last_sign_of_word[word] == sign and value["after"].get(word):
                text += " "
        text = tidy(text)
        if has_letter(text):
            scroll, book, chapter, number = where
            spot = " ‖ ".join(f"{part}:{first}" + (f"-{last}" if last != first else "") for part, first, last in spans)
            yield value["scroll"][scroll], {"ref": f"{book}.{chapter}.{number}", "c": chapter, "v": number, "ou": spot, "t": text}


def one_row_per_verse(rows: list[dict]) -> list[dict]:
    """Un verset que le rouleau porte en plusieurs morceaux devient une ligne, séparée par ‖."""
    merged: dict[str, dict] = {}
    for row in rows:
        known = merged.setdefault(row["ref"], row)
        if known is not row:
            known["ou"] += f" ‖ {row['ou']}"
            known["t"] += f" ‖ {row['t']}"
    return list(merged.values())


def main() -> None:
    source = AbeggTranscriptions()
    scrolls: dict[str, list[dict]] = {}
    for scroll, row in verses(source):
        scrolls.setdefault(scroll, []).append(row)
    SCROLLS.mkdir(parents=True, exist_ok=True)
    for stale in SCROLLS.glob("*.jsonl"):
        stale.unlink()
    catalog = {}
    for scroll, pieces in scrolls.items():
        rows = one_row_per_verse(pieces)
        name = scroll.replace("/", "-")
        lines = [json.dumps(row, ensure_ascii=False, separators=(",", ":")) for row in rows]
        (SCROLLS / f"{name}.jsonl").write_text("\n".join(lines) + "\n", "utf-8")
        catalog[name] = {"livres": list(dict.fromkeys(row["ref"].split(".")[0] for row in rows)), "versets": len(rows)}
    (SCROLLS / "catalog.json").write_text(json.dumps({
        "oeuvre": "Rouleaux bibliques du désert de Juda",
        "attribution": (
            "Transcription de Martin G. Abegg, Jr., James E. Bowley et Edward M. Cook, éditée par Jarod Jacobs, "
            "Martijn Naaijer et Dirk Roorda (ETCBC/dss), CC BY-NC 4.0. Les restitutions des éditeurs modernes ont été retirées."
        ),
        "licence": "CC BY-NC 4.0", "url": "https://creativecommons.org/licenses/by-nc/4.0/",
        "depot_amont": f"https://github.com/ETCBC/dss/tree/{COMMIT}/tf/2.0.10", "sha256": SHA256, "manuscrits": catalog,
    }, ensure_ascii=False, indent=1) + "\n", "utf-8")
    print(f"{len(catalog)} rouleaux, {sum(entry['versets'] for entry in catalog.values())} versets", file=sys.stderr)


if __name__ == "__main__":
    main()
