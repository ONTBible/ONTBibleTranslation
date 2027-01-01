#!/usr/bin/env python3
"""Écrit la rubrique « Prononciation » des fiches depuis le témoin.

    python3 scripts/prononciations.py [fiche …]            montre la rubrique
    python3 scripts/prononciations.py --ecrire fiche …     écrit ces fiches-là
    python3 scripts/prononciations.py --ecrire --toutes    les écrit toutes

`--toutes` efface ce qui a été ajouté à la main dans une rubrique (le nom YHWH
des noms composés, les graphies slavonnes) : relire le diff avant de commiter.

La syllabe sur laquelle on appuie vient des accents du témoin
(`sources/he-wlc`), jamais d'une règle : mesurée sur tout le texte, la
dernière syllabe porte l'accent trois fois sur quatre, et une fois sur
quatre c'est l'avant-dernière. Les fiches de `BY_HAND` sont écrites à la main
et le script n'y touche pas.
"""
import glob
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import translitterer as T

ROOT = Path(__file__).resolve().parent.parent
FULL_VOWELS = set("ִֵֶַָׇֹֺֻ")
SHVA, DAGESH = "ְ", "ּ"
# Accents que le scribe pose hors de la syllabe tonique.
MISPLACED = re.compile("[\u0599\u05A9\u0592\u05AE\u05A0\u05AD\u059A]")
BY_HAND = {"Zucheus", "YHWH", "YHWH ʾElohim", "ʾAdonai YHWH", "prononciation", "Gittayim", "Modiʿin", "Ruʾua"}
# Fiches dont la Source porte une autre forme que le titre.
HEBREW = {
    "Gur": "גּוּר", "Koush": "כּוּשׁ", "Loud": "לוּד", "Put": "פּוּט", "Shur": "שׁוּר",
    "Sefar": "סְפָר", "Sinai": "סִינַי", "Siddim": "שִׂדִּים", "ʿAi": "עַי",
    "Yaʿaqov-fils-de-Yitsḥaq": "יַעֲקֹב", "Yafet": "יֶפֶת", "huʾ": "הוּא",
    "qum": "קוּם", "shuv": "שׁוּב", "ʿOuts": "עוּץ", "Ḥoul": "חוּל",
    "mut": "מוּת",
    "Suf": "סוּף", "La-montee-de-Gur": "גּוּר", "Kozevaʾ": "כֹּזֵבָא", "Kushan": "כּוּשָׁן", "Noʾ-ʾAmon": "נֹא אָמוֹן",
    "ʾElqosh": "אֶלְקֹשׁ", "Meronot": "מֵרֹנֹת", "Tishbi": "הַתִּשְׁבִּי",
    "ʿEmeq-ʿAkhor": "עֵמֶק עָכוֹר", "Ḥaret": "חָרֶת", "Ḥarod": "חֲרֹד",
    "roʿeh": "רֹעֶה",
    "min": "מִין",
    "sim": "שִׂים",
    "badal": "בָּדַל",
    "barakh": "בָּרַךְ",
    "ʿAmaleqim": "עֲמָלֵקִים",
    "Ḥorim": "חֹרִים",
    "ruaḥ-ha-qodesh": "רוּחַ הַקֹּדֶשׁ",
    "ʾUr Kasdim": "אוּר כַּשְׂדִּים",
    "Ḥanokh-qui-marche-avec-ʾElohim": "חֲנוֹךְ",
}
# Noms qu'aucun texte hébreu pointé ne porte : on lit leur translittération.
WITHOUT_WITNESS = {
    "Ahyah", "Baraqel", "Barisat", "Fandana", "Gilgamesh", "Hahyah", "Joavon",
    "Mahaway", "Merumath", "Nahon", "Shemiḥazah", "Zucheus", "ʾOhyah",
    "Ḥobabish", "gibbarayaʾ",
}
NOTES = {
    "roʾeh": "À ne pas confondre avec **řoʿèh**, le berger : ici la voix s'arrête un "
    "instant, là elle passe dans la gorge serrée.",
    "roʿeh": "À ne pas confondre avec **řoʾèh**, le voyant : ici la voix passe dans la "
    "gorge serrée, là elle s'arrête un instant.",
    "kol": "Le texte l'écrit souvent כָּל, avec le signe qui note d'ordinaire un *a* : ici "
    "ce signe se dit *o*.",
    "ʿani": "À ne pas confondre avec **ʿŏnī** : *ʿa-NI* est celui qui porte, *ʿo-NI* ce "
    "qu'il porte.",
    "ʿoni": "À ne pas confondre avec **ʿānī** : *ʿo-NI* est ce qu'on porte, *ʿa-NI* celui "
    "qui le porte.",
    "ki": "Il sonne comme le français « qui », et ne veut jamais dire « qui ».",
    "goy": "Au pluriel : *go-YIM*.",
    "yad": "Les deux mains : *ya-DA-yim*.",
    "shanah": "Au pluriel : *sha-NIM*.",
    "bayit": "Devant un autre mot, il se resserre en une seule syllabe : *béth*.",
}
LATIN_VOWELS = "aāăeéèĕəiīoōŏuū"
DIGRAPHS = ("sh", "ts", "th", "kh")

