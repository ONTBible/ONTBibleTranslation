#!/usr/bin/env python3
"""Écrit, à côté de chaque nom et de chaque mot d'or, sa transcription dans l'écriture du lecteur.

    python3 scripts/transcriptions/poser.py ja       <fiches sans transcription> <sortie>
    python3 scripts/transcriptions/poser.py zh-Hans  <fiches sans transcription> <sortie>

L'entrée est toujours une fiche NUE : le script ne reconnaît pas une fiche déjà
transcrite, et la relancer sur sa propre sortie écrirait tout en double.

Décision de l'auteur du 24 décembre 2026 : la forme latine reste, l'écriture du
pays se met à côté, « partout, à chaque fois ». YHWH n'en reçoit jamais : une
transcription choisirait des voyelles.
"""
import collections
import importlib
import pathlib
import re
import sys
import unicodedata

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
MODULES = {"ja": "kana", "zh-Hans": "hanzi"}

# Sections that show the letters themselves, or that the pipeline parses.
SKIPPED_SECTIONS = {"## 発音", "## 读音", "## Source", "## Formes"}
LEGEND_GOES_BEFORE = {"ja": "## 最初の一語を、一歩ずつ", "zh-Hans": "## 第一个词，一步一步来"}

LETTER = "A-Za-zÀ-ÖØ-öø-ɏəʾʿḀ-ỿ\u0300-\u036f"
WORD = re.compile(f"[{LETTER}]+")
LATIN_RUN = re.compile(f"[{LETTER}]+(?:[- ][{LETTER}]+)*")
ONT_ONLY_LETTER = re.compile("[ʾʿāīūōəăĕŏřḥē]")
# (*translitération* / original script), the form the pipeline reads as one node.
LEVEL_THREE = (
    r"[（(]\*[^*\n]+\* ?/ ?[^()（）\n]*[\u0590-\u05ff\u0370-\u03ff\u1f00-\u1fff][^()（）\n]*[)）]"
)
LINK = re.compile(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]")
SEGMENT = re.compile(
    rf"(?P<level_three>{LEVEL_THREE})|(?P<link>\[\[[^\]]*\]\])"
    r"|(?P<opaque>\[[^\]\[]*\]\([^)]*\)|https?://\S+|`[^`]*`)"
    rf"|(?P<gold>\*\*[^*\n]+\*\*)|(?P<run>{LATIN_RUN.pattern})"
)
# Letters neither table holds: a Slavonic c and j, an Akkadian û.
READ_AS = {"zucheus": "zukheus", "joavon": "yoavon", "nabû": "nabū"}


