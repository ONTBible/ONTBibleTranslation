#!/usr/bin/env python3
# Prototype : translittération d'un mot hébreu pointé selon la graphie
# décidée le 21 décembre 2026 (vault ONT). Python standard seulement.
#
# Les deux cas difficiles, le qamets bref et le shva prononcé, se tranchent
# sur la forme ACCENTUÉE du témoin (sources/he-wlc) : l'accent dit la
# syllabe tonique, le meteg dit la voyelle longue. Les préfixes et les
# suffixes viennent de la segmentation OSHB (`seg` + `morph`).

from __future__ import annotations

import glob
import json
import os
import pickle
import unicodedata
from collections import Counter
from dataclasses import dataclass, field

from theophoric import capitalize_proper_noun

# Holam : ō seulement s'il est écrit avec un ו (holam male) ; o sinon.
# Mettre False pour rendre tout holam par ō.
HOLAM_SELON_ECRIT = True

WITNESS_DIR = str(__import__("pathlib").Path(__file__).resolve().parent.parent / "sources" / "he-wlc")
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "witness-index.pickle")

# --- Unicode -------------------------------------------------------------

SHVA, HATAF_SEGOL, HATAF_PATAH, HATAF_QAMATS = "ְ", "ֱ", "ֲ", "ֳ"
HIRIQ, TSERE, SEGOL, PATAH, QAMATS = "ִ", "ֵ", "ֶ", "ַ", "ָ"
HOLAM, HOLAM_HASER_VAV, QUBUTS = "ֹ", "ֺ", "ֻ"
DAGESH, METEG, RAFE = "ּ", "ֽ", "ֿ"
SHIN_DOT, SIN_DOT, QAMATS_QATAN = "ׁ", "ׂ", "ׇ"
MAQAF = "־"

VOWEL_POINTS = {SHVA, HATAF_SEGOL, HATAF_PATAH, HATAF_QAMATS, HIRIQ, TSERE, SEGOL,
                PATAH, QAMATS, HOLAM, HOLAM_HASER_VAV, QUBUTS, QAMATS_QATAN}
SILLUQ = "\u05AF"  # marque interne : le meteg du dernier mot du verset est un silluq
ACCENTS = {chr(c) for c in range(0x0591, 0x05AF)} | {SILLUQ}
PREPOSITIVE = {"\u05A0", "\u05AD", "\u059D", "\u05AB"}  # telisha gedola ; dehi, geresh muqdam, ole (système poétique)
YETIV = "\u059A"  # ne se pose que sur un mot accentué dès sa première syllabe
QADMA = "\u05A8"  # le témoin écrit ainsi le premier signe d'un pashta redoublé
POSTPOSITIVE = {"֙", "֩", "֒", "֮"}  # pashta, telisha qetana, segol, zinor
FINAL_TO_BASE = {"ך": "כ", "ם": "מ", "ן": "נ", "ף": "פ", "ץ": "צ"}
BGDKPT = set("בגדכפת")
GUTTURALS = set("אהחער")

CONSONANT_SOFT = {  # sans dagesh
    "א": "ʾ", "ב": "v", "ג": "g", "ד": "d", "ה": "h", "ו": "w", "ז": "z", "ח": "ḥ",
    "ט": "t", "י": "y", "כ": "kh", "ל": "l", "מ": "m", "נ": "n", "ס": "s", "ע": "ʿ",
    "פ": "f", "צ": "ts", "ק": "q", "ר": "ř", "ת": "th",
}
CONSONANT_HARD = {"ב": "b", "כ": "k", "פ": "p", "ת": "t"}  # avec dagesh

LONG_VOWELS = {"ā", "é", "ō", "ū", "ī"}
SHORT_VOWELS = {"a", "è", "i", "u", "o"}

# Lemmes OSHB des noms divins.
DIVINE_LEMMAS = {"430": "ʾelohim", "410": "ʾel", "136": "ʾadonai", "7706": "shaddai",
                 "5945 b": "ʿelyon", "426": "ʾelah", "433": "ʾeloah"}
TETRAGRAM_LEMMAS = {"3068", "3069"}
# Lemmes dont le qamets est toujours bref, accent ou non (כֹּל / כָּל־).
QAMETS_QATAN_LEMMAS = {"3605", "3606", "3626"}
JERUSALEM_LEMMA = "3389"
ISSACHAR_LEMMA = "3485"
# Noms en o dont la voyelle s'abrège devant un maqqef : ḥoq-, ʿoz-, gədol-…
SHORTENED_BEFORE_MAQQEF_LEMMAS = {"2706", "5797", "8537", "7230", "4753", "1419 a", "2889 a", "2889", "1419", "7230 a", "7076", "5794", "7227 a", "7227"}
# Exceptions lexicales au calcul syllabique, sur le PREMIER qamets du radical :
#   bāttīm (בַּיִת) garde un qamets long devant le dagesh ;
#   les pluriels des ségolés en o gardent le o en syllabe ouverte (shorāshīm).
FIRST_QAMETS_EXCEPTIONS = {
    "1004 b": "ā", "3379": "ā", "1116": "ā", "7105 a": "ā",
    "8328": "o", "6944": "o", "2320": "o", "168": "o", "402": "o", "2706": "o",
    "3540": "o",                                      # Kədořlāʿomèř, écrit une fois sans son shva
    "8033": "ā", "3220": "ā", "577": "ā",             # shāmmāh, yāmmāh, ʾānnāʾ
    "6886": "ā", "6891": "ā",                         # Tsāřəfath, Tsāřəthān
    # araméen : ʿāləmāʾ, sāfəřāʾ, bāvəlāyéʾ, sāřəkhayyāʾ, gədāvəřayyāʾ, dəthāvəřayyāʾ, shəlāmkhōn
    "5957": "ā", "5613": "ā", "896": "ā", "5632": "ā", "1411": "ā", "1884": "ā", "8001": "ā",
    "1315": "ā", "1705": "ā", "3471": "ā",            # Bāsəmath, Dāvəřath, yāshəféh : un accent ou un meteg le dit ailleurs
    "1005": "ā", "1907": "ā", "8115": "ā",
    "1867": "ā", "1868": "ā",                         # Dāřəyāwèsh : le perse dit Dāraya-
}
# Tous les qamets de ces lemmes ont la même longueur.
EVERY_QAMETS = {"148": "ā", "870": "ā", "4779": "ā",  # araméen : ʾădařgāzəřayyāʾ, bāthəřākh, māřādtāʾ
                "6995": "o", "6904": "o"}              # qotonnī, qovollō