GESTURES = {
    "ř": "roulé du bout de la langue, « rrr », comme en espagnol, en italien ou "
    "en arabe. Jamais le *r* français, qui se fait dans la gorge.",
    "ḥ": "un *h* fort et chaud, soufflé du fond de la gorge, comme pour faire de "
    "la buée sur une vitre. La gorge se serre un peu, mais rien ne racle.",
    "ʿ": "la gorge se serre au même endroit que pour faire de la buée sur une "
    "vitre, et la voix passe quand même. Le son est plein, un peu étranglé.",
    "ʾ": "un petit arrêt de la voix, comme entre les deux « ah » de « ah ! ah ! ».",
    "q": "un *k* fait tout au fond de la bouche, contre la luette.",
    "kh": "le *ch* de l'allemand *Bach* : l'air frotte contre le fond du palais.",
    "th": "le *th* de l'anglais *think* : le bout de la langue touche les dents, "
    "et l'air passe.",
    "sh": "le « ch » de « chat ».",
    "ts": "d'un seul geste, comme dans « tsar ».",
    "w": "le *w* de « week-end », lèvres arrondies.",
    "v": "le *v* de « vase ». En hébreu c'est la même lettre que le *b*, ב, sans "
    "son point.",
    "h": "un vrai souffle, comme dans l'anglais *house*.",
}


def clusters(word):
    """Les lettres d'un mot hébreu, chacune avec ses points."""
    out = []
    for c in unicodedata.normalize("NFC", word):
        if "א" <= c <= "ת":
            out.append([c, set()])
        elif out:
            out[-1][1].add(c)
    return out


def is_shuruq(letters, i):
    letter, marks = letters[i]
    return (
        i > 0
        and letter == "ו"
        and DAGESH in marks
        and not marks & (FULL_VOWELS | {SHVA})
        and not letters[i - 1][1] & (FULL_VOWELS | {SHVA})
    )


def vowels(letters):
    """Les rangs des lettres qui portent une voyelle pleine, patach furtif exclu."""
    last = len(letters) - 1
    return [
        i
        for i, (letter, marks) in enumerate(letters)
        if (marks & FULL_VOWELS or is_shuruq(letters, i))
        and not (i == last and i > 0 and "ַ" in marks and letter in "חעה")
    ]


def skeleton(word):
    """Le mot, ses points sans ses accents : la clé qui joint fiche et témoin."""
    keep = FULL_VOWELS | {SHVA, DAGESH, "ׁ", "ׂ", "ֲ", "ֱ", "ֳ"}
    return "".join(
        letter + "".join(sorted(marks & keep)).replace("ׇ", "ָ")
        for letter, marks in clusters(word)
    )


