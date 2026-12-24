#!/usr/bin/env python3
"""Transcription réversible : forme latine de l'ONT <-> katakana.

    python3 kana.py encoder "ʾAvřāhām"      python3 kana.py decoder "アヴラーハーㇺ"
    python3 kana.py eprouver [dossier]     les formes des fiches
    python3 kana.py syllabes               toutes les syllabes possibles

La casse n'est pas portée. Le système est décrit dans systeme.md.
"""
import glob
import itertools
import pathlib
import re
import sys
import unicodedata
from collections import defaultdict

DEFAULT_FICHES = str(pathlib.Path(__file__).resolve().parents[2] / "traductions/ja/lexique")

RING = "\u309a"    # handakuten combinant : l, th, p final
VOICED = "\u3099"  # dakuten combinant : g, d, b, z sans voyelle
BREVE = "˘"        # ə ă ĕ ŏ
FOREIGN = "′"      # mot écrit hors du système hébreu (grec, etc.)
OPEN = "゠"        # voyelle finale sans -h
HYPHEN, SPACE = "＝", "・"
DIVINE_NAME = "yhwh"  # ne se transcrit pas


class Untranscribable(ValueError):
    """La forme sort du système (ou n'a volontairement pas de kana)."""


def _row(a, i, u, e, o):
    return dict(a=a, i=i, u=u, e=e, o=o)


def _ringed(row):
    return {v: k[0] + RING + k[1:] for v, k in row.items()}


def _throat(row):
    return {v: "ʿ" + k for v, k in row.items()}


H_ROW = _row("ハ", "ヒ", "フ", "ヘ", "ホ")
K_ROW = _row("カ", "キ", "ク", "ケ", "コ")
S_ROW = _row("サ", "スィ", "ス", "セ", "ソ")
D_ROW = _row("ダ", "ディ", "ドゥ", "デ", "ド")
R_ROW = _row("ラ", "リ", "ル", "レ", "ロ")
VOWELS = _row("ア", "イ", "ウ", "エ", "オ")

ONSETS = {
    "ʿ": _throat(VOWELS),
    "h": H_ROW,
    "ḥ": _throat(H_ROW),
    "kh": {v: "ッ" + k for v, k in H_ROW.items()},
    "k": K_ROW,
    "q": _throat(K_ROW),
    "g": _row("ガ", "ギ", "グ", "ゲ", "ゴ"),
    "s": S_ROW,
    "th": _ringed(S_ROW),
    "z": _row("ザ", "ズィ", "ズ", "ゼ", "ゾ"),
    "sh": _row("シャ", "シ", "シュ", "シェ", "ショ"),
    "t": _row("タ", "ティ", "トゥ", "テ", "ト"),
    "d": D_ROW,
    "ḍ": _throat(D_ROW),
    "ts": _row("ツァ", "ツィ", "ツゥ", "ツェ", "ツォ"),
    "ch": _row("チャ", "チ", "チュ", "チェ", "チョ"),
    "j": _row("ジャ", "ジ", "ジュ", "ジェ", "ジョ"),
    "n": _row("ナ", "ニ", "ヌ", "ネ", "ノ"),
    "b": _row("バ", "ビ", "ブ", "ベ", "ボ"),
    "p": _row("パ", "ピ", "プ", "ペ", "ポ"),
    "v": _row("ヴァ", "ヴィ", "ヴゥ", "ヴェ", "ヴォ"),
    "f": _row("ファ", "フィ", "フゥ", "フェ", "フォ"),
    "m": _row("マ", "ミ", "ム", "メ", "モ"),
    "y": _row("ヤ", "イィ", "ユ", "イェ", "ヨ"),
    "w": _row("ワ", "ウィ", "ウゥ", "ウェ", "ウォ"),
    "l": _ringed(R_ROW),
}

CODAS = {
    "ʾ": "ʾ", "ʿ": "ʿァ", "k": "ㇰ", "q": "ʿㇰ", "g": "ㇰ" + VOICED,
    "s": "ㇲ", "th": "ㇲ" + RING, "z": "ㇲ" + VOICED, "sh": "ㇱ",
    "t": "ㇳ", "d": "ㇳ" + VOICED, "ḍ": "ʿㇳ" + VOICED, "ts": "ツ",
    "n": "ン", "m": "ㇺ", "b": "ㇷ" + VOICED, "p": "ㇷ" + RING,
    "v": "ヴ", "f": "ㇷ", "l": "ㇽ" + RING, "y": "ィ", "w": "ゥ", "x": "ㇰㇲ",
}
# h, ḥ, kh sans voyelle : petit kana en écho de la voyelle qui précède.
ECHO = {"a": "ㇵ", "i": "ㇶ", "u": "ㇷ", "e": "ㇸ", "o": "ㇹ"}
ECHO_PLAIN_H = {**ECHO, "u": "ㇹ"}  # ㇷ seul est déjà f