# Le pluriel ha-qədāshīm n'a pas le o de qodāshīm : l'exception ne vaut que sous le ק.
FIRST_LETTER_ONLY_LEMMAS = {"6944"}
# Pluriels qui, sans article, garderaient un autre début : bā-ʾŏhālīm porte donc l'article.
ARTICLE_IMPLIED_LEMMAS = {"168", "590", "591"}
# Une lecture minoritaire (moins de 3 % des occurrences) n'est pas un doute.
MINOR_SHARE = 0.03
# (lemme du préfixe, lemme du radical) : prépositions composées du dictionnaire.
COMPOUND_PREPOSITIONS = {
    ("l", "6440"), ("m", "6440"),        # לִפְנֵי, מִפְּנֵי
    ("b", "8432"), ("m", "8432"),        # בְּתוֹךְ, מִתּוֹךְ
    ("b", "5668"),                       # בַּעֲבוּר
    ("l", "4616"),                       # לְמַעַן
    ("m", "5921 a"),                     # מֵעַל
    ("m", "310"),                        # מֵאַחֲרֵי
}


def strip_marks(word: str) -> str:
    """Clé de recherche : lettres et points, sans accents ni meteg, en NFC."""
    out = [ch for ch in word
           if "א" <= ch <= "ת" or ch in VOWEL_POINTS or ch in {DAGESH, SHIN_DOT, SIN_DOT}]
    return unicodedata.normalize("NFC", "".join(out))


def letters_only(word: str) -> str:
    return "".join(ch for ch in word if "א" <= ch <= "ת")


# --- Grappes -------------------------------------------------------------

@dataclass
class Cluster:
    letter: str
    marks: set = field(default_factory=set)
    # Résolution
    role: str = "cons"      # cons | mater | quiescent
    vowel: str | None = None
    vowel_kind: str = ""    # shva_vocal, shva_silent, qamets_gadol, qamets_qatan, ...
    doubled: bool = False
    stressed: bool = False

    @property
    def base(self) -> str:
        return FINAL_TO_BASE.get(self.letter, self.letter)

    def has(self, mark: str) -> bool:
        return mark in self.marks

    @property
    def point(self) -> str | None:
        for v in (SHVA, HATAF_SEGOL, HATAF_PATAH, HATAF_QAMATS, HIRIQ, TSERE, SEGOL,
                  PATAH, QAMATS, QAMATS_QATAN, QUBUTS):
            if v in self.marks:
                return v
        if HOLAM in self.marks or HOLAM_HASER_VAV in self.marks:
            return HOLAM
        return None

    @property
    def accented(self) -> bool:
        return bool(self.marks & ACCENTS) or METEG in self.marks


def clusters_of(word: str) -> list[Cluster]:
    out: list[Cluster] = []
    for ch in word:
        if "א" <= ch <= "ת":
            out.append(Cluster(ch))
        elif out and (ch in VOWEL_POINTS or ch in ACCENTS or ch in {DAGESH, METEG, SHIN_DOT, SIN_DOT, RAFE}):
            out[-1].marks.add(ch)
    return out


def _restore_unwritten_yod(cl: list[Cluster]) -> list[Cluster]:
    """יְרוּשָׁלִַם : le ל porte deux voyelles, la seconde est celle d'un yod qu'on
    lit sans qu'il soit écrit (Yəřūshālayim ; Yəřūshālaymāh avec le ה locatif)."""
    out: list[Cluster] = []
    for c in cl:
        out.append(c)
        second = c.marks & {HIRIQ, SHVA}
        if second and c.marks & {PATAH, QAMATS}:
            c.marks = c.marks - second
            out.append(Cluster("י", set(second)))
    return out


# --- Le moteur -----------------------------------------------------------

@dataclass
class Analysis:
    text: str
    doubts: list[str]
    tokens: list[tuple[str, str]]  # (texte, sorte) pour la mesure