def syllables_after_stress(token, ends_verse=True):
    if MISPLACED.search(token):
        return None
    letters = clusters(token)
    stressed = [
        i
        for i, (_, marks) in enumerate(letters)
        if marks & (T.ACCENTS - T.PREPOSITIVE - T.POSTPOSITIVE)
    ]
    # Le même trait est l'accent en fin de verset, et ailleurs un simple appui :
    # *yā́tsar* (1 Rois 8:37) ferait lire *YA-tsař* pour *yātsař*, « il façonna ».
    if not stressed and ends_verse and "ֽ" in token:
        stressed = [i for i, (_, marks) in enumerate(letters) if "ֽ" in marks]
    if not stressed:
        return None
    at = stressed[-1]
    if (
        at + 1 < len(letters)
        and letters[at + 1][0] == "ו"
        and not letters[at][1] & (FULL_VOWELS | {SHVA})
        and letters[at + 1][1] & {"ֹ", "ֺ", DAGESH}
    ):
        at += 1
    return sum(1 for i in vowels(letters) if i > at)


def read_stresses():
    """Forme pointée → où tombe l'accent, compté sur toutes ses occurrences."""
    stresses = defaultdict(Counter)
    for path in glob.glob(str(ROOT / "sources/he-wlc/*.jsonl")):
        with open(path, encoding="utf-8") as lines:
            for line in lines:
                words = json.loads(line).get("w", [])
                for at, w in enumerate(words):
                    parts = w["t"].split("/")
                    for token in {w["t"].replace("/", ""), parts[-1]}:
                        token = token.split("־")[-1]
                        after = syllables_after_stress(token, at == len(words) - 1)
                        if after is not None:
                            stresses[skeleton(token)][after] += 1
    return stresses


# *Tūval-Qayin* : le témoin dit *TOU-val* devant Qayin (Genèse 4:22), et une forme
# verbale aux mêmes lettres brouille le compte. *Shāḥath* : le témoin n'écrit ces
# points que pour « la fosse » en fin de phrase (SHA-ḥath), jamais pour le verbe.
SETTLED = {"תּוּבַל": 1, "שָׁחַת": 0}


def stress_of(word, stresses):
    """Où tombe l'accent, et le témoin le porte-t-il pour cette forme."""
    form = skeleton(word)
    if form in {skeleton(settled) for settled in SETTLED}:
        return next(after for w, after in SETTLED.items() if skeleton(w) == form), True
    softened = form.replace(DAGESH, "", 1) if DAGESH in form[:3] else form
    counted = stresses.get(form) or stresses.get(softened)
    if counted:
        return counted.most_common(1)[0][0], True
    # Un ségolé tire l'accent vers l'avant : *tsèlèm*, *kèlaḥ*, *gèthèř*.
    segolate = re.search(r"[ֵֶֹ][א-תּׁׂ]+[ֶַ][א-ת]$", unicodedata.normalize("NFC", word))
    return (1 if segolate else 0), False


def units(latin):
    out, i = [], 0
    while i < len(latin):
        step = 2 if latin[i : i + 2] in DIGRAPHS else 1
        out.append(latin[i : i + step])
        i += step
    return out


def syllabify(latin):
    parts = units(latin)
    nuclei = [i for i, u in enumerate(parts) if u in LATIN_VOWELS]
    if not nuclei:
        return [latin]
    cuts = []
    for a, b in zip(nuclei, nuclei[1:]):
        between = b - a - 1
        cuts.append(a + 1 if between <= 1 else a + 2 if between == 2 else b - 1)
    bounds = [0, *cuts, len(parts)]
    return ["".join(parts[a:b]) for a, b in zip(bounds, bounds[1:])]


def spell(syllable, mappiq=False):
    """La syllabe comme un francophone la lirait."""
    s = re.sub("[aāă](?=y$)", "aï", syllable).replace("aïy", "aï")
    s = re.sub("[oō]y$", "oï", s)
    s = re.sub("[uū]", "ou", s)
    s = s.translate(str.maketrans("āăīōŏĕə", "aaiooèe"))
    s = re.sub(r"ʾ$|ʾ(?=[^aeéèiou]+$)", "", s)
    if s.endswith("h") and s[-2:] not in DIGRAPHS and not mappiq:
        s = s[:-1]
    return s


