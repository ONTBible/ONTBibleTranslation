#!/usr/bin/env python3
"""Relève les renvois où l'hébreu et les Bibles françaises ne numérotent pas
pareil, et qui n'écrivent qu'un des deux numéros (CLAUDE.md §2.6).

    python3 scripts/numerotation.py            liste ce qui manque
    python3 scripts/numerotation.py --context  avec la phrase autour

Il ne corrige rien : un numéro seul peut être celui de l'hébreu ou celui des
Bibles françaises, et seul le verset le dit."""
import glob
import re
import sys

from vault_trees import DRAFTS, IN_WRITING, LOCKED

# livre: (chapitre, premier, dernier) hébreu -> (chapitre, premier) français
SHIFTS = {
    "Genèse": [((32, 1, 1), (31, 55)), ((32, 2, 33), (32, 1))],
    "Exode": [((7, 26, 29), (8, 1)), ((8, 1, 28), (8, 5)), ((21, 37, 37), (22, 1)), ((22, 1, 30), (22, 2))],
    "Lévitique": [((5, 20, 26), (6, 1)), ((6, 1, 23), (6, 8))],
    "Nombres": [((17, 1, 15), (16, 36)), ((17, 16, 28), (17, 1)), ((30, 1, 1), (29, 40)), ((30, 2, 17), (30, 1))],
    "Deutéronome": [((13, 1, 1), (12, 32)), ((13, 2, 19), (13, 1)), ((23, 1, 1), (22, 30)), ((23, 2, 26), (23, 1)),
                    ((28, 69, 69), (29, 1)), ((29, 1, 28), (29, 2))],
    "1 Samuel": [((21, 1, 1), (20, 42)), ((21, 2, 16), (21, 1)), ((24, 1, 1), (23, 29)), ((24, 2, 23), (24, 1))],
    "2 Samuel": [((19, 1, 1), (18, 33)), ((19, 2, 44), (19, 1))],
    "1 Rois": [((5, 1, 14), (4, 21)), ((5, 15, 32), (5, 1)), ((22, 45, 54), (22, 44))],
    "2 Rois": [((12, 1, 1), (11, 21)), ((12, 2, 22), (12, 1))],
    "1 Chroniques": [((5, 27, 41), (6, 1)), ((6, 1, 66), (6, 16)), ((12, 6, 41), (12, 5))],
    "2 Chroniques": [((1, 18, 18), (2, 1)), ((2, 1, 17), (2, 2)), ((13, 23, 23), (14, 1)), ((14, 1, 14), (14, 2))],
    "Néhémie": [((3, 33, 38), (4, 1)), ((4, 1, 17), (4, 7)), ((10, 1, 1), (9, 38)), ((10, 2, 40), (10, 1))],
    "Job": [((40, 25, 32), (41, 1)), ((41, 1, 26), (41, 9))],
    "Ecclésiaste": [((4, 17, 17), (5, 1)), ((5, 1, 19), (5, 2))],
    "Cantique": [((7, 1, 1), (6, 13)), ((7, 2, 14), (7, 1))],
    "Ésaïe": [((8, 23, 23), (9, 1)), ((9, 1, 20), (9, 2))],
    "Jérémie": [((8, 23, 23), (9, 1)), ((9, 1, 25), (9, 2))],
    "Ézéchiel": [((21, 1, 5), (20, 45)), ((21, 6, 37), (21, 1))],
    "Daniel": [((3, 31, 33), (4, 1)), ((4, 1, 34), (4, 4)), ((6, 1, 1), (5, 31)), ((6, 2, 29), (6, 1))],
    "Osée": [((2, 1, 2), (1, 10)), ((2, 3, 25), (2, 1)), ((12, 1, 1), (11, 12)), ((12, 2, 15), (12, 1)),
             ((14, 1, 1), (13, 16)), ((14, 2, 10), (14, 1))],
    "Joël": [((3, 1, 5), (2, 28)), ((4, 1, 21), (3, 1))],
    "Jonas": [((2, 1, 1), (1, 17)), ((2, 2, 11), (2, 1))],
    "Michée": [((4, 14, 14), (5, 1)), ((5, 1, 14), (5, 2))],
    "Nahoum": [((2, 1, 1), (1, 15)), ((2, 2, 14), (2, 1))],
    "Zacharie": [((2, 1, 4), (1, 18)), ((2, 5, 17), (2, 1))],
    "Malachie": [((3, 19, 24), (4, 1))],
}
# Les Psaumes dont le titre compte pour un verset, ou deux, en hébreu.
PSALMS_ONE = {*range(3, 10), 12, 13, *range(18, 23), 30, 31, 34, 36, *range(38, 43), *range(44, 50), 53,
              *range(55, 60), *range(61, 66), *range(67, 71), 75, 76, 77, 80, 81, 83, 84, 85, 88, 89, 92,
              102, 108, 140, 142}
PSALMS_TWO = {51, 52, 54, 60}

SPACE = "[\\s ]"
REFERENCE = re.compile(
    rf"((?:[12]{SPACE})?[A-ZÉ][a-zéèêëïô]+)\*?{SPACE}+(\d+):(\d+)(?:-(\d+))?(?![-\d])(?!{SPACE}*\(\d+:\d)")


def french_number(book, chapter, verse):
    """Le numéro des Bibles françaises, ou None s'il est le même."""
    if book == "Psaumes":
        shift = 2 if chapter in PSALMS_TWO else 1 if chapter in PSALMS_ONE else 0
        return (chapter, verse - shift) if shift and verse > shift else None
    for (hebrew_chapter, first, last), (french_chapter, start) in SHIFTS.get(book, []):
        if hebrew_chapter == chapter and first <= verse <= last:
            return french_chapter, start + verse - first
    return None


def single_numbers(text):
    """(ligne, renvoi, numéro français attendu, phrase autour)."""
    for number, line in enumerate(text.split("\n"), 1):
        for match in REFERENCE.finditer(line):
            book = match[1].replace(" ", " ")
            chapter, verse = int(match[2]), int(match[3])
            french = french_number(book, chapter, verse)
            if not french:
                continue
            expected = f"{french[0]}:{french[1]}"
            if match[4]:
                end = french_number(book, chapter, int(match[4]))
                expected += f"-{end[1]}" if end else ""
            reference = f"{book} {chapter}:{verse}" + (f"-{match[4]}" if match[4] else "")
            yield number, reference, expected, line[max(0, match.start() - 130):match.end() + 40]


def main():
    with_context = "--context" in sys.argv
    count = 0
    for root in LOCKED + DRAFTS + IN_WRITING + ("lexique", "huqqot"):
        for path in sorted(glob.glob(f"{root}/**/*.md", recursive=True)):
            for number, reference, expected, around in single_numbers(open(path, encoding="utf-8").read()):
                count += 1
                print(f"{path.split('/')[-1]}:{number}  {reference} → ({expected})")
                if with_context:
                    print(f"      {around}")
    print(f"{count} renvoi(s) à un seul numéro.")


if __name__ == "__main__":
    main()
