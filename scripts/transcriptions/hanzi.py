#!/usr/bin/env python3
"""ONT Latin transliteration <-> Chinese characters, reversibly.

    python3 hanzi.py encoder 'ʾAvřāhām'
    python3 hanzi.py decoder '阿弗喇¯哈¯姆'
    python3 hanzi.py eprouver [dossier-de-fiches]

One character = one consonant + one vowel quality, or one bare consonant.
Marks carry the rest. Never apply NFKC to the result: it rewrites ¯ and ˘. Decoding never needs context: every sign maps to one chunk.
"""
import collections
import glob
import pathlib
import re
import sys
import unicodedata

LONG = "¯"        # U+00AF: held vowel (the old 引); the bar of ā
SHORT = "˘"       # U+02D8: very short vowel; the curve of ă
MUTE_ALEF = "′"   # U+2032: ʾ closing a syllable, silent
MUTE_HE = "°"     # U+00B0: h closing a word, silent (zero sound)
SPACE = "·"
HYPHEN = "-"

COLUMNS = ("a", "é", "è", "i", "o", "u", "ə", "")   # "" = bare consonant
# "_" = the syllable does not exist in the corpus and has no character.
TABLE = {
    "":   "娅皑_怡欧吾__",
    "ʾ":  "阿埃艾以奥乌__",
    "ʿ":  "亚蔼爱依俄伍_鄂",
    "b":  "巴贝别比博布伯卜",
    "p":  "帕佩派皮波浦珀普",
    "v":  "瓦韦苇维沃武伏弗",
    "f":  "法费斐菲福富孚夫",
    "w":  "娃卫伟威渥吴斡邬",
    "m":  "玛梅麦米摩穆默姆",
    "d":  "达代戴迪多杜得德",
    "t":  "塔泰帖提托图忒特",
    "th": "撒协噻锡梭素丝思",
    "n":  "纳内聂尼诺努讷恩",
    "l":  "拉莱列利罗鲁乐勒",
    "ř":  "喇嘞咧哩啰噜叻尔",
    "r":  "啦唻_喱喽嚧_洱",
    "g":  "加盖革吉戈古葛格",
    "k":  "卡凯开基科库柯克",
    "q":  "喀楷恺季廓窟客刻",
    "kh": "桦怀淮辉霍呼活赫",
    "h":  "哈亥禾熙荷胡_贺",
    "ḥ":  "海黑鹤希豁户_合",
    "z":  "扎载择济佐祖泽兹",
    "s":  "萨塞赛西索苏瑟斯",
    "sh": "沙谢榭席硕舒舍什",
    "ts": "察采蔡齐措楚策茨",
    "y":  "雅叶业易约尤耶伊",
}
# Greek only: ου is one vowel, and υ is read ü. Missing cells fall back on TABLE.
GREEK_OU = {"": "梧", "b": "步", "g": "谷", "d": "度", "k": "酷", "kh": "沪",
            "l": "路", "p": "谱", "s": "肃", "t": "土"}
GREEK_UPSILON = {"k": "居", "l": "吕", "s": "叙", "t": "推", "th": "绪", "p": "丕"}

# Latin vowel -> (column, mark). é and è need no mark; e and ē exist only in Greek.
VOWELS = {
    "a": ("a", ""), "ā": ("a", LONG), "ă": ("a", SHORT),
    "é": ("é", ""), "ē": ("é", LONG), "e": ("é", SHORT),
    "è": ("è", ""), "ĕ": ("è", SHORT),
    "i": ("i", ""), "ī": ("i", LONG), "ï": ("i", SHORT),
    "o": ("o", ""), "ō": ("o", LONG), "ŏ": ("o", SHORT),
    "u": ("u", ""), "ū": ("u", LONG),
    "ə": ("ə", ""),
}
UNPRONOUNCED = {"yhwh"}     # the Name: no reading, so no transcription


class OutOfSystem(ValueError):
    pass


