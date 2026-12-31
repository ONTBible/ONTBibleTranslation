#!/usr/bin/env python3
"""Importe l'araméen de Qumrân, témoin du *Sefar Gibbaraya* (Livre des Géants).

    ./scripts/importer-l-arameen-de-sefar-gibbaraya.py [--depuis <dossier>]

Rend **1** si un fichier amont n'est plus celui qui a été relu.

## Ce qu'on prend, et ce qu'on laisse

Les transcriptions de Martin Abegg, au format Text-Fabric (`ETCBC/dss`,
CC BY-NC 4.0). Elles ne paraissent que dans l'app et sur le site, qui sont
gratuits : la clause non commerciale est tenue (décision de Gloire du
31 août 2026). L'imprimé n'a aucun texte source.

==On ne prend que ce que le cuir porte.== Les mots que les éditeurs modernes
restituent entre crochets (`rec`) sont remplacés par « […] » : ils sont leur
travail, non celui du scribe, et un lecteur les prendrait pour le manuscrit.
Une lettre effacée par le scribe (`rem`) n'est pas reprise non plus.

## Un témoin en morceaux

Il n'a ni chapitre ni verset. Un bloc est un fragment, ou une scène quand un
fragment en porte plusieurs (`SCENES`). `c` numérote les blocs, `v` vaut 0
comme pour le grec de Tischendorf, et `label` dit où lire le bloc sur le
manuscrit. La table `sources/vis-a-vis/arc-abegg/` dit quel verset ONT fait
face à quel bloc.

Un fragment où il reste moins de `MIN_LETTERS` lettres sûres n'est pas repris :
il n'y a rien à y lire.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import urllib.request
from pathlib import Path

COMMIT = "10eef762bdad862305947e17e8c34b29c0a86604"
VERSION = "2.0.10"
URL = f"https://raw.githubusercontent.com/ETCBC/dss/{COMMIT}/tf/{VERSION}/"
SHA256: dict[str, str] = {
    "scroll": "e39d8d38b3f616a4054af682c6191ce1b9acd977f3369fb8f567b6182dbeaf2a",
    "fragment": "5d1a3177113f4623cb7960af4a589c3a7f375d611f24660d20ff6f74af570bae",
    "line": "41c82b80c5230491dc4081e266c7c2ebe01ce3ecfb12c696f3eda82ac1c39f0b",
    "glyph": "b6dc988801e7145791db68c3004c0c39f30544c97bf3a473a3e18ab96e8d2b92",
    "type": "0df955242141dc68f2cf161e7abacf2758adad072196019d38990e23712e7a49",
    "rec": "6ff8311ff809584081f9dd66c5570e353a552b16583bcb30a6c245b5e6fcf335",
    "rem": "921e78e2dca9607254675b432faca8e44742e7aec571267c8ce9c4cb2326cdf9",
    "after": "8032b08c993a20ce3516c7a9058a26db452c008aaa096506a60243cfd94c705e",
    "oslots": "582165e4f8450677d457816b78225a2d35ad1617e9e97fb98abd9d70ebfd3818",
}

SOURCE_KEY = "arc-abegg"
BOOK_KEY = "SefarGibbaraya"
ONT_NUMBER = 37
SLUG = "sefar-gibbaraya"
MANUSCRIPTS = ["1Q23", "1Q24", "2Q26", "4Q203", "4Q530", "4Q531", "4Q532", "4Q533", "6Q8"]
MIN_LETTERS = 12

# Les fragments qui portent plusieurs scènes : première et dernière ligne.
SCENES = {
    ("4Q203", "f8"): [(1, 5), (6, 15)],
    ("4Q530", "f2ii+6_12(?)"): [(1, 5), (6, 12), (13, 15), (16, 20), (21, 24)],
}

SCROLLS = range(1605868, 1606869)
LINES = range(1552973, 1605868)
FRAGMENTS = range(1531341, 1542523)
WORDS = range(1606869, 2107864)
LAST_SIGN = 1430241

LACUNA = "[…]"
VAULT = Path(__file__).resolve().parent.parent


def fetch(name: str, source_dir: Path | None) -> bytes:
    file = f"{name}.tf"
    if source_dir is not None:
        return (source_dir / file).read_bytes()
    request = urllib.request.Request(URL + file, headers={"User-Agent": "ont-sources"})
    return urllib.request.urlopen(request, timeout=120).read()


def expand(spec: str) -> list[int]:
    numbers: list[int] = []
    for part in spec.split(","):
        first, _, last = part.partition("-")
        numbers.extend(range(int(first), int(last or first) + 1))
    return numbers


def read_feature(data: bytes, first_node: int = 1) -> dict[int, str]:
    """Une valeur par ligne ; sans numéro de nœud, c'est le nœud suivant."""
    values: dict[int, str] = {}
    _, _, body = data.decode("utf-8").partition("\n\n")
    node = first_node - 1
    for row in body.split("\n"):
        spec, tab, value = row.partition("\t")
        nodes = expand(spec) if tab else [node + 1]
        for node in nodes:
            values[node] = value if tab else spec
    return values