VOWEL_LETTERS = {}  # lettre latine -> (voyelle de base, qualité)
for base, letters in dict(a="aāă", i="iī", u="uū", o="oōŏ").items():
    for letter, quality in zip(letters, ("short", "long", "breve")):
        VOWEL_LETTERS[letter] = (base, quality)
VOWEL_LETTERS.update({"è": ("e", "short"), "é": ("e", "long"), "ĕ": ("e", "breve"),
                      "ə": ("e", "breve"), "e": ("e", "plain"), "ē": ("e", "plain_long"),
                      "ï": ("i", "diaeresis"), "ou": ("u", "long")})  # ou : grec ου
QUALITY_MARK = dict(short="", plain="", long="ー", plain_long="ー", breve=BREVE, diaeresis="¨")

CONSONANTS = ["kh", "th", "ts", "sh", "ch"] + list("ʾʿbdḍfghḥjklmnpqřrstvwxyz")
TOKEN = re.compile("|".join(CONSONANTS) + "|[" + "".join(v for v in VOWEL_LETTERS if len(v) == 1) + "]")
SILENT_H_AFTER = "āèéo"   # -āh -èh -éh -oh : h muet, non écrit
NEVER_DOUBLED_WITH_SMALL_TSU = {"n", "m", "h", "ʾ", "ʿ"}
GUTTURALS = {"ʾ", "ʿ", "ḥ", "h"}


def _tokens(piece):
    # « tsh » vaut ts+h (Yitshāř), sauf dans Bélətshaʾttsař où c'est t+sh.
    tokens, position = [], 0
    while position < len(piece):
        if piece.startswith("tsh", position) and piece[:position].endswith("lə"):
            match_text = "t"
        else:
            match = TOKEN.match(piece, position)
            if not match:
                raise Untranscribable(f"lettre hors système : {piece[position]!r} dans {piece!r}")
            match_text = match.group()
        tokens.append(match_text)
        position += len(match_text)
    return tokens


def _is_foreign(tokens):
    """Un r, un e nu, une voyelle sans consonne devant : le mot n'est pas hébreu."""
    if any(t in ("r", "e", "ē", "ï", "x", "ch", "j") for t in tokens):
        return True
    for previous, current in zip([None] + tokens, tokens):
        starts_bare = current in VOWEL_LETTERS and (previous is None or previous in VOWEL_LETTERS)
        furtive = current == "a" and previous is not None
        if starts_bare and not furtive:
            return True
    return False


def _encode_piece(piece, before_hyphen):
    if piece == DIVINE_NAME:
        raise Untranscribable("YHWH ne se transcrit pas")
    tokens = _tokens(piece)
    foreign = _is_foreign(tokens)
    out, last_vowel, index = [], None, 0
    ends_open = False
    if not foreign and not before_hyphen:
        if tokens[-1] == "h" and len(tokens) > 1 and tokens[-2] in SILENT_H_AFTER:
            tokens = tokens[:-1]
        elif tokens[-1] in SILENT_H_AFTER:
            ends_open = True
    if foreign:
        tokens = re.sub(r"(?<!\S)o u(?!\S)", "ou", " ".join(tokens)).split(" ")
    while index < len(tokens):
        token = tokens[index]
        following = tokens[index + 1] if index + 1 < len(tokens) else None
        if token in VOWEL_LETTERS:
            base, quality = VOWEL_LETTERS[token]
            out.append((VOWELS[base] if foreign else "ァ") + QUALITY_MARK[quality])
            last_vowel = base
        elif following in VOWEL_LETTERS:
            base, quality = VOWEL_LETTERS[following]
            if token == "ʾ":
                kana = ("ʾ" if foreign else "") + VOWELS[base]
            elif token in ("ř", "r"):
                kana = R_ROW[base] + ("ˇ" if token == "ř" and foreign else "")
            elif token == "x":
                kana = "ㇰ" + S_ROW[base]
            else:
                kana = ONSETS[token][base]
            out.append(kana + QUALITY_MARK[quality])
            last_vowel = base
            index += 1
        elif token == following and token not in NEVER_DOUBLED_WITH_SMALL_TSU \
                and index + 2 < len(tokens) and tokens[index + 2] in VOWEL_LETTERS:
            out.append("ッ")
        elif token in ("h", "ḥ", "kh"):
            echo = (ECHO_PLAIN_H if token == "h" else ECHO)[last_vowel if tokens[index - 1] in VOWEL_LETTERS and index else "u"]
            out.append({"h": "", "ḥ": "ʿ", "kh": "ッ"}[token] + echo)
        elif token in ("ř", "r"):
            out.append("ㇽ" + ("ˇ" if token == "ř" and foreign else ""))
        elif token == "ʿ" and following is None and out and out[-1] == "ァ":
            out.append("ʿ")
        elif token in CODAS:
            out.append(CODAS[token])
        else:
            raise Untranscribable(f"{token!r} sans voyelle dans {piece!r}")
        index += 1
    return "".join(out) + (OPEN if ends_open else "") + (FOREIGN if foreign else "")