def _transliterate_segmented(word: str, prefix_lens: list[int], accented: bool,
                             proper: bool, stem_lemma: str | None,
                             stem_morph: str = "", suffix_len: int = 0,
                             bare_preposition: bool = False) -> Analysis:
    """`word` : un seul mot graphique pointé (avec ou sans accents).
    `prefix_lens` : nombre de lettres de chaque préfixe, dans l'ordre.
    `accented` : True si la forme vient du témoin (accents fiables)."""
    if prefix_lens and letters_only(word) == "כל":
        prefix_lens, stem_lemma = [], "3605"          # כָּל־קֳבֵל, כָּל־עֻמַּת : lu kol
    cl = clusters_of(word)
    if stem_lemma == JERUSALEM_LEMMA:
        cl = _restore_unwritten_yod(cl)
    if stem_lemma == ISSACHAR_LEMMA:                  # le second ש ne se lit pas : Yissākhāř
        cl = [c for c in cl if c.base != "ש" or c.marks & {SHIN_DOT, SIN_DOT}]
    doubts: list[str] = []
    n = len(cl)
    if n == 0:
        return Analysis("", [], [])

    stem_start = sum(prefix_lens)
    prefix_ends = set()
    acc = 0
    for L in prefix_lens:
        acc += L
        prefix_ends.add(acc)  # index de grappe où commence le segment suivant

    def prev_vowel_cluster(i):
        """Grappe qui porte la voyelle précédant la grappe i (saute les matres)."""
        j = i - 1
        while j >= 0 and cl[j].role in ("mater", "quiescent") and cl[j].vowel is None:
            j -= 1
        return cl[j] if j >= 0 else None

    def carries_next_vowel(i):
        """La grappe suivante est-elle un vav qui ne fait que porter sa voyelle ?
        Alors la lettre i est une consonne : הָיוּ hāyū, צִוּוּ tsiwwū."""
        if i + 1 >= n or cl[i + 1].base != "ו":
            return False
        points = cl[i + 1].marks & (VOWEL_POINTS | {DAGESH})
        return points == {DAGESH} or points == {HOLAM}

    # 1. Matres lectionis, shuruq, holam male, he final, alef quiescent.
    for i, c in enumerate(cl):
        p = c.point
        if c.base == "ו":
            if c.has(DAGESH) and p is None and not carries_next_vowel(i):
                # shuruq
                if i > 0 and cl[i - 1].point is None and cl[i - 1].role in ("cons", "quiescent"):
                    cl[i - 1].vowel, cl[i - 1].vowel_kind = "ū", "shuruq"
                    cl[i - 1].role = "cons"
                    c.role = "mater"
                else:
                    c.role, c.vowel, c.vowel_kind = "vowel_only", "ū", "shuruq"
                continue
            if c.has(HOLAM) and not c.has(HOLAM_HASER_VAV) and len(c.marks & VOWEL_POINTS) == 1:
                if i > 0 and cl[i - 1].point is None and cl[i - 1].role in ("cons", "quiescent"):
                    cl[i - 1].vowel, cl[i - 1].vowel_kind = "ō", "holam_male"
                    cl[i - 1].role = "cons"
                    c.role = "mater"
                    continue
        if c.base == "ו" and not c.marks & (VOWEL_POINTS | {DAGESH}) and i == n - 2 \
                and cl[i - 1].point == HIRIQ and cl[i + 1].base == "א":
            # הִוא : qeré perpétuel hīʾ, le ו du ketiv ne se lit pas
            cl[i - 1].vowel_kind = "hiriq_yod"; c.role = "mater"
            doubts.append("qeré perpétuel : הִוא lu hīʾ")
            continue
        if c.base == "י" and p is None and not c.has(DAGESH) and i > 0 and not carries_next_vowel(i):
            pv = cl[i - 1].point
            if pv == HIRIQ:
                cl[i - 1].vowel_kind = "hiriq_yod"; c.role = "mater"; continue
            if pv == TSERE:
                cl[i - 1].vowel_kind = "tsere_yod"; c.role = "mater"; continue
            if pv == SEGOL:
                cl[i - 1].vowel_kind = "segol_yod"; c.role = "mater"; continue
            if pv == QAMATS and i == n - 2 and cl[i + 1].base == "ו" and not cl[i + 1].marks & VOWEL_POINTS:
                c.role = "mater"; continue   # ָיו : le yod ne se lit pas
        if c.base == "ה" and i == n - 1 and p is None and not c.has(DAGESH):
            c.role = "mater"; continue       # he final muet : s'écrit h
        if c.base == "א" and p is None:
            c.role = "quiescent"; continue   # alef muet : s'écrit ʾ

    # L'accent posé sur une mater appartient à la voyelle qu'elle porte.
    for i, c in enumerate(cl):
        if c.role == "mater" and i > 0:
            moved = c.marks & (ACCENTS | {METEG})
            cl[i - 1].marks |= moved
            c.marks -= moved

    # 2. Accent tonique.
    nuclei = [i for i, c in enumerate(cl) if c.role != "mater" and (c.point not in (None, SHVA) or c.vowel)]
    stress_idx: set[int] = set()
    doubled_pashta = False
    if accented:
        true_accent = any(c.marks & ACCENTS for c in cl)
        main = [i for i, c in enumerate(cl)
                if (c.marks & ACCENTS) - PREPOSITIVE - POSTPOSITIVE - {YETIV} or (c.has(METEG) and true_accent)]
        stress_idx.update(main)
        has_positional = any(c.marks & (PREPOSITIVE | POSTPOSITIVE) for c in cl)
        pashta = [i for i, c in enumerate(cl) if "֙" in c.marks]
        doubled = len(pashta) == 1 and [i for i in nuclei[-2:-1] if QADMA in cl[i].marks and i < pashta[0]]
        if any(YETIV in c.marks for c in cl) and nuclei:
            stress_idx.add(nuclei[0])
        elif len(pashta) >= 2:
            stress_idx.add(pashta[0])
        elif doubled:
            doubled_pashta = True
            stress_idx.add(doubled[0])   # pashta redoublé : le premier signe dit l'accent
        elif has_positional and nuclei:
            stress_idx.add(nuclei[-1])
    # Metigah : un qadma devant l'accent du même mot n'est pas tonique (ʿořpəkhèm).
    if stress_idx and len(stress_idx) > 1 and not doubled_pashta:
        stress_idx = {i for i in stress_idx
                      if i == max(stress_idx) or (cl[i].marks & (ACCENTS | {METEG})) != {QADMA}}
    for i in stress_idx:
        cl[i].stressed = True
    # accent principal = le dernier ; les autres sont secondaires (comme le meteg)
    main_stress = {max(stress_idx)} if stress_idx else set()
    unstressed_word = accented and not stress_idx  # proclitique (maqqef)

    # 3. Dagesh fort, dagesh doux.
    def preceded_by_vowel(i):
        if i == 0:
            return False
        q = cl[i - 1]
        if q.role in ("mater", "quiescent", "vowel_only"):
            return True
        return q.point not in (None, SHVA) or q.vowel is not None

    forte = [False] * n
    prefix_forte = [False] * n
    for i, c in enumerate(cl):
        if not c.has(DAGESH):
            continue
        if c.base == "ו" and c.role in ("mater", "vowel_only"):
            continue
        if c.base == "ה" and i == n - 1:
            continue  # mappiq
        if c.base == "א":
            continue  # mappiq aussi (Gn 43:26, Lv 23:17, Esd 8:18, Jb 33:21) : la lettre se prononce (Gesenius § 14d)
        if i == 0:
            is_forte = False      # dagesh initial : doux, ou conjonctif (dehiq) — jamais doublé
        elif c.base in BGDKPT:
            is_forte = preceded_by_vowel(i)
        else:
            is_forte = True
        if is_forte:
            if i in prefix_ends:
                prefix_forte[i] = True   # dagesh de l'article, du wa-, de mi- : non écrit
            else:
                forte[i] = True

    # 4. Qamets : long ou bref.
    stem_end = n - suffix_len
    binyan = stem_morph[1:2] if stem_morph.startswith("V") else ""
    conj = stem_morph[2:3] if stem_morph.startswith("V") else ""

    # les exceptions lexicales visent la PREMIÈRE voyelle du radical, si c'est un qamets
    first_vowel = next((k for k in range(stem_start, n)
                        if cl[k].role != "mater" and (cl[k].point not in (None, SHVA) or cl[k].vowel)), -1)
    first_stem_qamets = first_vowel if first_vowel >= 0 and cl[first_vowel].point == QAMATS else -1

    def verb_qamets_long(i, closed, before_hataf_qamets):
        if not binyan or before_hataf_qamets:
            return False
        if unstressed_word and closed and i + 1 == n - 1:
            return False                       # devant maqqef : timshol-bō
        if i + 1 < n and forte[i + 1] and not cl[i].stressed and not cl[i].has(METEG):
            return False                       # pual, suffixes : məʾoddām, ḥonnénī
        if binyan == "H":
            return False                       # hofal : hoqṭal
        if binyan == "j" or (binyan == "q" and conj == "i" and i == stem_start + 1 and cl[stem_start].point == SHVA):
            return False                       # yofyāfīthā ; təʾokhləhū
        if binyan == "q" and conj in ("c", "v"):
            return False                       # qoṭlō, qoṭlī
        if conj in ("w", "j") and closed and i + 1 >= stem_end - 1:
            return False                       # wayyāqom
        j = i + 1
        if j + 1 < n and cl[j].point == SHVA and cl[j + 1].base in BGDKPT and cl[j + 1].has(DAGESH):
            return False                       # dagesh doux après le shva : syllabe fermée (yākholtā)
        if closed and j == n - 1 and not cl[i].stressed:
            return False                       # finale fermée atone
        return True

    def closes_syllable(j):
        if j >= n:
            return False
        c = cl[j]
        if c.role in ("mater", "quiescent", "vowel_only"):
            return False
        if forte[j]:
            return True
        if c.point == HATAF_QAMATS:
            return True
        if c.point == SHVA:
            return True
        if c.point is None and c.vowel is None and j == n - 1:
            return True
        if c.base in BGDKPT and c.has(DAGESH) and not prefix_forte[j]:
            return True   # dagesh après voyelle = fort
        return False

    # wayyiqtol et jussif des verbes creux ou géminés : wa-yāqom, wa-yāshov, wa-tāřots.
    hollow_short_final = conj in ("w", "j") and binyan == "q" and stem_end == n and n - stem_start == 3 \
        and all(cl[k].point == QAMATS for k in (stem_start, stem_start + 1)) and cl[n - 1].point is None \
        and cl[n - 1].role == "cons"

    for i in range(n - 1, -1, -1):   # de droite à gauche : le qamets suivant est déjà lu
        c = cl[i]
        if c.has(QAMATS_QATAN):
            c.vowel, c.vowel_kind = "o", "qamets_qatan"; continue
        if c.point != QAMATS:
            continue
        j = i + 1
        nxt_is_hataf_qamets = j < n and (cl[j].point == HATAF_QAMATS or
                                         (cl[j].base in GUTTURALS and cl[j].vowel_kind == "qamets_qatan"))
        closed = closes_syllable(j)
        only_meteg = accented and not any(q.marks & ACCENTS for q in cl)
        if i < stem_start and ((bare_preposition and nxt_is_hataf_qamets
                                    and (stem_lemma not in ARTICLE_IMPLIED_LEMMAS or stem_morph.endswith("c")))
                               or (unstressed_word and closed and i == n - 2)):
            c.vowel, c.vowel_kind = "o", "qamets_qatan"   # sans article : bo-ḥŏřī ; ko-l
        elif i < stem_start:
            # qamets d'un préfixe (hā-, wā-, lā-) : allongement, toujours long
            c.vowel, c.vowel_kind = "ā", "qamets_gadol"
        elif stem_lemma in EVERY_QAMETS:
            v = EVERY_QAMETS[stem_lemma]
            c.vowel, c.vowel_kind = v, ("qamets_gadol" if v == "ā" else "qamets_qatan")
        elif nxt_is_hataf_qamets and binyan == "H" or (
                binyan == "q" and conj == "c" and suffix_len and j < n - 1 and cl[j].vowel_kind == "qamets_qatan"):
            c.vowel, c.vowel_kind = "o", "qamets_qatan"   # thoʿovdém ; moʾoskhèm, qořovkhèm
        elif binyan == "q" and conj in ("c", "v") and j < stem_end and cl[j].point == SHVA \
                and (i == stem_start or (conj == "c" and cl[j].base != "ת")):
            c.vowel, c.vowel_kind = "o", "qamets_qatan"   # shomřénī ; ʾăkholkhā : la voyelle de shəmoř, ʾăkhol
        elif stem_lemma in FIRST_QAMETS_EXCEPTIONS and i == first_stem_qamets \
                and (i == stem_start or stem_lemma not in FIRST_LETTER_ONLY_LEMMAS):
            v = FIRST_QAMETS_EXCEPTIONS[stem_lemma]
            c.vowel, c.vowel_kind = v, ("qamets_gadol" if v == "ā" else "qamets_qatan")
        elif stem_lemma in QAMETS_QATAN_LEMMAS and i == first_stem_qamets:
            c.vowel, c.vowel_kind = "o", "qamets_qatan"
        elif hollow_short_final and i >= stem_start:
            c.vowel, c.vowel_kind = ("o", "qamets_qatan") if i == n - 2 else ("ā", "qamets_gadol")
        elif nxt_is_hataf_qamets and cl[j].point == HATAF_QAMATS and i >= stem_start:
            c.vowel, c.vowel_kind = "o", "qamets_qatan"   # Noʿŏmī, tsohŏřayim : le meteg n'y change rien
        elif j + 1 < n and cl[j].point == SHVA and cl[j + 1].point == SHVA and not c.has(METEG) and not c.stressed:
            c.vowel, c.vowel_kind = "o", "qamets_qatan"   # deux shvas de suite : le premier ferme la syllabe (yoḥnəkhā)
        elif verb_qamets_long(i, closed, nxt_is_hataf_qamets):
            # verbe : le qamets bref n'existe qu'à l'infinitif construit et à
            # l'impératif qal, au hofal, et en finale du wayyiqtol/jussif court
            c.vowel, c.vowel_kind = "ā", "qamets_gadol"
        elif j == stem_end - 1 and j < n and cl[j].point == SHVA and stem_end < n \
                and cl[stem_end].base == "כ" and cl[stem_end].point == QAMATS and not forte[j]:
            # nom + suffixe -ְךָ : dəvārəkhā, səkhārəkhā — qamets long, shva prononcé
            c.vowel, c.vowel_kind = "ā", "qamets_gadol"
        elif not binyan and j == stem_end - 1 < n - 1 and cl[j].base == "ת" and stem_lemma != "6596":
            c.vowel, c.vowel_kind = "ā", "qamets_gadol"   # -āth- devant un suffixe : minḥāthhōn (mais pothhén)
        elif not binyan and j < n and cl[j].base == "י" and cl[j].point == SHVA:
            c.vowel, c.vowel_kind = "ā", "qamets_gadol"   # qadmāythāʾ
        elif c.stressed or c.has(METEG):
            c.vowel, c.vowel_kind = "ā", "qamets_gadol"
        elif closed and accented and j == n - 1 and cl[j].point is None and not (
                (binyan == "q" and conj in ("c", "v", "i", "j", "w", "h")) or stem_lemma in SHORTENED_BEFORE_MAQQEF_LEMMAS):
            c.vowel, c.vowel_kind = "ā", "qamets_gadol"   # hā-ʿām- , ʾādām- : le maqqef n'abrège pas ces noms
        elif nxt_is_hataf_qamets or (closed and (accented or j < n - 1 or (j == n - 1 and cl[j].point == SHVA))):
            c.vowel, c.vowel_kind = "o", "qamets_qatan"
            if not accented:
                doubts.append(f"qamets bref déduit sans accent ({c.letter})")
        elif closed and not accented:
            # syllabe finale fermée, accent inconnu : on la suppose tonique
            c.vowel, c.vowel_kind = "ā", "qamets_gadol"
            doubts.append(f"qamets final fermé, accent inconnu ({c.letter})")
        else:
            c.vowel, c.vowel_kind = "ā", "qamets_gadol"

    # 5. Autres voyelles.
    simple = {HIRIQ: "i", TSERE: "é", SEGOL: "è", PATAH: "a", QUBUTS: "u",
              HATAF_PATAH: "ă", HATAF_SEGOL: "ĕ", HATAF_QAMATS: "ŏ"}
    for i, c in enumerate(cl):
        if c.vowel is not None or c.role == "mater":
            continue
        p = c.point
        if p in simple:
            c.vowel = simple[p]
            if c.vowel_kind == "hiriq_yod":
                c.vowel = "ī"
            elif c.vowel_kind == "tsere_yod":
                c.vowel = "é"
            elif c.vowel_kind == "segol_yod":
                c.vowel = "è"
        elif p == HOLAM:
            if c.base == "ו" and (c.has(HOLAM_HASER_VAV) or True):
                c.vowel = "o" if HOLAM_SELON_ECRIT else "ō"   # vav consonne + holam
            else:
                c.vowel = "o" if HOLAM_SELON_ECRIT else "ō"
            c.vowel_kind = "holam_haser"
    if not HOLAM_SELON_ECRIT:
        for c in cl:
            if c.vowel == "o" and c.vowel_kind in ("holam_haser",):
                c.vowel = "ō"

    # 6. Shva : prononcé ou muet.
    def vowel_of(q):
        return q.vowel if q is not None else None

    for i, c in enumerate(cl):
        if c.point != SHVA:
            continue
        rest = cl[i + 1:]
        if all(r.point in (None, SHVA) and r.vowel is None and r.role != "mater" for r in rest):
            c.vowel_kind = "shva_silent"; continue   # fin de mot
        vocal = False
        reason = ""
        if i == 0:
            vocal = True
        elif forte[i] or prefix_forte[i]:
            vocal = True
        elif i == stem_start and i in prefix_ends and cl[i - 1].point == PATAH \
                and c.base in set("ילמנקושצ") and not c.has(DAGESH):
            vocal = True
            reason = f"shva sous {c.letter} : gémination élidée après le préfixe, lu prononcé"
        elif cl[i - 1].point == SHVA and cl[i - 1].vowel_kind == "shva_silent":
            vocal = True                                # second de deux shvas
        elif i + 1 < n and cl[i + 1].base == c.base:
            vocal = True                                # deux consonnes identiques
        else:
            pv = prev_vowel_cluster(i)
            v = vowel_of(pv)
            pv_idx = cl.index(pv) if pv is not None else -1
            is_long = v in LONG_VOWELS or (pv is not None and pv.point == HOLAM)
            if is_long and pv_idx in main_stress:
                vocal = False   # voyelle longue tonique : la syllabe se ferme (lāy-lāh)
            elif is_long:
                vocal = True
        # Un dagesh doux juste après prouve une syllabe fermée.
        if vocal and i + 1 < n and cl[i + 1].base in BGDKPT and cl[i + 1].has(DAGESH) \
                and not forte[i + 1] and i != 0 and not forte[i]:
            vocal = False
        if i in prefix_ends and i == stem_start and not vocal and i > 0:
            reason = reason or "préfixe soudé : le shva du mot ferme la syllabe du préfixe"
        if reason:
            doubts.append(reason)
        c.vowel_kind = "shva_vocal" if vocal else "shva_silent"
        c.vowel = "ə" if vocal else None

    # 7. Assemblage.
    tokens: list[tuple[str, str]] = []
    stem_tokens_start = None
    for i, c in enumerate(cl):
        if i in prefix_ends and i > 0:
            tokens.append(("-", "prefix_hyphen"))
        if i == stem_start:
            stem_tokens_start = len(tokens)
        if c.role == "mater":
            if c.base == "ה":
                tokens.append(("h", "mater_he"))
            continue
        if c.role == "vowel_only":
            tokens.append((c.vowel, "shuruq"))
            continue
        # consonne
        b = c.base
        if b == "ש":
            if c.has(SIN_DOT):
                cons = "s"
            else:
                cons = "sh"
                if not c.has(SHIN_DOT):
                    doubts.append("ש sans point : lu shin")
        elif c.has(DAGESH) and b in CONSONANT_HARD:
            cons = CONSONANT_HARD[b]
        else:
            cons = CONSONANT_SOFT[b]
        furtive = (i == n - 1 and c.point == PATAH and b in ("ח", "ע") or
                   (i == n - 1 and c.point == PATAH and b == "ה" and c.has(DAGESH)))
        if furtive:
            tokens.append(("a", "patah_furtive"))
            tokens.append((cons, "cons"))
            continue
        if forte[i]:
            tokens.append((cons, "gem"))
        if prefix_forte[i]:
            tokens.append(("", "prefix_gem"))
        tokens.append((cons, "cons" if c.role != "quiescent" else "quiescent"))
        if c.vowel:
            tokens.append((c.vowel, c.vowel_kind or "vowel"))
        elif c.vowel_kind == "shva_silent":
            tokens.append(("", "shva_silent"))

    # Doute de sandhi : bgdkpt initial sans dagesh, sans préfixe.
    if stem_start == 0 and cl[0].base in BGDKPT and not cl[0].has(DAGESH):
        doubts.append(f"{cl[0].letter} initial sans dagesh (le mot précédent finit par une voyelle) : rendu tel quel")

    if proper and stem_tokens_start is not None:
        for k in range(stem_tokens_start, len(tokens)):
            t, kind = tokens[k]
            letters = [ch for ch in t if ch.isalpha() and ch not in "ʾʿ"]
            if letters:
                idx = t.index(letters[0])
                tokens[k] = (t[:idx] + t[idx].upper() + t[idx + 1:], kind)
                break

    text = "".join(t for t, _ in tokens)
    if proper:
        text = capitalize_proper_noun(text, stem_lemma)
    return Analysis(text, doubts, tokens)