class Transcriber:
    def __init__(self, language, sheets):
        self.table = importlib.import_module(MODULES[language])
        self.titles = {key: text.split("\n")[0][2:] for key, text in sheets.items()}
        self.known = self._known_forms(sheets)
        self.count = collections.Counter()
        self.refused = collections.Counter()

    def _known_forms(self, sheets):
        """Every form that is a title, a link label or a gold word somewhere."""
        known = set()
        for key, text in sheets.items():
            known.update(LATIN_RUN.findall(self.titles[key]))
            for link in LINK.finditer(text):
                known.update(LATIN_RUN.findall(link[2] or ""))
            for gold in re.findall(r"\*\*([^*\n]+)\*\*", text):
                known.update(LATIN_RUN.findall(gold))
        return known

    def script(self, latin):
        if "yhwh" in latin.lower():
            return ""
        try:
            return self.table.encoder(latin)
        except Exception:
            if latin.lower() in READ_AS:
                return self.table.encoder(READ_AS[latin.lower()])
            self.refused[latin] += 1  # never a script that does not read back exactly
            return ""

    def is_known(self, form):
        return bool({form, form[:1].upper() + form[1:], form[:1].lower() + form[1:]} & self.known)

    def names_in(self, run):
        """The names inside a stretch of Latin letters: [(start, end, script)], longest first."""
        words = [match.span() for match in WORD.finditer(run)]
        found, first = [], 0
        while first < len(words):
            for last in range(len(words), first, -1):
                start, end = words[first][0], words[last - 1][1]
                if self.is_known(run[start:end]):
                    found.append((start, end, self.script(run[start:end])))
                    first = last
                    break
            else:
                first += 1
        found = [name for name in found if name[2]]
        others = [run[a:b] for a, b in words if not any(s <= a < e for s, e, _ in found)]
        if not found or not others:
            return found
        if all(ONT_ONLY_LETTER.search(word) for word in others):
            end = words[-1][1]  # a Hebrew phrase: whole, never by halves
            whole = self.script(run[:end])
            return [(0, end, whole)] if whole else found
        if any("yhwh" not in word.lower() for word in others):
            # A foreign title that happens to hold a plain word we know.
            return [name for name in found if ONT_ONLY_LETTER.search(run[name[0]:name[1]])]
        return found

    def whole(self, form):
        """The script of a form that is one name from end to end, or ''."""
        names = self.names_in(form) if LATIN_RUN.fullmatch(form) else []
        return names[0][2] if len(names) == 1 and names[0][:2] == (0, len(form)) else ""

    def label(self, text):
        """A link label that mixes a name with words of the reader's language."""
        for run in reversed(list(LATIN_RUN.finditer(text))):
            for _, end, script in reversed(self.names_in(run[0])):
                text = insert(text, run.start() + end, script)
        return text

    def line(self, line):
        segments = list(SEGMENT.finditer(line))
        insertions, relabelled = [], []
        for index, segment in enumerate(segments):
            kind, text, end = segment.lastgroup, segment[0], segment.end()
            following = segments[index + 1] if index + 1 < len(segments) else None
            # « **mot** (*mot* / עברית) » : the script goes once, after the Hebrew.
            waits = (following and following.lastgroup == "level_three"
                     and re.fullmatch("[=* ]{0,4}", line[end:following.start()]))
            if kind == "opaque":
                continue
            if kind == "level_three":
                script = self.whole(re.match(r"[（(]\*([^*]+)\*", text)[1])
                insertions += [(end, script)] if script else []
            elif kind == "link":
                target, label = LINK.fullmatch(text).groups()
                shown = label if label is not None else target
                script = self.whole(shown) or (self.script(shown) if label is None else "")
                if script:
                    insertions += [] if waits else [(end, script)]
                elif label is not None:
                    relabelled.append((segment.start(), end, f"[[{target}|{self.label(label)}]]"))
            elif kind == "gold":
                script = self.whole(text[2:-2])
                insertions += [(end, script)] if script and not waits else []
            else:
                for _, stop, script in self.names_in(text):
                    if not (waits and stop == len(text)):
                        insertions.append((segment.start() + stop, script))
        self.count.update(noms=len(insertions), étiquettes=len(relabelled))
        edits = [(at, at, script) for at, script in insertions] + relabelled
        for start, stop, text in sorted(edits, reverse=True):
            line = insert(line, start, text) if start == stop else line[:start] + text + line[stop:]
        return line

    def sheet(self, text):
        lines, skipped = [], False
        for line in text.split("\n"):
            if line.startswith("## "):
                skipped = line.strip() in SKIPPED_SECTIONS
            lines.append(line if skipped else self.line(line))
        return "\n".join(lines)


def insert(line, at, script):
    """Put （script） at a position, joining a parenthesis that already opens there."""
    closes_italic = line[at:at + 1] == "*" and line[at:at + 2] != "**"
    if closes_italic and line[:at].replace("**", "").count("*") % 2:
        at += 1
    rest = line[at:]
    opened = re.match(r" ?[（(]", rest)
    if opened and not re.match(LEVEL_THREE, rest.lstrip()):
        return line[:at] + "（" + script + "；" + close_full_width(rest[opened.end():])
    if re.match(r" [^\s\x00-\x7f]", rest) or re.match(r" [*=]*[\u4e00-\u9fff]", rest):
        rest = rest[1:]  # a full-width parenthesis carries its own space
    return line[:at] + "（" + script + "）" + rest


def close_full_width(rest):
    depth = 0
    for index, char in enumerate(rest):
        if char in "(（":
            depth += 1
        elif char in ")）":
            if depth == 0:
                return rest[:index] + "）" + rest[index + 1:]
            depth -= 1
    return rest


def main(language, source, target):
    sheets = {path.stem: unicodedata.normalize("NFC", path.read_text())
              for path in sorted(pathlib.Path(source).glob("*.md"))}
    transcriber = Transcriber(language, sheets)
    target = pathlib.Path(target)
    target.mkdir(parents=True, exist_ok=True)
    for key, text in sheets.items():
        text = transcriber.sheet(text)
        if key == "prononciation":
            heading = "\n" + LEGEND_GOES_BEFORE[language] + "\n"
            assert text.count(heading) == 1, heading
            legend = (HERE / f"legende-{language}.md").read_text().rstrip("\n")
            text = text.replace(heading, "\n" + legend + "\n" + heading)
        (target / f"{key}.md").write_text(text)
    print(language, len(sheets), "fiches", dict(transcriber.count))
    for latin, times in transcriber.refused.most_common():
        print("  sans transcription :", latin, times)


if __name__ == "__main__":
    main(*sys.argv[1:4])