def encoder(latin):
    """Forme latine -> katakana. Refuse plutôt que de rendre un kana ambigu."""
    text = unicodedata.normalize("NFC", latin).lower()
    words = []
    for word in text.split(" "):
        pieces = word.split("-")
        words.append(HYPHEN.join(
            _encode_piece(p, i < len(pieces) - 1) if p else "" for i, p in enumerate(pieces)))
    kana = unicodedata.normalize("NFC", SPACE.join(words))
    try:
        exact = decoder(kana) == text
    except ValueError:
        exact = False
    if not exact:
        raise Untranscribable(f"{latin!r} -> {kana} : le retour n'est pas exact")
    return kana


def _build_decode_table():
    table = {}

    def add(kana, value):
        kana = unicodedata.normalize("NFC", kana)
        if table.setdefault(kana, value) != value:
            raise AssertionError(f"collision : {kana} = {table[kana]} et {value}")

    for consonant, row in ONSETS.items():
        for vowel, kana in row.items():
            add(kana, (consonant, vowel))
    for vowel, kana in VOWELS.items():
        add(kana, ("", vowel))
        add(R_ROW[vowel], ("R", vowel))
        add(R_ROW[vowel] + "ˇ", ("ř", vowel))
    for consonant, kana in CODAS.items():
        add(kana, (consonant, None))
    for vowel, kana in ONSETS["f"].items():
        add("ッ" + kana, ("ff", vowel))  # sinon ッフ se lirait khu
    for echo in "ㇵㇶㇸㇹ":
        add(echo, ("h", None))
    for echo in "ㇵㇶㇷㇸㇹ":
        add("ʿ" + echo, ("ḥ", None))
        add("ッ" + echo, ("kh", None))
    add("ʿ", ("ʿ", None))
    add("ㇽ", ("R", None))
    add("ㇽˇ", ("ř", None))
    add("ァ", ("bare", "a"))
    add("ッ", ("double", None))
    return table


DECODE = _build_decode_table()
SIGN = re.compile("|".join(sorted(map(re.escape, DECODE), key=len, reverse=True)))
LONG = dict(a="ā", i="ī", u="ū", e="é", o="ō")
LONG_FOREIGN = {**LONG, "e": "ē", "u": "ou"}
SHORT_BREVE = dict(a="ă", e="ə", o="ŏ")


def _decode_piece(kana, before_hyphen):
    foreign = kana.endswith(FOREIGN)
    kana = kana.removesuffix(FOREIGN)
    ends_open = kana.endswith(OPEN)
    kana = kana.removesuffix(OPEN)
    out, position, doubled = [], 0, False
    while position < len(kana):
        match = SIGN.match(kana, position)
        if not match:
            raise ValueError(f"signe inconnu {kana[position]!r} dans {kana!r}")
        position = match.end()
        consonant, vowel = DECODE[match.group()]
        if consonant == "double":
            doubled = True
            continue
        if consonant == "R":
            consonant = "r" if foreign else "ř"
        elif consonant == "":
            consonant = "" if foreign else "ʾ"
        elif consonant == "bare":
            consonant = ""
        out.append(consonant * (2 if doubled else 1))
        doubled = False
        if vowel is None:
            continue
        mark = kana[position:position + 1]
        if mark and mark in "ー˘¨":
            position += 1
        if mark == "ー":
            letter = (LONG_FOREIGN if foreign else LONG)[vowel]
        elif mark == BREVE:
            letter = "ĕ" if vowel == "e" and consonant in GUTTURALS else SHORT_BREVE[vowel]
        elif mark == "¨":
            letter = "ï"
        else:
            letter = "è" if vowel == "e" and not foreign else vowel
        out.append(letter)
    latin = "".join(out)
    if foreign:
        latin = latin.replace("ks", "x")  # en grec, k+s est toujours ξ
    if not (foreign or ends_open or before_hyphen) and latin and latin[-1] in SILENT_H_AFTER:
        latin += "h"
    return latin