# --- Le témoin -----------------------------------------------------------

_INDEX = None


def witness_index():
    """clé (sans accents) -> Counter[(forme accentuée, seg, morph, lemme)] et refs."""
    global _INDEX
    if _INDEX is not None:
        return _INDEX
    if os.path.exists(CACHE):
        with open(CACHE, "rb") as fh:
            _INDEX = pickle.load(fh)
        return _INDEX
    idx: dict[str, Counter] = {}
    stems: dict[str, Counter] = {}
    refs: dict[tuple, list] = {}
    for path in sorted(glob.glob(os.path.join(WITNESS_DIR, "*.jsonl"))):
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                d = json.loads(line)
                for wi, w in enumerate(d["w"]):
                    t = unicodedata.normalize("NFC", w["t"])
                    if wi == len(d["w"]) - 1 and METEG in t:
                        k = t.rindex(METEG)
                        t = t[:k] + SILLUQ + t[k + 1:]
                    o = w.get("oshb", {})
                    cand = (t, unicodedata.normalize("NFC", o.get("seg", "")), o.get("morph", ""), o.get("lem", ""))
                    key = strip_marks(t)
                    idx.setdefault(key, Counter())[cand] += 1
                    # le radical seul, sans ses préfixes : une seconde entrée
                    if cand[1]:
                        plens, _np, lemma, spos, slen = _segments(cand[1], cand[2], cand[3])
                        if plens:
                            k = sum(plens)
                            cut = _cut_after_letters(t, k)
                            if cut and cut[0] not in BGDKPT:
                                j = 1
                                while j < len(cut) and not ("\u05D0" <= cut[j] <= "\u05EA"):
                                    j += 1
                                cut = cut[:j].replace(DAGESH, "") + cut[j:]   # dagesh de l'article
                            seg_rest = "/".join(cand[1].split("/")[len(plens):])
                            morph_rest = "H" + "/".join(cand[2].split("/")[len(plens):])
                            lem_rest = "/".join(cand[3].split("/")[len(plens):])
                            sc = (cut, seg_rest if "/" in seg_rest else "", morph_rest, lem_rest)
                            stems.setdefault(strip_marks(cut), Counter())[sc] += 1
                    lst = refs.setdefault(cand, [])
                    if len(lst) < 50:
                        lst.append(d["ref"])
    for k, c in stems.items():
        if k not in idx:
            idx[k] = Counter({(a, b, m, l + "|radical"): v for (a, b, m, l), v in c.items()})
    _INDEX = (idx, refs)
    with open(CACHE, "wb") as fh:
        pickle.dump(_INDEX, fh)
    return _INDEX