class Corpus:
    def __init__(self, source_dir: Path | None):
        self.changed: list[str] = []
        names = ["scroll", "fragment", "line", "glyph", "type", "rec", "rem", "after"]
        for name in names:
            setattr(self, name, read_feature(self._read(name, source_dir)))
        self.slots = read_feature(self._read("oslots", source_dir), LAST_SIGN + 1)

    def _read(self, name: str, source_dir: Path | None) -> bytes:
        data = fetch(name, source_dir)
        if hashlib.sha256(data).hexdigest() != SHA256.get(name):
            self.changed.append(name)
        return data

    def signs(self, node: int) -> list[int]:
        return expand(self.slots[node])

    def surviving_letter(self, sign: int) -> str:
        is_letter = self.type.get(sign) == "cons"
        if is_letter and sign not in self.rec and sign not in self.rem:
            return self.glyph[sign]
        return ""

    def is_lost(self, sign: int) -> bool:
        if sign in self.rem or self.type.get(sign) in ("sep", "punct", "add"):
            return False
        if self.type.get(sign) == "empty":
            return False
        return sign in self.rec or self.type.get(sign) in ("missing", "unc")

    def word_text(self, word: int) -> str:
        text = ""
        for sign in self.signs(word):
            if letter := self.surviving_letter(sign):
                text += letter
            elif self.is_lost(sign) and not text.endswith(LACUNA):
                text += LACUNA
        return text

    def line_words(self, morphemes: list[int]) -> list[str]:
        """L'amont coupe « בארעא » en ב + ארע + א : on recolle ce que rien ne sépare."""
        words, pending = [], ""
        for morpheme in morphemes:
            text = self.word_text(morpheme)
            joined = pending + text
            pending = joined.replace(LACUNA + LACUNA, LACUNA)
            if morpheme in self.after:
                words.append(pending)
                pending = ""
        words.append(pending)
        return words


def tidy(words: list[str]) -> list[str]:
    """Une lacune par trou : « […] […] » ne dit rien de plus que « […] »."""
    kept: list[str] = []
    for word in words:
        if not word or (word == LACUNA and kept and kept[-1] == LACUNA):
            continue
        kept.append(word)
    return kept


def fragment_label(name: str) -> str:
    plain = name.removeprefix("f").replace("_", "-").replace("(?)", "")
    for roman in ("ii", "i"):
        plain = plain.replace(roman, f" {roman} ") if roman in plain else plain
        if roman in plain:
            break
    plain = " ".join(plain.replace("+", " + ").split())
    return f"fragment{'s' if '+' in plain or '-' in plain else ''} {plain}"