def pronounce(hebrew, stresses):
    """Chaque mot : syllabes, rang de la tonique, lettres, accent attesté, finales."""
    out = []
    for word in re.split("[ ־]", hebrew):
        latin = T.analyser(word).text.replace("-", "").replace("tsts", "tts").lower()
        if re.match("th", latin) and not word.startswith("תּ"):
            latin = latin[1:].replace("h", "t", 1)
        syllables = syllabify(latin)
        after, known = stress_of(word, stresses)
        furtive = bool(re.search("[^aā]aḥ$|[^aā]aʿ$|[^aā]ah$", latin)) and bool(
            re.search("[חעה]ּ?ַ$|[חעה]ַּ?$", unicodedata.normalize("NFC", word))
        )
        full = [i for i, s in enumerate(syllables) if not re.search("[əăĕŏ]", s)]
        if furtive:
            full = full[:-1]
        sure = known or len(full) < 2
        if not full:
            full = [len(syllables) - 1]
        rank = full[-1 - after] if after < len(full) else full[0]
        mappiq = bool(re.search("ה[ַ]?ּ[ַ]?$", unicodedata.normalize("NFC", word)))
        shown = [spell(s, mappiq) for s in syllables]
        out.append((shown, rank, latin, sure, furtive, mappiq))
    return out


def gestures(latin, furtive, mappiq):
    lines, seen = [], set()
    parts = units(latin)
    for i, u in enumerate(parts):
        before = parts[i - 1] if i else ""
        after = parts[i + 1] if i + 1 < len(parts) else ""
        if u in seen:
            continue
        if u == "ʾ" and (not after or after not in LATIN_VOWELS):
            if "ʾ-" not in seen:
                seen.add("ʾ-")
                lines.append(("ʾ", "s'écrit, mais ne s'entend pas ici."))
            continue
        if u == "h" and not after and mappiq:
            lines.append(("h", "à la fin du mot, il s'entend : un souffle léger."))
            continue
        if u == "h" and not after:
            lines.append(("h", "à la fin du mot, il ne s'entend pas."))
            continue
        if u in GESTURES:
            seen.add(u)
            text = GESTURES[u]
            if u == "kh" and "ḥ" in parts:
                text += " Il se fait bien plus en avant que le *ḥ*."
            if u == "ʾ" and i == 0:
                text = "au début du mot, on l'entend à peine : la voix part d'un coup net."
            lines.append((u, text))
        elif u == "ə":
            seen.add(u)
            start = "".join(parts[:i]) if i < 3 else before
            lines.append((spell(start + "ə"), "un *e* très bref, presque avalé."))
        elif u in "uū":
            seen.update("uū")
            lines.append(("ou", "comme dans « loup »."))
        elif u == "g" and after and after in "eéèiīəĕ":
            seen.add(u)
            lines.append(("g", "toujours dur, comme dans « gare »."))
        elif u == "s" and before and before in LATIN_VOWELS and after and after in LATIN_VOWELS:
            seen.add(u)
            lines.append(("s", "celui de « sac », même entre deux voyelles."))
        elif (
            u in ("n", "m")
            and before
            and before in LATIN_VOWELS
            and after != u
            and (not after or after not in LATIN_VOWELS)
        ):
            seen.add(u)
            sound = spell(before)
            lines.append((u, f"il s'entend : on dit *{sound}*, puis *{u}*, sans parler du nez."))
        elif u in ("t", "d") and not after:
            seen.add(u)
            lines.append((u, "il s'entend, même à la fin du mot."))
    if furtive:
        lines.append(
            (
                "a",
                "le petit *a* de la fin vient tout seul, parce que la bouche doit "
                "s'ouvrir avant le dernier son. On n'appuie pas dessus.",
            )
        )
    double = next((a for a, b in zip(parts, parts[1:]) if a == b and a not in LATIN_VOWELS), None)
    if double or "tts" in latin:
        letter = double or "t"
        lines.append((letter * 2, "on reste un instant sur la lettre."))
    return lines