def _segments(seg: str, morph: str, lem: str):
    """Rend (longueurs des préfixes, nom propre ?, lemme du radical,
    morph du radical, longueur des suffixes en lettres)."""
    parts = seg.split("/") if seg else []
    mparts = morph.split("/") if morph else []
    lparts = lem.split("/") if lem else []
    if mparts:
        mparts[0] = mparts[0][1:]  # langue (H/A)
    if not parts:
        pos = mparts[0] if mparts else ""
        return [], pos.startswith("Np"), (lparts[-1] if lparts else ""), pos, 0
    # radical = dernière partie qui n'est pas un suffixe
    # (S : pronom ou ה locatif ; Td final : l'article araméen, qui se pose après le nom)
    stem = max((k for k, m in enumerate(mparts)
                if not m.startswith("S") and not (k and k == len(mparts) - 1 and m == "Td")), default=0)
    if len(parts) != len(mparts):
        stem = 0
    prefix_lens = [len(letters_only(p)) for p in parts[:stem]]
    suffix_len = sum(len(letters_only(p)) for p in parts[stem + 1:])
    pos = mparts[stem] if stem < len(mparts) else ""
    lemma = lparts[-1] if lparts else ""
    # Préposition composée, entrée de dictionnaire : un seul bloc (lifnei, mippənei).
    prefix_lemmas = lparts[:-1]
    if prefix_lens and prefix_lemmas and (prefix_lemmas[-1], lemma) in COMPOUND_PREPOSITIONS \
            and (pos.startswith("R") or pos.endswith("c")):   # état construit seulement : bəthōkh, pas bat-tāwèkh
        prefix_lens = prefix_lens[:-1]
    return prefix_lens, pos.startswith("Np"), lemma, pos, suffix_len