def _build():
    signs, reverse = {}, {}

    def add(consonant, column, sign):
        chunk = consonant + column
        if sign in reverse:
            raise AssertionError(f"{sign}: {reverse[sign]} / {chunk}")
        signs[consonant, column] = sign
        reverse[sign] = (consonant, column)

    for consonant, row in TABLE.items():
        assert len(row) == len(COLUMNS), consonant
        for column, sign in zip(COLUMNS, row):
            if sign != "_":
                add(consonant, column, sign)
    for sign_of, column in ((GREEK_OU, "ou"), (GREEK_UPSILON, "ü")):
        for consonant, sign in sign_of.items():
            add(consonant, column, sign)
    return signs, reverse


SIGNS, REVERSE = _build()
MARKED = {(column, mark): vowel for vowel, (column, mark) in VOWELS.items()}
CONSONANT = "|".join(sorted(filter(None, TABLE), key=len, reverse=True))
UNIT = re.compile(f"(?P<c>{CONSONANT})?(?P<v>[{''.join(VOWELS)}])|(?P<bare>{CONSONANT})|(?P<x>x)|(?P<sep>[ -])")
GREEK_UNIT = re.compile(f"(?P<ou>(?P<oc>{CONSONANT})?ou)|" + UNIT.pattern)


def normalise(latin):
    return unicodedata.normalize("NFC", latin).lower().replace("’", "ʾ")


def is_greek(word):
    """No Hebrew-only letter, and at least one trait of the Greek transliteration."""
    return not re.search("[ʾʿḥřéèəăĕŏāīūvwqy]", word) and bool(re.search("[eēr]|ou|(os|as|is)$", word))


def _encode_word(word):
    if word in UNPRONOUNCED:
        return word.upper()
    if "ks" in word:                # 克斯 is reserved for x
        raise OutOfSystem(f"{word}: « ks »")
    greek = is_greek(word)
    pattern = GREEK_UNIT if greek else UNIT
    out, at = [], 0
    while at < len(word):
        match = pattern.match(word, at)
        if not match:
            raise OutOfSystem(f"{word}: « {word[at]} »")
        at = match.end()
        group = match.groupdict()
        if group.get("ou") and ((group["oc"] or ""), "ou") in SIGNS:
            out.append(SIGNS[group["oc"] or "", "ou"])
        elif group.get("ou"):                       # rou -> ro + u
            out.append(SIGNS[group["oc"] or "", "o"] + SIGNS["", "u"])
        elif group["x"]:
            out.append(SIGNS["k", ""] + SIGNS["s", ""])
        elif group["bare"]:
            out.append(_bare(group["bare"], at == len(word)))
        else:
            consonant, (column, mark) = group["c"] or "", VOWELS[group["v"]]
            if greek and group["v"] == "u" and (consonant, "ü") in SIGNS:
                column = "ü"
            if (consonant, column) not in SIGNS:
                raise OutOfSystem(f"{word}: « {consonant}{group['v']} » sans caractère")
            out.append(SIGNS[consonant, column] + mark)
    return "".join(out)


def _bare(consonant, at_end):
    if consonant == "ʾ":
        return MUTE_ALEF
    if consonant == "h" and at_end:
        return MUTE_HE
    return SIGNS[consonant, ""]


def encoder(latin):
    """Latin -> hanzi. YHWH stays as it is. Raises OutOfSystem on a foreign letter."""
    parts = re.split("([ -])", normalise(latin))
    return "".join({" ": SPACE, "-": HYPHEN}.get(p) or _encode_word(p) for p in parts if p)