def read_blocks(corpus: Corpus) -> list[dict]:
    scrolls = {corpus.scroll[node]: corpus.signs(node) for node in SCROLLS}
    line_words: dict[int, list[int]] = {}
    line_of_sign = {sign: node for node in LINES for sign in corpus.signs(node)}
    for word in WORDS:
        line_words.setdefault(line_of_sign.get(corpus.signs(word)[0], 0), []).append(word)

    blocks: list[dict] = []
    for manuscript in MANUSCRIPTS:
        first, last = scrolls[manuscript][0], scrolls[manuscript][-1]
        for node in FRAGMENTS:
            signs = corpus.signs(node)
            if not first <= signs[0] <= last:
                continue
            name = corpus.fragment[node]
            lines = sorted({line_of_sign[sign] for sign in signs if sign in line_of_sign})
            numbered = [(int(corpus.line[line]), line) for line in lines if corpus.line[line].isdigit()]
            scenes = SCENES.get((manuscript, name), [(0, 999)])
            for start, end in scenes:
                nodes = [line for number, line in numbered if start <= number <= end]
                words = tidy([w for line in nodes for w in corpus.line_words(line_words.get(line, []))])
                if sum(len(w.replace(LACUNA, "")) for w in words) < MIN_LETTERS:
                    continue
                label = f"{manuscript}, {fragment_label(name)}"
                if len(scenes) > 1:
                    label += f", lignes {start} à {end}"
                number = len(blocks) + 1
                blocks.append({
                    "ref": f"{BOOK_KEY}.{number}.0", "c": number, "v": 0,
                    "label": label, "w": [{"t": w} for w in words],
                })
    return blocks


def manifest_entry(blocks: list[dict]) -> dict:
    word_count = sum(len(block["w"]) for block in blocks)
    return {
        "nom": "Livre des Géants — l'araméen de Qumrân",
        "langue": "arc",
        "temoin": (
            "antique et en morceaux : des copies araméennes trouvées à Qumrân, du Iᵉʳ siècle "
            "avant l'ère au début du Iᵉʳ siècle de l'ère. Aucune n'est entière."
        ),
        "texte": {
            "oeuvre": "manuscrits 1Q23, 1Q24, 2Q26, 4Q203, 4Q530 à 4Q533 et 6Q8",
            "licence": "texte antique",
        },
        "saisie": {
            "oeuvre": (
                "Martin G. Abegg, Jr., James E. Bowley et Edward M. Cook ; "
                "converti par Jarod Jacobs, Martijn Naaijer et Dirk Roorda (ETCBC/dss)"
            ),
            "url": f"https://github.com/ETCBC/dss/tree/{COMMIT}/tf/{VERSION}",
            "commit": COMMIT,
            "sha256": SHA256,
            "licence": "CC BY-NC 4.0",
        },
        "analyse": {
            "champ": None, "oeuvre": None,
            "licence": "aucune — la morphologie d'Abegg n'est pas importée", "copyleft": False,
        },
        "attribution": (
            "Fragments araméens du Livre des Géants : transcription de M. G. Abegg, J. E. Bowley "
            "et E. M. Cook, éditée par J. Jacobs, M. Naaijer et D. Roorda (ETCBC/dss), CC BY-NC 4.0. "
            "Les restitutions des éditeurs modernes ont été retirées."
        ),
        "lecon": "ce que le manuscrit porte ; « […] » marque ce qui est perdu ou restitué par un moderne.",
        "decoupage": (
            "une ligne par fragment ou par scène, sans versets (v: 0) ; « label » donne le manuscrit "
            "et le fragment. La table sources/vis-a-vis/arc-abegg/ dit quel verset ONT fait face à quel bloc."
        ),
        "totaux": {"livres": 1, "versets": len(blocks), "mots": word_count},
        "livres": {
            BOOK_KEY: {"ont": ONT_NUMBER, "slug": SLUG, "versets": len(blocks), "mots": word_count}
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--depuis", type=Path, help="lire une copie locale des fichiers amont")
    args = parser.parse_args()

    corpus = Corpus(args.depuis)
    if corpus.changed:
        print(f"fichiers amont changés : {', '.join(corpus.changed)}", file=sys.stderr)
        return 1

    blocks = read_blocks(corpus)
    out_dir = VAULT / "sources" / SOURCE_KEY
    out_dir.mkdir(parents=True, exist_ok=True)
    with (out_dir / f"{BOOK_KEY}.jsonl").open("w", encoding="utf-8") as out:
        for block in blocks:
            out.write(json.dumps(block, ensure_ascii=False, separators=(",", ":")) + "\n")

    manifest_path = VAULT / "sources" / "MANIFEST.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["sources"][SOURCE_KEY] = manifest_entry(blocks)
    manifest_path.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"{len(blocks)} blocs, {manifest['sources'][SOURCE_KEY]['totaux']['mots']} mots")
    return 0


if __name__ == "__main__":
    sys.exit(main())