def _ends_with_bare_preposition(morph: str, prefix_lens: list[int]) -> bool:
    """Le préfixe collé au radical est-il une préposition sans article ?"""
    return bool(prefix_lens) and morph[1:].split("/")[len(prefix_lens) - 1] == "R"


def _cut_after_letters(t: str, k: int) -> str:
    """La partie de `t` qui suit ses k premières lettres."""
    seen = 0
    for pos, ch in enumerate(t):
        if "\u05D0" <= ch <= "\u05EA":
            if seen == k:
                return t[pos:]
            seen += 1
    return ""


def _toggle_initial_dagesh(t: str) -> str:
    """Le dagesh doux initial suit le vault, non l'occurrence du témoin."""
    j = 1
    while j < len(t) and not ("\u05D0" <= t[j] <= "\u05EA"):
        j += 1
    head, tail = t[:j], t[j:]
    if DAGESH in head:
        return head.replace(DAGESH, "", 1) + tail
    return t[0] + DAGESH + t[1:]


_LETTER_INDEX = None


def _edit_distance(a: str, b: str) -> int:
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


def _nearest_witness_form(key: str):
    """Forme du témoin la plus proche : mêmes consonnes (matres ו/י tolérées),
    distance d'édition minimale sur les points."""
    global _LETTER_INDEX
    idx, _ = witness_index()
    if _LETTER_INDEX is None:
        _LETTER_INDEX = {}
        for k in idx:
            _LETTER_INDEX.setdefault(letters_only(k), []).append(k)
            bare = letters_only(k).replace("ו", "").replace("י", "")
            _LETTER_INDEX.setdefault("~" + bare, []).append(k)
    pool = set(_LETTER_INDEX.get(letters_only(key), [])) | \
        set(_LETTER_INDEX.get("~" + letters_only(key).replace("ו", "").replace("י", ""), []))
    if not pool:
        return None
    best = min(pool, key=lambda k: (_edit_distance(k, key), -sum(idx[k].values())))
    if _edit_distance(best, key) > 3:
        return None
    return best, idx[best]