def decoder(hanzi):
    """Hanzi -> Latin, lower case."""
    hanzi = hanzi.replace(SIGNS["k", ""] + SIGNS["s", ""], "x")
    out, at = [], 0
    while at < len(hanzi):
        sign = hanzi[at]
        at += 1
        if sign in REVERSE:
            consonant, column = REVERSE[sign]
            mark = hanzi[at] if column in "aéèiouə" and column and hanzi[at:at + 1] in (LONG, SHORT) else ""
            at += len(mark)
            vowel = {"ü": "u", "ou": "ou", "": ""}.get(column)
            out.append(consonant + (MARKED[column, mark] if vowel is None else vowel))
        else:
            out.append({SPACE: " ", MUTE_ALEF: "ʾ", MUTE_HE: "h"}.get(sign, sign.lower()))
    return "".join(out)


# --- proof -----------------------------------------------------------------

FICHES = str(pathlib.Path(__file__).resolve().parents[2] / "traductions/zh-Hans/lexique")
LETTER = r"[^\W\d_\u0590-\u05ff\u4e00-\u9fff]"
WORD = re.compile(rf"{LETTER}+(?:-{LETTER}+)*")
NAME = re.compile(rf"{LETTER}+(?:[ -]{LETTER}+)*")


def corpus_forms(folder):
    """Every Latin form in the titles, link labels and bold words, by origin."""
    forms = {"titres": collections.Counter(), "liens et gras": collections.Counter()}
    for path in sorted(glob.glob(folder + "/*.md")):
        with open(path, encoding="utf-8") as handle:
            text = unicodedata.normalize("NFC", handle.read())
        title, _, body = text.partition("\n")
        forms["titres"].update(NAME.findall(title.lstrip("# ")))
        labels = re.findall(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", body) + re.findall(r"\*\*([^*\n]+)\*\*", body)
        for label in labels:
            forms["liens et gras"].update(NAME.findall(label))
    return forms


def eprouver(folder=FICHES):
    forms, written, failed_total = corpus_forms(folder), {}, 0
    for origin, counter in forms.items():
        exact, unread, wrong, unchanged = 0, [], [], 0
        for form in counter:
            latin = normalise(form)
            try:
                hanzi = encoder(form)
            except OutOfSystem as error:
                unread.append(f"{form} ({error})")
                continue
            if "YHWH" in hanzi:
                unchanged += 1
            if decoder(hanzi) == latin:
                exact += 1
            else:
                wrong.append((form, hanzi, decoder(hanzi)))
            written.setdefault(hanzi, set()).add(latin)
        failed_total += len(wrong)
        print(f"{origin} : {len(counter)} formes, {exact} allers-retours exacts, "
              f"{len(wrong)} faux, {len(unread)} hors système, {unchanged} avec YHWH laissé tel quel")
        for item in wrong + unread:
            print("   ", item)
    collisions = {h: sorted(l) for h, l in written.items() if len(l) > 1}
    print(f"collisions : {len(collisions)}", collisions or "")
    print(f"formes distinctes (casse à part) : {len(set().union(*written.values()))}")
    print(f"caractères : {len(REVERSE)}")
    exhaustive()
    return failed_total == 0 and not collisions


def exhaustive():
    """Every syllable, alone and followed by every other, must come back unchanged."""
    units = [c + v for (c, col) in SIGNS for v, (vc, _) in VOWELS.items() if vc == col]
    units += [c for (c, col) in SIGNS if col == "" and c != "h"] + ["ʾ", "h"]
    # t|s, t|h, k|h, s|h side by side read as ts, th, kh, sh: the Latin itself cannot tell them apart.
    pairs = [(a, b) for a in units for b in units if (a[-1] + b[0]) not in ("ts", "th", "kh", "sh", "ks")]
    bad = [a + b for a, b in pairs if decoder(encoder(a + b)) != a + b]
    print(f"paires de syllabes : {len(pairs)}, fausses : {len(bad)}", bad[:20])


if __name__ == "__main__":
    command, *arguments = sys.argv[1:] or ["eprouver"]
    if command == "eprouver":
        sys.exit(0 if eprouver(*arguments) else 1)
    print({"encoder": encoder, "decoder": decoder}[command](" ".join(arguments)))