def decoder(kana):
    """Katakana -> forme latine (minuscules)."""
    words = []
    for word in unicodedata.normalize("NFC", kana).split(SPACE):
        pieces = word.split(HYPHEN)
        words.append("-".join(_decode_piece(p, i < len(pieces) - 1) for i, p in enumerate(pieces)))
    return " ".join(words)


LATIN_WORD = re.compile(r"[A-Za-zÀ-ÖØ-öø-ʿḀ-ỿ]+(?:-[A-Za-zÀ-ÖØ-öø-ʿḀ-ỿ]*)*")


def _read_forms(folder):
    """Titres, étiquettes de liens et mots en gras : {mot: fiches}, et titres seuls."""
    titles, body = defaultdict(set), defaultdict(set)
    paths = sorted(glob.glob(folder + "/*.md"))
    for path in paths:
        text = unicodedata.normalize("NFC", open(path, encoding="utf-8").read())
        name = path.rsplit("/", 1)[-1]
        for word in LATIN_WORD.findall(text.split("\n", 1)[0]):
            titles[word.lower()].add(name)
        labels = [m.split("|")[-1] for m in re.findall(r"\[\[([^\]]+)\]\]", text)]
        for label in labels + re.findall(r"\*\*([^*\n]+)\*\*", text):
            for word in LATIN_WORD.findall(label):
                body[word.lower()].add(name)
    return len(paths), titles, body


def eprouver(folder):
    file_count, titles, body = _read_forms(folder)
    print(f"fiches lues : {file_count}")
    all_words = sorted(set(titles) | set(body))
    results, failures, inverse = {}, [], defaultdict(list)
    for word in all_words:
        if word.strip("-") == DIVINE_NAME:
            continue
        try:
            results[word] = encoder(word)
            inverse[results[word]].append(word)
        except (Untranscribable, ValueError, KeyError) as error:
            failures.append((word, str(error), sorted(titles.get(word) or body[word])[0]))
    excluded = [w for w in all_words if w.strip("-") == DIVINE_NAME]
    for label, words in (("titres", titles), ("liens et gras", body), ("ensemble", all_words)):
        kept = [w for w in words if w not in excluded]
        exact = sum(decoder(results[w]) == w for w in kept if w in results)
        print(f"{label:14} {exact}/{len(kept)} mots distincts exacts")
    foreign = sum(FOREIGN in k for k in results.values())
    print(f"mots marqués {FOREIGN} : {foreign}   voyelle ouverte {OPEN} : {sum(OPEN in k for k in results.values())}")
    print(f"exclu volontairement : {', '.join(excluded) or 'rien'}")
    print(f"échecs : {len(failures)}")
    for word, error, where in failures:
        print(f"  {word}  ({where})  {error}")
    collisions = {k: w for k, w in inverse.items() if len(w) > 1}
    print(f"collisions : {len(collisions)}")
    for kana, words in collisions.items():
        print(f"  {kana} <- {words}")
    return not collisions


def syllabes():
    """Mots fabriqués : C V, C V C, C V C V, m V C C V. Cherche les collisions."""
    hebrew = [c for c in CONSONANTS if c not in ("r", "x", "ch", "j", "ḍ")]
    vowels = "aāăiīuūoōŏèéĕə"
    shapes = [[hebrew, vowels], [hebrew, vowels, hebrew], [hebrew, vowels, hebrew, "aāèəīuo"],
              ["m", "aāuèī", hebrew, hebrew, "aèīuo"]]
    # ə et ĕ se partagent : ĕ après gutturale, ə ailleurs. C'est la langue qui le veut.
    impossible = re.compile(r"(?:(?<![kts])h|[ʾʿḥ])ə|(?:[^ʾʿḥh]|[kts]h)ĕ")
    seen, refused = {}, []
    for word in {"".join(parts) for shape in shapes for parts in itertools.product(*shape)}:
        if impossible.search(word):
            continue
        try:
            kana = encoder(word)
        except Untranscribable:
            refused.append(word)
            continue
        assert seen.setdefault(kana, word) == word, (kana, seen[kana], word)
    print(f"exacts et sans collision : {len(seen)}")
    print(f"refusés : {len(refused)}  {' '.join(sorted(refused))}")


if __name__ == "__main__":
    command, *arguments = sys.argv[1:] or ["aide"]
    if command == "eprouver":
        sys.exit(0 if eprouver(arguments[0] if arguments else DEFAULT_FICHES) else 1)
    if command == "syllabes":
        syllabes()
    elif command in ("encoder", "decoder"):
        print({"encoder": encoder, "decoder": decoder}[command](" ".join(arguments)))
    else:
        print(__doc__)