def _heuristic_prefixes(word: str) -> tuple[list[int], list[str]]:
    cl = clusters_of(word)
    if len(cl) > 2 and cl[0].base == "ו":
        p = cl[0].point
        if p == SHVA or (p is None and cl[0].has(DAGESH)) or p in (PATAH, QAMATS, HIRIQ, SEGOL, HATAF_PATAH):
            return [1], ["préfixe ו déduit sans le témoin"]
    if len(cl) > 2 and cl[0].base == "ה" and cl[0].point == PATAH and cl[1].has(DAGESH):
        return [1], ["article déduit sans le témoin"]
    return [], ["mot absent du témoin : préfixe non vérifié"]


def analyser_mot(word: str, nom_propre: bool | None = None, prefer_refs: set | None = None,
                 noms_divins: bool = True) -> Analysis:
    word = unicodedata.normalize("NFC", word.strip())
    if not any(ch in VOWEL_POINTS for ch in word):
        a = _transliterate_segmented(word, [], accented=False, proper=bool(nom_propre), stem_lemma=None)
        a.doubts = ["mot sans points : la graphie se lit sur les points, consonnes seules"] + a.doubts
        return a
    idx, refs = witness_index()
    key = strip_marks(word)
    cands = idx.get(key)
    adjusted = False
    if not cands:
        # le dagesh doux initial dépend du mot précédent : essayer sans/avec
        cl = clusters_of(key)
        if cl and cl[0].base in BGDKPT:
            alt = key.replace(DAGESH, "", 1) if cl[0].has(DAGESH) else key[0] + DAGESH + key[1:]
            cands = idx.get(unicodedata.normalize("NFC", alt))
            adjusted = bool(cands)
    if not cands:
        near = _nearest_witness_form(key)
        if near:
            nkey, ncands = near
            (t, seg, morph, lem), _ = ncands.most_common(1)[0]
            plens, is_np, lemma, spos, slen = _segments(seg, morph, lem)
            w = _transliterate_segmented(t, list(plens), True, False, lemma, spos)
            extra = len(letters_only(nkey)) - len(letters_only(key))
            if extra > 0 and letters_only(nkey).endswith(letters_only(key)):
                while plens and extra > 0:      # la voisine porte un préfixe de plus
                    extra -= plens.pop(0)
                if extra != 0:
                    plens = []
            elif extra != 0:
                plens = plens if sum(plens) and letters_only(nkey)[:sum(plens)] == letters_only(key)[:sum(plens)] else []
            if sum(plens) <= len(clusters_of(key)):
                a = _transliterate_segmented(word, plens, accented=False,
                                             proper=bool(nom_propre) if nom_propre is not None else is_np,
                                             stem_lemma=lemma, stem_morph=spos, suffix_len=slen)
                a.doubts = [f"forme absente du témoin ; la plus proche est {nkey} ({w.text}) : segmentation prise chez elle, accent inconnu"] + a.doubts
                return a
    if not cands:
        plens, doubts = _heuristic_prefixes(word)
        a = _transliterate_segmented(word, plens, accented=False, proper=bool(nom_propre), stem_lemma=None)
        a.doubts = doubts + a.doubts
        return a

    items = list(cands.items())
    if prefer_refs:
        pref = [(c, k) for c, k in items if any(r in prefer_refs for r in refs.get(c, []))]
        if pref:
            items = pref
    hebrew = [(c, k) for c, k in items if c[2].startswith("H")]
    if hebrew:
        items = hebrew
    results: Counter = Counter()      # par forme en minuscules
    casings: dict[str, Counter] = {}
    sample: dict[str, Analysis] = {}
    for (t, seg, morph, lem), count in items:
        if adjusted:
            t = _toggle_initial_dagesh(t)
        from_stem = lem.endswith("|radical")
        if from_stem:
            lem = lem[:-len("|radical")]
        plens, is_np, lemma, spos, slen = _segments(seg, morph, lem)
        proper = is_np if nom_propre is None else nom_propre
        divine = noms_divins and lemma in DIVINE_LEMMAS
        if lemma in TETRAGRAM_LEMMAS:
            a = _transliterate_segmented(t, plens, True, False, lemma)
            prefix = a.text.rsplit("-", 1)[0] + "-" if plens else ""
            a = Analysis(prefix + "YHWH", ["tétragramme : YHWH, voyelles du qeré ignorées"], [("YHWH", "cons")])
        else:
            a = _transliterate_segmented(t, plens, True, proper or divine, lemma, spos, slen,
                                         bare_preposition=_ends_with_bare_preposition(morph, plens))
            if divine:
                a.doubts.append(f"casse selon le sens : nom divin ({DIVINE_LEMMAS[lemma]}), majuscule seulement s'il désigne Dieu")
        if from_stem:
            a.doubts.append("forme lue au témoin seulement avec un préfixe : accent pris chez elle")
        low = a.text.lower()
        results[low] += count
        casings.setdefault(low, Counter())[a.text] += count
        sample.setdefault(a.text, a)
    best_low, _ = results.most_common(1)[0]
    best = casings[best_low].most_common(1)[0][0]
    out = sample[best]
    doubts = list(out.doubts)
    total = sum(results.values())
    minor = lambda k: k / total < MINOR_SHARE
    if sum(1 for k in casings[best_low].values() if not minor(k)) > 1:
        alts = " / ".join(f"{t} ({k})" for t, k in casings[best_low].most_common())
        doubts.append(f"casse selon le sens : nom propre ou nom commun au témoin : {alts}")
    if sum(1 for k in results.values() if not minor(k)) > 1:
        alts = " / ".join(f"{t} ({k})" for t, k in results.most_common() if not minor(k))
        doubts.append(f"lectures divergentes au témoin : {alts}")
    if adjusted:
        doubts.append("forme trouvée au témoin après ajustement du dagesh initial")
    return Analysis(out.text, doubts, out.tokens)