def rubric(hebrew, stresses):
    words = pronounce(hebrew, stresses)
    shown = " ".join(
        "-".join(
            s.upper() if i == rank else s for i, s in enumerate(syllables)
        )
        for syllables, rank, *_ in words
    )
    if len(words) == 1:
        syllables, rank, *_ = words[0]
        lead = (
            f"*{shown}* — une seule syllabe."
            if len(syllables) == 1
            else f"*{shown}* — on appuie sur *{syllables[rank].upper()}*."
        )
    else:
        lead = f"*{shown}* — on appuie sur les syllabes en majuscules."
    lines, seen = [], set()
    for _, _, latin, _, furtive, mappiq in words:
        for letter, text in gestures(latin, furtive, mappiq):
            if (letter, text) not in seen:
                seen.add((letter, text))
                lines.append(f"- *{letter}* : {text}")
    return lead + ("\n\n" + "\n".join(lines) if lines else ""), all(w[3] for w in words)


def fold(latin):
    return re.sub("[^a-z]", "", unicodedata.normalize("NFD", latin.lower()))


def title_of(card):
    return re.split(", | de ", card.split("\n")[0][2:])[0]


def without_witness(title):
    syllables = [spell(s) for s in syllabify(title.lower())]
    lines = [f"- *{a}* : {b}" for a, b in gestures(title.lower(), False, False)]
    lead = f"*{'-'.join(syllables)}* — le texte ne dit pas sur quelle syllabe on appuie."
    return lead + ("\n\n" + "\n".join(lines) if lines else "")


def hebrew_of(card):
    """L'hébreu pointé du mot : sa Source, sinon le premier couple de la fiche."""
    source = re.search(r"## Source\n+(.*)", card)
    pointed = r"[א-ת][֐-׿ ]*"
    if source:
        found = [
            x.strip()
            for x in re.findall(pointed, source.group(1))
            if re.search("[ְ-ׇֻ]", x)
        ]
        if found:
            bare = re.sub("^ה[ַָ]", "", found[0])
            named = fold(T.analyser(found[0].split()[0]).text)
            if named == "ha" + fold(title_of(card)):
                return bare
            return found[0]
    title = title_of(card)
    for latin, hebrew in re.findall(r"\(\*([^*]+)\* / ([^)]+)\)", card):
        if fold(latin) == fold(title) and re.search("[ְ-ׇֻ]", hebrew):
            return hebrew.strip()
    return None


def main():
    stresses = read_stresses()
    write = "--ecrire" in sys.argv
    wanted = {unicodedata.normalize("NFC", a) for a in sys.argv[1:] if not a.startswith("--")}
    if write and not wanted and "--toutes" not in sys.argv:
        sys.exit("--ecrire demande le nom des fiches, ou --toutes.")
    left = []
    for path in sorted((ROOT / "lexique").glob("*.md")):
        if unicodedata.normalize("NFC", path.stem) in BY_HAND:
            continue
        if wanted and unicodedata.normalize("NFC", path.stem) not in wanted:
            continue
        card = unicodedata.normalize("NFC", path.read_text(encoding="utf-8"))
        section = re.search(r"## Prononciation\n\n(.*?)(?=\n+## |(?<=\n)## )", card, re.S)
        name = unicodedata.normalize("NFC", path.stem)
        hebrew = HEBREW.get(name) or hebrew_of(card)
        if section and name in WITHOUT_WITNESS:
            text, hebrew = without_witness(title_of(card)), "—"
        elif section and hebrew:
            text, sure = rubric(hebrew, stresses)
            if not sure:
                left.append(f"{name} — accent absent du témoin : {text.splitlines()[0]}")
            said = fold("".join(T.analyser(w).text for w in re.split("[ ־]", hebrew)))
            if said != fold(title_of(card)):
                left.append(f"{name} — la fiche s'intitule {title_of(card)}, l'hébreu dit {said}")
        else:
            left.append(f"{path.stem} — {'sans hébreu pointé' if section else 'sans rubrique'}")
            continue
        if name in NOTES:
            text += "\n\n" + NOTES[name]
        if write:
            rest = "\n\n" + card[section.end(1) :].lstrip("\n")
            path.write_text(card[: section.start(1)] + text + rest, encoding="utf-8")
        else:
            print(f"## {path.stem} · {hebrew}\n{text}\n")
    print("À voir à la main :", *left, sep="\n  ", file=sys.stderr)


if __name__ == "__main__":
    main()