def analyser(expr: str, nom_propre: bool | None = None, prefer_refs: set | None = None,
             noms_divins: bool = True) -> Analysis:
    """Plusieurs mots : espaces, maqqef (־) ou trait d'union ASCII."""
    expr = unicodedata.normalize("NFC", expr.strip())
    texts, doubts, tokens = [], [], []
    word = ""
    seps = []
    for ch in expr + " ":
        if ch in (" ", MAQAF, "-"):
            if word:
                a = analyser_mot(word, nom_propre, prefer_refs, noms_divins)
                texts.append(a.text)
                doubts.extend(d for d in a.doubts if d not in doubts)
                tokens.extend(a.tokens)
                word = ""
                seps.append("-" if ch in (MAQAF, "-") else " ")
                tokens.append((seps[-1], "maqqef" if ch != " " else "space"))
            continue
        word += ch
    out = "".join(t + s for t, s in zip(texts, seps)).rstrip(" -")
    return Analysis(out, doubts, tokens[:-1])


def translitterer(mot_hebreu: str, nom_propre: bool = False) -> str:
    """Translittère un mot (ou une suite de mots) hébreu pointé.
    nom_propre=False : la majuscule vient seulement des noms propres et des
    noms divins reconnus au témoin ; True la force."""
    return analyser(mot_hebreu, nom_propre=True if nom_propre else None).text


if __name__ == "__main__":
    import sys
    for arg in sys.argv[1:]:
        a = analyser(arg)
        print(arg, "→", a.text, ("  [" + " ; ".join(a.doubts) + "]") if a.doubts else "")
