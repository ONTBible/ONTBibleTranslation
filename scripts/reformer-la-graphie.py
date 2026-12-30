#!/usr/bin/env python3
"""Reformer la graphie du vault — la réforme du 16 décembre 2026 (§2.9).

Chaque lettre latine qu'il change est confrontée à la lettre hébraïque, avec
ses points, qu'elle rend. Rien n'est deviné : ce qui ne s'aligne pas, ou
s'aligne de deux façons, est signalé et laissé tel quel.

    python3 scripts/reformer-la-graphie.py                 l'essai (par défaut)
    python3 scripts/reformer-la-graphie.py --essai --rapport DOSSIER
    python3 scripts/reformer-la-graphie.py --appliquer --rapport DOSSIER

## Ce qu'il change, et rien d'autre

    ח                       ch, h, kh   →  ḥ
    ו consonne              v           →  w   (ww s'il porte un dagesh fort)
    ב sans dagesh           v, b        →  ḇ   (et ב avec dagesh : v → b)
    א, ע                    absents     →  ʾ, ʿ   partout, muets compris
    dagesh fort du mot      simple      →  doublé (shsh pour le shin, tts pour le tsade)
    dagesh d'un préfixe     doublé      →  simple
    préfixe inséparable     collé       →  trait d'union (ha- interrogatif compris ;
                                           les composés lexicalisés restent d'un bloc)
    maqqef                  espace      →  trait d'union
    he final omis           —           →  h   (règle à part : faute_preexistante)

La règle `livre` (noms de livres) est mesurée et **ne s'applique pas encore** :
elle casse la jointure du §2.6 et les renvois du pipeline. `--exclure-regle livre`.

Les voyelles ne sont pas fixées par le §2.9 : elles restent caractère pour
caractère, comme tout ce qui n'est pas dans ce tableau.

## Où il lit la vérité

- l'hébreu pointé que le vault écrit à côté de la translittération (niveau 3) :
  c'est lui qui dit quelle lettre est là et quel point elle porte ;
- la morphologie du témoin (`sources/he-wlc/`, champ `seg` d'OSHB) : c'est
  elle qui dit où finit un préfixe. Un mot qu'elle ne porte pas n'est pas
  segmenté au jugé ;
- pour les formes sans hébreu à côté (gras, liens, italiques, `## Formes`,
  noms de fiches) : une table bâtie sur ce que le vault déclare avec son
  hébreu. Une forme absente de la table, ou qui y a deux issues, est signalée.

## Ce qu'il ne touche jamais

L'écriture hébraïque, `sources/`, `sessions/`, `restranscriptions/`,
`passages/`, `context/`, `knowledge/`, `DECISIONS.md`, les journaux de
synchronisation, les noms de dossiers et de fichiers de livres. Dans
`CLAUDE.md`, seules les déclarations : les puces du §2.5, les tableaux du §3
et du §2.6.

`--appliquer` n'invente rien : il rejoue `modifications.json` et
`renommages-fiches.json` tels que l'essai les a écrits, et refuse une ligne
qui a changé depuis.
"""

from __future__ import annotations

import argparse
import collections
import glob
import json
import os
import random
import re
import sys
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from vault_trees import DRAFTS, LOCKED  # noqa: E402

VAULT = Path(__file__).resolve().parent.parent

# ─────────────────────────────────────────────────────────────────────────────
# L'hébreu
# ─────────────────────────────────────────────────────────────────────────────

SHEVA = "\u05B0"
HATAF_SEGOL = "\u05B1"
HATAF_PATAH = "\u05B2"
HATAF_QAMATS = "\u05B3"
HIRIQ = "\u05B4"
TSERE = "\u05B5"
SEGOL = "\u05B6"
PATAH = "\u05B7"
QAMATS = "\u05B8"
HOLAM = "\u05B9"
HOLAM_HASER = "\u05BA"
QUBUTS = "\u05BB"
DAGESH = "\u05BC"
METEG = "\u05BD"
MAQAF = "\u05BE"
RAFE = "\u05BF"
SHIN_DOT = "\u05C1"
SIN_DOT = "\u05C2"
QAMATS_QATAN = "\u05C7"

VOWEL_TYPE = {
    SHEVA: "sheva",
    HATAF_SEGOL: "hataf_e",
    HATAF_PATAH: "hataf_a",
    HATAF_QAMATS: "hataf_o",
    HIRIQ: "i",
    TSERE: "e",
    SEGOL: "e",
    PATAH: "a",
    QAMATS: "qamats",
    HOLAM: "o",
    HOLAM_HASER: "o",
    QUBUTS: "u",
    QAMATS_QATAN: "o",
}
FULL_VOWELS = {"a", "qamats", "e", "i", "o", "u"}
HATAF = {"hataf_a", "hataf_e", "hataf_o"}

FINALS = {"ך": "כ", "ם": "מ", "ן": "נ", "ף": "פ", "ץ": "צ"}
BGDKPT = set("בגדכפת")
HEBREW_LETTERS = "אבגדהוזחטיכךלמםנןסעפףצץקרשת"
GUTTURALS = set("אהחער")
PREFIX_LETTERS = set("והבכלמש")
HEBREW_LETTER = re.compile(r"[א-ת]")
HEBREW_ANY = re.compile(r"[\u0590-\u05FF]")

# Ce qui ne sert qu'à la cantillation ou à la mise en page du témoin.
_STRIP = set(chr(c) for c in range(0x0591, 0x05B0)) | {
    METEG,
    RAFE,
    "\u05C0",
    "\u05C3",
    "\u05C4",
    "\u05C5",
    "\u05C6",
    "\u034F",
    "\u200C",
    "\u200D",
    "/",
}


def strip_hebrew(word: str) -> str:
    """Retire la cantillation et ce qui ne dit pas la lettre ni son point."""
    word = unicodedata.normalize("NFC", word)
    return unicodedata.normalize("NFC", "".join(c for c in word if c not in _STRIP))


def hebrew_key(word: str) -> str:
    """Clé de jointure avec le témoin : même mot, mêmes points."""
    s = strip_hebrew(word).replace(QAMATS_QATAN, QAMATS).replace(HOLAM_HASER, HOLAM)
    return unicodedata.normalize("NFC", s)


def skeleton_key(word: str) -> str:
    """Clé de repli : les lettres, le dagesh et le point du shin, sans voyelles."""
    keep = {DAGESH, SHIN_DOT, SIN_DOT}
    s = strip_hebrew(word)
    return "".join(c for c in s if HEBREW_LETTER.match(c) or c in keep)


@dataclass
class Letter:
    base: str
    final: bool = False
    dagesh: bool = False
    dot: str | None = None
    vowels: list = field(default_factory=list)

    @property
    def vtype(self) -> str | None:
        for v in self.vowels:
            return VOWEL_TYPE[v]
        return None


def parse_hebrew_word(word: str) -> list[Letter]:
    letters: list[Letter] = []
    for c in strip_hebrew(word):
        if HEBREW_LETTER.match(c):
            letters.append(Letter(base=FINALS.get(c, c), final=c in FINALS))
        elif not letters:
            continue
        elif c == DAGESH:
            letters[-1].dagesh = True
        elif c == SHIN_DOT:
            letters[-1].dot = "shin"
        elif c == SIN_DOT:
            letters[-1].dot = "sin"
        elif c in VOWEL_TYPE:
            letters[-1].vowels.append(c)
    # Le holam posé sur un alef muet appartient à la consonne d'avant (רֹאשׁ
    # s'encode parfois ראֹשׁ) : on le lui rend, l'alef reste quiescent.
    for i in range(1, len(letters)):
        cur, prev = letters[i], letters[i - 1]
        if cur.base == "א" and cur.vowels == [HOLAM] and not prev.vowels and prev.base != "ו":
            prev.vowels = [HOLAM]
            cur.vowels = []
    return letters


def is_pointed(letters: list[Letter]) -> bool:
    return any(L.vowels or L.dagesh for L in letters)


def letter_name(L: Letter) -> str:
    names = {
        "א": "alef", "ב": "bet", "ג": "gimel", "ד": "dalet", "ה": "he", "ו": "vav",
        "ז": "zayin", "ח": "het", "ט": "tet", "י": "yod", "כ": "kaf", "ל": "lamed",
        "מ": "mem", "נ": "noun", "ס": "samekh", "ע": "ayin", "פ": "pe", "צ": "tsade",
        "ק": "qof", "ר": "resh", "ש": "shin", "ת": "tav",
    }
    n = names[L.base]
    if L.base == "ש" and L.dot == "sin":
        n = "sin"
    return n


# ─────────────────────────────────────────────────────────────────────────────
# Le rôle de chaque lettre, et ce que son dagesh veut dire
# ─────────────────────────────────────────────────────────────────────────────


def letter_roles(letters: list[Letter], pointed: bool) -> list[str]:
    """Consonne, voyelle portée par un vav, lettre-support, ou quiescente."""
    roles = []
    n = len(letters)

    def prev_vocalized(i: int) -> bool:
        return i > 0 and bool(letters[i - 1].vowels)

    for i, L in enumerate(letters):
        if not pointed:
            roles.append("ambig" if L.base in "וי" else "cons")
            continue
        if L.base == "ו":
            if HOLAM_HASER in L.vowels:
                roles.append("cons")
            elif L.vowels == [HOLAM]:
                roles.append("cons" if prev_vocalized(i) else "mater_o")
            elif L.dagesh and not L.vowels:
                if i == 0 or not prev_vocalized(i) or roles[i - 1] in ("mater_o", "shuruq"):
                    roles.append("shuruq")
                else:
                    roles.append("cons")
            else:
                roles.append("cons")
        elif L.base == "י":
            if L.vowels or L.dagesh:
                roles.append("cons")
            elif i > 0 and (letters[i - 1].vtype in FULL_VOWELS or roles[i - 1] in ("mater_o", "shuruq")):
                roles.append("glide")
            elif i == 0:
                roles.append("cons")
            else:
                roles.append("cons")
        elif L.base == "א":
            roles.append("cons" if L.vowels else "quiescent")
        elif L.base == "ה":
            if i == n - 1 and not L.dagesh and not L.vowels:
                roles.append("mater_final")
            elif i == n - 1 and L.dagesh:
                roles.append("mappiq")
            else:
                roles.append("cons")
        else:
            roles.append("cons")
    return roles


def dagesh_kinds(
    letters: list[Letter], roles: list[str], stem_start: int | None
) -> list[str | None]:
    """Fort, doux, ou produit par un préfixe — par la position (§2.9).

    Dans ב ג ד כ פ ת : en tête de mot ou après une syllabe fermée, le dagesh
    est doux ; après une voyelle pleine, il est fort. Ailleurs, un dagesh est
    toujours fort. Sur la première lettre du radical après un préfixe, le
    redoublement appartient au préfixe et ne s'écrit pas.
    """
    kinds: list[str | None] = []
    for i, L in enumerate(letters):
        if not L.dagesh:
            kinds.append(None)
            continue
        if roles[i] == "shuruq":
            kinds.append("shuruq")
            continue
        if L.base == "ה":
            kinds.append("mappiq")
            continue
        if L.base in GUTTURALS or L.base == "ר":
            kinds.append("anomal")
            continue
        if i == 0:
            kinds.append("initial")
            continue
        if stem_start is not None and stem_start > 0 and i == stem_start:
            kinds.append("prefixe")
            continue
        prev = letters[i - 1]
        open_syllable = prev.vtype in FULL_VOWELS or roles[i - 1] in (
            "mater_o",
            "shuruq",
            "glide",
            "quiescent",
        )
        if prev.vtype in HATAF:
            kinds.append("indecidable")
            continue
        if open_syllable:
            if stem_start is None and i <= 3 and all(
                letters[j].base in PREFIX_LETTERS for j in range(i)
            ):
                # Sans morphologie, une gémination en tête peut être celle
                # d'un préfixe : on ne tranche pas.
                kinds.append("sans_morphologie")
            else:
                kinds.append("forte")
            continue
        kinds.append("lene" if L.base in BGDKPT else "indecidable")
    return kinds


# ─────────────────────────────────────────────────────────────────────────────
# L'alignement : chaque lettre hébraïque face à ce qui la rend
# ─────────────────────────────────────────────────────────────────────────────

VOWEL_CHARS = set("aeiouéèêëàâäîïôöûüùáíóúāēīōūăĕŏ")


def _base_vowel(ch: str) -> str:
    return unicodedata.normalize("NFD", ch)[0]


VOWEL_TABLE = {
    "a": {"a": 0, "o": 40, "e": 70, "": 90},
    "qamats": {"a": 0, "o": 30, "e": 70, "": 90},
    "e": {"e": 0, "a": 60, "i": 60, "": 90, "ei": 50, "ai": 80},
    "i": {"i": 0, "e": 50, "": 90},
    "o": {"o": 0, "ou": 30, "u": 40, "a": 50, "": 90},
    "u": {"u": 0, "ou": 0, "o": 40, "": 90},
    "sheva": {"": 0, "e": 5, "a": 50, "i": 50, "o": 50, "u": 50},
    "hataf_a": {"a": 0, "e": 40, "": 60, "o": 60},
    "hataf_e": {"e": 0, "a": 40, "": 60, "i": 60},
    "hataf_o": {"o": 0, "a": 40, "": 60, "u": 60},
    "none": {"": 0},
    "any": {"": 20},
    "furtive": {"a": 0, "": 60, "e": 60},
    "mater_o": {"o": 0, "ou": 10, "u": 30, "": 100},
    "shuruq": {"u": 0, "ou": 0, "o": 50, "": 90},
}


def vowel_cost(vtype: str, run: str) -> int:
    r = "".join(_base_vowel(c) for c in run)
    table = VOWEL_TABLE[vtype]
    if r in table:
        return table[r]
    if vtype == "any":
        return 20 + 30 * len(r)
    return 100 + 50 * len(r)


@dataclass
class Unit:
    kind: str  # "C" consonne, "V" voyelle, "Y" le Nom
    li: int  # indice de la lettre
    vtype: str = ""
    cands: list = field(default_factory=list)  # (latin, coût, étiquette)


def doubled(s: str) -> str:
    """La graphie d'une consonne géminée.

    Le shin double son digramme (`shsh`, *ʾishshah*) ; le tsade double sa
    fermeture, parce que c'est elle qui se tient dans l'affriquée : `tts`
    (*ʿittsaḇon*, *mattsah*). Décision de l'auteur du 16 décembre 2026.
    """
    if s == "ts":
        return "tts"
    if s == "tz":
        return "ttz"
    return s + s


def _double(s: str) -> list[str]:
    out = [doubled(s)]
    if s == "sh":
        out.append("ssh")
    if s == "ts":
        out.append("tsts")
    return out


def consonant_candidates(L: Letter, role: str, kind: str | None, pointed: bool) -> list:
    b = L.base
    dag = L.dagesh and kind not in ("mappiq", "shuruq")
    if b == "א":
        empty = 30 if not pointed else 50
        return [("", empty, "vide"), ("ʾ", 0, "marque"), ("'", 20, "apostrophe"),
                ("\u2019", 20, "apostrophe"), ("\u02BC", 20, "apostrophe"), ("ʿ", 150, "inversee")]
    if b == "ע":
        empty = 30 if not pointed else 50
        return [("", empty, "vide"), ("ʿ", 0, "marque"), ("'", 20, "apostrophe"),
                ("\u2019", 20, "apostrophe"), ("\u02BC", 20, "apostrophe"), ("ʾ", 150, "inversee")]
    if b == "ה":
        if role == "mater_final" or not pointed:
            return [("h", 0, "h"), ("", 0 if pointed else 30, "vide")]
        return [("h", 0, "h"), ("", 150, "vide")]
    if b == "ח":
        return [("ḥ", 0, "ḥ"), ("ch", 0, "ch"), ("h", 30, "h"), ("kh", 60, "kh"), ("", 150, "vide")]
    if b == "ו":
        if role == "ambig":
            return [("w", 0, "w"), ("v", 0, "v"), ("o", 10, "voyelle"), ("u", 10, "voyelle"),
                    ("ou", 10, "voyelle"), ("", 30, "vide")] + [
                        ("ww", 30, "w+dbl"), ("vv", 30, "v+dbl")]
        singles = [("w", 0, "w"), ("v", 0, "v"), ("u", 100, "u"), ("", 150, "vide")]
    elif b == "י":
        if role == "ambig":
            return [("y", 0, "y"), ("i", 10, "voyelle"), ("e", 40, "voyelle"), ("", 20, "vide"),
                    ("yy", 30, "y+dbl")]
        if role == "glide":
            return [("", 0, "vide"), ("i", 10, "i"), ("y", 20, "y")]
        singles = [("y", 0, "y"), ("i", 30, "i"), ("j", 100, "j"), ("", 120, "vide")]
    elif b == "ב":
        if not pointed:
            singles = [("b", 0, "b"), ("v", 0, "v"), ("ḇ", 0, "ḇ")]
        elif L.dagesh:
            singles = [("b", 0, "b"), ("ḇ", 30, "ḇ"), ("v", 40, "v")]
        else:
            singles = [("ḇ", 0, "ḇ"), ("v", 0, "v"), ("b", 30, "b")]
    elif b == "כ":
        if not pointed:
            singles = [("k", 0, "k"), ("kh", 0, "kh"), ("ch", 80, "ch")]
        elif L.dagesh:
            singles = [("k", 0, "k"), ("kh", 50, "kh"), ("c", 80, "c"), ("q", 100, "q")]
        else:
            singles = [("kh", 0, "kh"), ("k", 40, "k"), ("ch", 80, "ch"), ("h", 100, "h")]
    elif b == "פ":
        if not pointed:
            singles = [("p", 0, "p"), ("f", 0, "f"), ("ph", 20, "ph")]
        elif L.dagesh:
            singles = [("p", 0, "p"), ("f", 50, "f"), ("ph", 60, "ph")]
        else:
            singles = [("f", 0, "f"), ("ph", 20, "ph"), ("p", 40, "p")]
    elif b == "ש":
        if L.dot == "sin":
            singles = [("s", 0, "s"), ("ś", 0, "ś"), ("sh", 60, "sh")]
        elif L.dot == "shin":
            singles = [("sh", 0, "sh"), ("š", 0, "š"), ("s", 60, "s")]
        else:
            singles = [("sh", 0, "sh"), ("s", 0, "s")]
    else:
        table = {
            "ג": [("g", 0, "g")],
            "ד": [("d", 0, "d")],
            "ז": [("z", 0, "z")],
            "ט": [("t", 0, "t"), ("ṭ", 0, "ṭ"), ("th", 50, "th")],
            "ל": [("l", 0, "l")],
            "מ": [("m", 0, "m")],
            "נ": [("n", 0, "n")],
            "ס": [("s", 0, "s")],
            "צ": [("ts", 0, "ts"), ("tz", 10, "tz"), ("ṣ", 0, "ṣ"), ("s", 80, "s"), ("z", 80, "z")],
            "ק": [("q", 0, "q"), ("ḳ", 0, "ḳ"), ("k", 40, "k"), ("c", 80, "c")],
            "ר": [("r", 0, "r")],
            "ת": [("t", 0, "t"), ("th", 20, "th")],
        }
        singles = table[b]
    out = list(singles)
    if b not in GUTTURALS and b != "ר":
        for s, c, tag in singles:
            if not s or tag == "u":
                continue
            for k, d in enumerate(_double(s)):
                extra = (0 if dag else 60) + (10 if k else 0)
                out.append((d, c + extra, tag + "+dbl"))
    return out


def is_yhwh(letters: list[Letter], start: int) -> bool:
    return [L.base for L in letters[start:]] == list("יהוה")


def build_units(letters: list[Letter], stem_start: int | None) -> tuple[list[Unit], list[str], list]:
    pointed = is_pointed(letters)
    roles = letter_roles(letters, pointed)
    kinds = dagesh_kinds(letters, roles, stem_start) if pointed else [None] * len(letters)
    units: list[Unit] = []
    n = len(letters)
    yhwh_at = None
    for s in range(0, min(n, 4)):
        if n - s == 4 and is_yhwh(letters, s) and (s == 0 or stem_start == s or stem_start is None):
            yhwh_at = s
    for i, L in enumerate(letters):
        if yhwh_at is not None and i >= yhwh_at:
            if i == yhwh_at:
                units.append(Unit("Y", i, cands=[("yhwh", 0, "nom"), ("ʾadonai", 50, "qere"),
                                                 ("adonai", 50, "qere")]))
            continue
        role = roles[i]
        if role in ("mater_o", "shuruq"):
            units.append(Unit("V", i, vtype=role))
            continue
        furtive = (
            pointed
            and i == n - 1
            and i > 0
            and (L.base in "חע" or (L.base == "ה" and L.dagesh))
            and L.vowels == [PATAH]
            and (letters[i - 1].vtype in FULL_VOWELS or roles[i - 1] in ("mater_o", "shuruq", "glide"))
        )
        if furtive:
            units.append(Unit("V", i, vtype="furtive"))
        units.append(Unit("C", i, cands=consonant_candidates(L, role, kinds[i], pointed)))
        if furtive:
            vt = "none"
        elif pointed:
            vt = L.vtype or "none"
        else:
            vt = "none" if i == n - 1 else "any"
        units.append(Unit("V", i, vtype=vt))
    return units, roles, kinds


@dataclass
class Step:
    kind: str  # "unit", "skip", "prefskip"
    u: int = -1
    pos: int = 0
    text: str = ""
    tag: str = ""
    cost: int = 0


def align(units: list[Unit], latin: str, prefix_unit_starts: list[int], limit: int = 64):
    """Programmation dynamique : unités hébraïques × caractères latins.

    Rend le coût minimal et les chemins de coût minimal (au plus `limit`).
    Un trait d'union déjà présent se saute sans coût, devant une consonne.
    """
    lat = latin.lower()
    n = len(lat)
    U = len(units)
    INF = 10**9
    best = [[INF] * (n + 1) for _ in range(U + 1)]
    back: list[list[list]] = [[[] for _ in range(n + 1)] for _ in range(U + 1)]
    best[0][0] = 0

    def relax(u2, p2, cost, frm, step):
        if cost < best[u2][p2]:
            best[u2][p2] = cost
            back[u2][p2] = [(frm, step)]
        elif cost == best[u2][p2]:
            back[u2][p2].append((frm, step))

    for k, us in enumerate(prefix_unit_starts, start=1):
        relax(us, 0, 40 * k, (0, 0), Step("prefskip", u=us, cost=40 * k))

    for u in range(U + 1):
        for p in range(n + 1):
            c = best[u][p]
            if c >= INF:
                continue
            if p < n and lat[p] == "-" and (u == U or units[u].kind != "V"):
                relax(u, p + 1, c, (u, p), Step("skip", pos=p, text=latin[p]))
            if u == U:
                continue
            unit = units[u]
            if unit.kind == "V":
                q = p
                while q < n and q - p < 3 and lat[q] in VOWEL_CHARS:
                    q += 1
                for e in range(p, q + 1):
                    vc = vowel_cost(unit.vtype, lat[p:e])
                    relax(u + 1, e, c + vc, (u, p),
                          Step("unit", u=u, pos=p, text=latin[p:e], cost=vc))
            else:
                for s, cost, tag in unit.cands:
                    if lat.startswith(s, p):
                        relax(u + 1, p + len(s), c + cost, (u, p),
                              Step("unit", u=u, pos=p, text=latin[p:p + len(s)], tag=tag, cost=cost))
    if best[U][n] >= INF:
        return None, []
    paths: list[list[Step]] = []

    def walk(state, acc):
        if len(paths) >= limit:
            return
        if state == (0, 0):
            paths.append(list(reversed(acc)))
            return
        for frm, step in back[state[0]][state[1]]:
            acc.append(step)
            walk(frm, acc)
            acc.pop()

    walk((U, n), [])
    return best[U][n], paths


# ─────────────────────────────────────────────────────────────────────────────
# Les règles, appliquées lettre par lettre sur un chemin
# ─────────────────────────────────────────────────────────────────────────────


@dataclass
class Prefixes:
    """Ce que le témoin dit des préfixes d'un mot."""

    pieces: tuple  # ((code, nb_lettres), …) — code : c d b l k m s i, ou bd ld kd
    main_lems: frozenset = frozenset()
    directional: bool = False
    status: str = "exact"  # exact, approx

    @property
    def stem_start(self) -> int:
        return sum(n for _, n in self.pieces)


# Une déclaration (Source, puce, tableau) doit translittérer son hébreu de près :
# au-delà, ce n'est plus une graphie du même mot, c'est une autre forme.
STRICT = 60

# Le ha- interrogatif (הֲ) prend le trait d'union comme l'article : ha-gam,
# ha-loʾ. Décision du 16 décembre 2026.
HYPHEN_PREFIXES = {"c", "d", "b", "l", "k", "m", "s", "i", "bd", "ld", "kd"}
# Les prépositions composées que le dictionnaire donne comme une entrée
# restent d'un bloc — lifnei, lefanai, lefanaw, mipnei, lemaʿan, liqraʾt,
# leḇad, mittokh, meʿal, et ce qui suit le même modèle (décision du
# coordinateur, 16 décembre 2026). Clé : (préfixe, Strong du radical).
DECLARED_COMPOUNDS = {
    ("l", "6440"), ("m", "6440"),                       # lifnei, mipnei
    ("l", "4616"),                                      # lemaʿan
    ("l", "7125"), ("l", "7122"),                       # liqraʾt
    ("l", "905"),                                       # leḇad
    ("b", "8432"), ("m", "8432"),                       # betokh, mittokh
    ("m", "5921"),                                      # meʿal
    ("m", "854"),                                       # meʾet
    ("m", "5973"),                                      # meʿim
    ("m", "8478"),                                      # mittaḥat
    ("m", "310"),                                       # meʾaḥar(ei)
    ("m", "996"),                                       # mibbein
    ("b", "5668"),                                      # baʿaḇur
    ("l", "5869"),                                      # leʿeinei
    ("k", "834"),                                       # kaʾasher
    ("l", "4100"), ("k", "4100"), ("b", "4100"),        # lammah, kammah, bammeh
    ("ld", "4100"), ("kd", "4100"), ("bd", "4100"),
}
CANDIDATE_COMPOUNDS: set = set()


def is_compound(prefix: str, lems) -> bool:
    """Le numéro se compare nu : OSHB code meʿim `5973 b`, ʿal `5921 a` —
    la lettre d'homographe ne change pas la préposition."""
    return any((prefix, lem.split(" ")[0]) in DECLARED_COMPOUNDS for lem in lems)

CASE_UPPER = {"ḥ": "Ḥ", "ḇ": "Ḇ"}


def _cap(model: str, s: str) -> str:
    """Rend `s` avec la capitale de `model` sur sa première lettre."""
    if model[:1].isupper() and s:
        return s[0].upper() + s[1:]
    return s


@dataclass
class WordResult:
    old: str
    new: str
    hebrew: str
    cost: int | None = None
    rules: set = field(default_factory=set)
    signals: list = field(default_factory=list)  # (raison, détail)
    ok: bool = True
    stem_old: str | None = None
    stem_new: str | None = None
    # Le coût sans ce que la réforme vient précisément corriger (un alef ou un
    # ayin absent, une apostrophe) ni un préfixe non rendu : il mesure si le
    # latin translittère bien CET hébreu.
    strict_cost: int | None = None
    events: list = field(default_factory=list)


def _apply_path(path, units, letters, roles, kinds, prefixes, pointed, pron=False, seg_known=False):
    """Reconstruit la graphie le long d'un chemin, et dit ce qui a changé."""
    rules: set = set()
    signals: list = []
    out: list[str] = []
    stem_start = prefixes.stem_start if prefixes else None
    ends = []
    if prefixes:
        acc = 0
        for code, nlet in prefixes.pieces:
            acc += nlet
            ends.append((acc, code))
    skipped_to = None
    for st in path:
        if st.kind == "prefskip":
            skipped_to = units[st.u].li
    piece_text = collections.defaultdict(str)
    stem_old_parts: list[str] = []
    stem_new_parts: list[str] = []
    events: list[tuple] = []  # (pos d'origine, longueur, pos d'arrivée, longueur, muette ?)
    boundaries = {end for end, _ in ends}
    pending = None
    prev_li = -1
    for st in path:
        if st.kind == "prefskip":
            continue
        if st.kind == "skip":
            pending = st
            continue
        unit = units[st.u]
        li = unit.li
        if pending is not None:
            # Un trait d'union déjà écrit, là où le témoin ne voit aucun préfixe
            # (« mi-mennah » pour מִמֶּנָּה, préposition + suffixe) : il tombe.
            if seg_known and not pron and li not in boundaries and li != prev_li:
                rules.add("prefixe")
            else:
                events.append((pending.pos, len(pending.text), sum(map(len, out)), len(pending.text), False))
                out.append(pending.text)
                if prev_li >= 0 and stem_start is not None and prev_li >= stem_start:
                    stem_old_parts.append(pending.text)
                    stem_new_parts.append(pending.text)
            pending = None
        # Le trait d'union d'un préfixe se pose à la frontière.
        for end, code in ends:
            if prev_li < end <= li and prev_li >= 0:
                if out and out[-1] != "-" and piece_text[end] and not pron:
                    if code in HYPHEN_PREFIXES and _hyphen_allowed(prefixes, end, signals):
                        out.append("-")
                        rules.add("prefixe")
        prev_li = li
        text = st.text
        new = text
        if unit.kind == "C":
            new = _convert_consonant(text, st.tag, letters[li], roles[li], kinds[li], li,
                                     len(letters), pointed, prefixes, rules, signals, pron)
        for end, _ in ends:
            if li < end:
                piece_text[end] += text
                break
        quiescent = unit.kind == "C" and letters[li].base in "אע" and not letters[li].vowels
        events.append((st.pos, len(text), sum(map(len, out)), len(new), quiescent))
        out.append(new)
        if stem_start is not None and li >= stem_start:
            stem_old_parts.append(text)
            stem_new_parts.append(new)
    if pending is not None:
        out.append(pending.text)
    return ("".join(out), rules, signals, skipped_to, "".join(stem_old_parts),
            "".join(stem_new_parts), events)


def _hyphen_allowed(prefixes: Prefixes, end: int, signals: list) -> bool:
    # Seul le dernier préfixe touche le radical : c'est lui que le composé lie.
    if end != prefixes.stem_start:
        return True
    last = prefixes.pieces[-1][0]
    lems = prefixes.main_lems
    if is_compound(last, lems):
        return False
    if any((last, lem) in CANDIDATE_COMPOUNDS for lem in lems):
        signals.append(("prefixe_compose_a_trancher", f"{last}/{'|'.join(sorted(lems))}"))
        return False
    return True


def _convert_consonant(text, tag, L, role, kind, li, n, pointed, prefixes, rules, signals, pron=False):
    b = L.base
    base_tag = tag.split("+")[0]
    doubled = tag.endswith("+dbl")
    if tag in ("nom", "qere") or base_tag == "voyelle":
        return text
    if b == "א" or b == "ע":
        mark = "ʾ" if b == "א" else "ʿ"
        rule = "alef" if b == "א" else "ayin"
        if text == mark:
            return text
        if base_tag in ("vide", "apostrophe", "inversee"):
            rules.add(rule)
            return mark
        return text
    if b == "ח":
        if base_tag in ("ch", "h", "kh"):
            rules.add("het")
            return _cap(text, "ḥ")
        if base_tag == "vide":
            signals.append(("lettre_non_rendue", "het omis"))
        return text
    if b == "ה":
        if base_tag == "vide" and role == "mater_final" and not (prefixes and prefixes.directional):
            # §2.9 : le he final se rend h. Une prononciation l'omet exprès —
            # il ne s'entend pas — et l'outil ne l'y ajoute pas.
            if pointed and not pron:
                rules.add("faute_preexistante")
                return "h"
            if not pron:
                signals.append(("he_final_absent", ""))
        if base_tag == "vide" and role != "mater_final":
            signals.append(("lettre_non_rendue", "he omis"))
        return text
    # Gémination : ce que le dagesh veut dire, et ce que le latin en fait.
    want_double = None  # True / False / None (on ne touche pas)
    if kind == "forte":
        want_double = True
    elif kind == "prefixe":
        want_double = False
    elif kind in ("indecidable", "sans_morphologie"):
        signals.append(("dagesh_indecidable" if kind == "indecidable" else "gemination_sans_morphologie",
                        letter_name(L)))
    elif kind in ("initial", "lene", None) and doubled and pointed:
        # Le latin double ce que l'hébreu ne double pas : on ne touche pas à
        # cette lettre — ni pour la dédoubler, ni pour en changer la graphie.
        signals.append(("double_sans_dagesh_fort", letter_name(L)))
        return text
    if b == "י" and base_tag in ("i", "j"):
        if want_double:
            signals.append(("gemination_non_ecrite", "yod écrit i"))
        return text
    if b == "ו":
        if base_tag == "u":
            signals.append(("lettre_non_conforme", "vav consonne écrit u"))
            return text
        if base_tag == "vide":
            signals.append(("lettre_non_rendue", "vav omis"))
            return text
        if base_tag == "voyelle":
            return text
        single = "w"
        if base_tag == "v":
            rules.add("vav")
        return _with_gemination(text, single, doubled, want_double, rules, letter_name(L))
    if b == "ב":
        if not pointed:
            target = "ḇ" if base_tag in ("v", "ḇ") else "b"
        elif L.dagesh:
            target = "b"
        else:
            target = "ḇ"
        if target != base_tag:
            rules.add("bet")
        return _with_gemination(text, target, doubled, want_double, rules, letter_name(L))
    if base_tag == "vide":
        if not (b == "י" and role in ("glide", "ambig")):
            signals.append(("lettre_non_rendue", f"{letter_name(L)} omis"))
        return text
    # Le kaf et le pe suivent le point, comme le bet (décision du 16 décembre) :
    # avec dagesh k et p, sans dagesh kh et f. Un verset cité garde son état ;
    # une citation hors verset (gras, lien) garde la sienne, par sa déclaration.
    if pointed and ((b == "כ" and base_tag in ("k", "kh")) or (b == "פ" and base_tag in ("p", "f", "ph"))):
        target = ("k" if L.dagesh else "kh") if b == "כ" else ("p" if L.dagesh else "f")
        if base_tag != target:
            rules.add("kaf_pe")
        return _with_gemination(text, target, doubled, want_double, rules, letter_name(L))
    if b == "ק" and base_tag in ("k", "c"):
        signals.append(("lettre_non_conforme", "qof écrit k"))
    if base_tag in ("ph", "th", "tz", "ch", "c", "j", "h"):
        if want_double is True and not doubled:
            signals.append(("gemination_non_ecrite", f"{letter_name(L)} écrit {base_tag}"))
        return text
    return _with_gemination(text, base_tag, doubled, want_double, rules, letter_name(L))


def _with_gemination(text, single, is_doubled, want_double, rules, name):
    """Écrit `single` simple ou doublé selon le dagesh, en gardant la capitale."""
    if want_double is True:
        new = doubled(single)
        if not is_doubled:
            rules.add("gemination")
    elif want_double is False:
        new = single
        if is_doubled:
            rules.add("gemination_prefixe")
    else:
        new = doubled(single) if is_doubled else single
    if new == text.lower():
        return text
    return _cap(text, new)


def convert_word(latin: str, hebrew: str, prefixes: Prefixes | None = None,
                 witness_known: bool = True, threshold: int | None = None,
                 pron: bool = False) -> WordResult:
    """Confronte un mot latin à son mot hébreu pointé, et rend la graphie réformée."""
    res = WordResult(old=latin, new=latin, hebrew=hebrew)
    letters = parse_hebrew_word(hebrew)
    if not letters:
        res.ok = False
        res.signals.append(("alignement_impossible", "pas de lettre hébraïque"))
        return res
    if prefixes and prefixes.stem_start >= len(letters):
        prefixes = None
    pointed = is_pointed(letters)
    stem_start = prefixes.stem_start if prefixes else None
    if prefixes is None and witness_known:
        stem_start = 0
    # Dans un composé lexicalisé (mittokh, mibbein), il n'y a plus de frontière
    # entre la préposition et le radical : le redoublement appartient au mot.
    dag_start = stem_start
    if prefixes and prefixes.pieces:
        last = prefixes.pieces[-1][0]
        if is_compound(last, prefixes.main_lems):
            dag_start = stem_start - prefixes.pieces[-1][1]
    units, roles, kinds = build_units(letters, dag_start if (prefixes or witness_known) else None)
    prefix_unit_starts = []
    if prefixes:
        acc = 0
        for _, nlet in prefixes.pieces:
            acc += nlet
            for k, un in enumerate(units):
                if un.li >= acc:
                    prefix_unit_starts.append(k)
                    break
    cost, paths = align(units, latin, prefix_unit_starts)
    if cost is None:
        res.ok = False
        res.signals.append(("alignement_impossible", ""))
        return res
    res.cost = cost
    if threshold is not None:
        limit = threshold
    elif pointed:
        limit = 100 + 10 * len(letters) + 40 * len(prefix_unit_starts)
    else:
        limit = 60 + 30 * len(letters)
    if cost > limit:
        res.ok = False
        res.signals.append(("alignement_douteux", f"coût {cost} > {limit}"))
        return res
    outcomes = {}
    for path in paths:
        out, rules, signals, skipped, so, sn, ev = _apply_path(
            path, units, letters, roles, kinds, prefixes, pointed, pron,
            seg_known=prefixes is not None or witness_known)
        outcomes.setdefault(out, (rules, signals, skipped, so, sn, ev))
    if len(outcomes) > 1:
        res.ok = False
        res.signals.append(("alignement_ambigu", " | ".join(sorted(outcomes))))
        return res
    (out, (rules, signals, skipped, so, sn, ev)), = outcomes.items()
    res.events = ev
    res.strict_cost = min(
        sum(st.cost for st in path
            if not (st.kind == "prefskip" or st.tag in ("vide", "apostrophe")
                    and units[st.u].kind == "C" and letters[units[st.u].li].base in "אע"))
        for path in paths)
    res.new = out
    res.rules = rules
    res.signals.extend(signals)
    if skipped is not None:
        res.signals.append(("prefixe_non_translittere", ""))
    elif prefixes:
        res.stem_old, res.stem_new = so, sn
    if not pointed:
        res.signals.append(("hebreu_non_vocalise", ""))
    if prefixes is None and not witness_known and letters[0].base in PREFIX_LETTERS and len(letters) > 2:
        res.signals.append(("segmentation_inconnue", "absent du témoin : aucun trait d'union posé"))
    if prefixes and prefixes.pieces and prefixes.status.startswith("approx"):
        res.signals.append(("segmentation_approchee", "témoin trouvé sans les voyelles"))
    if prefixes and prefixes.pieces and prefixes.status.endswith("_majoritaire"):
        res.signals.append(("segmentation_majoritaire", "coupe du témoin à 85-95 %"))
    if prefixes and prefixes.status == "latin":
        res.signals.append(("segmentation_par_le_latin", "absent du témoin : coupe lue dans le trait d'union déjà écrit"))
    return res


# ─────────────────────────────────────────────────────────────────────────────
# Le témoin : où finit un préfixe
# ─────────────────────────────────────────────────────────────────────────────


LATIN_PREFIXES = {
    "ha": ("d", "ה"), "we": ("c", "ו"), "wa": ("c", "ו"), "u": ("c", "ו"),
    "ve": ("c", "ו"), "va": ("c", "ו"), "be": ("b", "ב"), "ba": ("bd", "ב"),
    "bi": ("b", "ב"), "le": ("l", "ל"), "la": ("ld", "ל"), "li": ("l", "ל"),
    "ke": ("k", "כ"), "ka": ("kd", "כ"), "mi": ("m", "מ"), "me": ("m", "מ"),
    "she": ("s", "ש"),
}


def latin_declared_prefix(latin: str, hebrew: str) -> Prefixes | None:
    """Un mot absent du témoin dont le latin écrit déjà `ha-`, `we-`… : la coupe
    est déclarée par le vault, et elle se vérifie sur la lettre hébraïque."""
    letters = parse_hebrew_word(hebrew)
    pieces = []
    rest = latin
    k = 0
    while "-" in rest:
        head, tail = rest.split("-", 1)
        info = LATIN_PREFIXES.get(head.lower())
        if not info or k >= len(letters) - 1 or letters[k].base != info[1]:
            break
        pieces.append((info[0], 1))
        k += 1
        rest = tail
    if not pieces:
        return None
    return Prefixes(pieces=tuple(pieces), status="latin")


class Witness:
    PREFIX_CODES = {"c", "d", "b", "l", "k", "m", "s", "i"}

    def __init__(self, root: Path | None):
        self.exact: dict = collections.defaultdict(collections.Counter)
        self.skel: dict = collections.defaultdict(collections.Counter)
        self.by_lem: dict = collections.defaultdict(collections.Counter)
        self.verses: dict = {}
        self.first_ref: dict = {}
        self.verse_lems: dict = {}
        self.by_skeleton: dict = collections.defaultdict(set)
        self.loaded = False
        if root is None:
            return
        for f in sorted(glob.glob(str(root / "*.jsonl"))):
            with open(f, encoding="utf-8") as fh:
                for line in fh:
                    d = json.loads(line)
                    self.verses[d["ref"]] = [strip_hebrew(w.get("t", "")) for w in d.get("w", [])]
                    self.verse_lems[d["ref"]] = [
                        (self.structure(w.get("t", ""), w.get("oshb") or {}) or ((), "", False))[1]
                        for w in d.get("w", [])]
                    for w in d.get("w", []):
                        o = w.get("oshb") or {}
                        struct = self.structure(w.get("t", ""), o)
                        if struct is None:
                            continue
                        self.exact[hebrew_key(w["t"])][struct] += 1
                        self.skel[skeleton_key(w["t"])][struct] += 1
                        self.by_lem[struct[1]][hebrew_key(w["t"])] += 1
                        hk = hebrew_key(w["t"])
                        self.first_ref.setdefault(hk, d["ref"])
                        cons = "".join(FINALS.get(c, c) for c in hk if HEBREW_LETTER.match(c))
                        self.by_skeleton[cons].add(hk)
        self.loaded = True

    @classmethod
    def structure(cls, t: str, o: dict):
        lem = o.get("lem", "")
        morph = o.get("morph", "")
        if not lem or not morph:
            return None
        lems = lem.split("/")
        mparts = morph[1:].split("/")
        segs = (o.get("seg") or t).split("/")
        pieces = []
        for i, lp in enumerate(lems[:-1]):
            if lp not in cls.PREFIX_CODES or i >= len(segs):
                break
            code = lp
            if i < len(mparts) and mparts[i] == "Rd":
                code = lp + "d"
            nlet = len(HEBREW_LETTER.findall(segs[i]))
            pieces.append((code, nlet))
        main = lems[len(pieces)] if len(pieces) < len(lems) else ""
        directional = "Sd" in mparts
        return (tuple(pieces), main, directional)

    def lookup(self, word: str) -> tuple[str, Prefixes | None]:
        """« exact », « approx », « ambigu » ou « absent »."""
        for status, table, key in (("exact", self.exact, hebrew_key(word)),
                                    ("approx", self.skel, skeleton_key(word))):
            c = table.get(key)
            if not c:
                continue
            by_pieces = collections.defaultdict(set)
            directional = collections.defaultdict(set)
            for (pieces, main, d) in c:
                by_pieces[pieces].add(main)
                directional[pieces].add(d)
            if len(by_pieces) > 1:
                # Une coupe très majoritaire n'est pas une devinette : les
                # coupes rares sont des homographes ou des bruits d'OSHB
                # (כָּל : 2583 sans préfixe, 23 avec k/).
                weights = collections.Counter()
                for (pieces, _, _), n in c.items():
                    weights[pieces] += n
                (top, ntop), = weights.most_common(1)
                total = sum(weights.values())
                if ntop < 3 or ntop / total < 0.85:
                    return "ambigu", None
                by_pieces = {top: by_pieces[top]}
                if ntop / total < 0.95:
                    status = status + "_majoritaire"
            (pieces, mains), = by_pieces.items()
            dset = directional[pieces]
            return status, Prefixes(pieces=pieces, main_lems=frozenset(mains),
                                    directional=dset == {True}, status=status)
        return "absent", None


# ─────────────────────────────────────────────────────────────────────────────
# Les fautes antérieures à la réforme — une correction par cas, avec sa raison
# ─────────────────────────────────────────────────────────────────────────────

# Les résolutions d'un hébraïste — fautes antérieures, hébreu cité corrigé sur
# le témoin, formes retrouvées par leur verset — vivent dans
# `scripts/corrections-expertes.json`, une entrée par cas, chacune avec sa
# preuve. L'outil les lit et les confronte encore à l'hébreu.
CORRECTIONS = Path(__file__).resolve().parent / "corrections-expertes.json"

# Ce qui n'est qu'un constat, non une décision à prendre : compté, pas signalé.
INFO_REASONS = {"hebreu_non_vocalise", "segmentation_par_le_latin", "segmentation_majoritaire",
                "segmentation_approchee", "italique_mot_francais"}


# ─────────────────────────────────────────────────────────────────────────────
# Le niveau 3 entier : plusieurs mots, maqqef, préfixes déjà coupés
# ─────────────────────────────────────────────────────────────────────────────

LATIN_WORD_CHARS = re.compile(r"[\wʾʿ'\u2019ʼ]", re.UNICODE)


LATIN_WORD = re.compile(r"[^\W_]+(?:[\u02BE\u02BF'\u2019\u02BC]+[^\W_]*)*|[\u02BE\u02BF]+[^\W_]*")


def split_latin(s: str):
    """Les morceaux latins (positions), et ce qui sépare deux morceaux voisins."""
    pieces = [(m.start(), m.end()) for m in LATIN_WORD.finditer(s)]
    between = [s[pieces[k][1]:pieces[k + 1][0]] for k in range(len(pieces) - 1)]
    return pieces, between


HEBREW_WORD = re.compile(r"[\u0591-\u05BD\u05BF-\u05C7א-ת\u034F\u200C\u200D]+")


def split_hebrew(h: str):
    """Les mots hébreux, et le lien qui unit chacun au suivant : ' ' ou maqqef."""
    words: list[str] = []
    links: list[str] = []
    pos = 0
    for m in HEBREW_WORD.finditer(h):
        if not HEBREW_LETTER.search(m.group(0)):
            continue
        gap = h[pos:m.start()]
        if words:
            links.append("maqqef" if (MAQAF in gap or "-" in gap) else " ")
        words.append(m.group(0))
        pos = m.end()
    return words, links


def clean_hebrew_field(h: str):
    """Coupe le champ hébreu avant un renvoi, une glose grecque ou une virgule."""
    h = h.split("|")[0]
    h = re.split(r"[,;]", h)[0]
    return h.strip()


@dataclass
class PhraseResult:
    old: str
    new: str
    hebrew: str
    words: list = field(default_factory=list)  # WordResult
    rules: set = field(default_factory=set)
    signals: list = field(default_factory=list)
    ok: bool = True


LATIN_TO_HEBREW = [
    ("shsh", "ש"), ("sh", "ש"), ("tts", "צ"), ("ts", "צ"), ("tz", "צ"), ("kh", "כ"),
    ("ch", "ח"), ("ph", "פ"), ("th", "ת"), ("ḥ", "ח"), ("ḇ", "ב"), ("b", "ב"), ("v", "בו"),
    ("w", "ו"), ("ʾ", "א"), ("ʿ", "ע"), ("'", "אע"), ("\u2019", "אע"), ("q", "ק"),
    ("k", "כק"), ("ṭ", "ט"), ("t", "תט"), ("ṣ", "צ"), ("s", "סש"), ("ś", "ש"), ("z", "ז"),
    ("f", "פ"), ("p", "פ"), ("g", "ג"), ("d", "ד"), ("l", "ל"), ("m", "מ"), ("n", "נ"),
    ("r", "ר"), ("y", "י"), ("h", "הח"), ("j", "י"),
]


def latin_skeleton_regex(form: str) -> re.Pattern | None:
    """Le squelette consonantique qu'une forme latine promet, en lettres hébraïques.

    Les lettres que le latin peut taire — alef, ayin, he, et les lettres-support
    vav et yod — sont permises partout. Une consonne doublée n'en fait qu'une.
    """
    low = form.lower().replace("-", "")
    opt = "[אעהוי]*"
    parts = [opt]
    i = 0
    prev = None
    while i < len(low):
        ch = low[i]
        if ch in VOWEL_CHARS:
            i += 1
            prev = None
            continue
        for lat, heb in LATIN_TO_HEBREW:
            if low.startswith(lat, i):
                cls = "[" + heb + "]"
                if lat in ("shsh", "tts") or (prev == lat and len(lat) == 1):
                    if lat in ("shsh", "tts"):
                        parts.append(cls + opt)
                else:
                    parts.append(cls + opt)
                prev = lat
                i += len(lat)
                break
        else:
            return None
    return re.compile("^" + "".join(parts) + "$")


class Converter:
    def __init__(self, witness: Witness):
        self.witness = witness
        self._cache: dict = {}
        self._strong_cache: dict = {}
        self.expert_seg: dict = {}

    def by_strong(self, form: str, strongs: frozenset):
        """La forme, cherchée dans le témoin par son Strong et son squelette.

        Rend (nouvelle forme, règles, hébreux retenus) ou (None, raison, détail).
        Tous les pointages qui conviennent doivent donner la même graphie.
        """
        key = (form, strongs)
        if key in self._strong_cache:
            return self._strong_cache[key]
        rx = latin_skeleton_regex(form)
        result = (None, "strong_sans_candidat", "")
        if rx is not None and self.witness.loaded:
            outs: dict = {}
            cands = []
            for lem in strongs:
                for heb in self.witness.by_lem.get(lem, {}):
                    cons = "".join(FINALS.get(c, c) for c in heb if HEBREW_LETTER.match(c))
                    if rx.match(cons):
                        cands.append(heb)
            # Une forme sans hébreu est une citation (décision 3) : un bet, un kaf
            # ou un pe en tête y porte son dagesh doux. Le témoin écrit aussi
            # בֵית après une voyelle — c'est l'état d'un verset, non celui du mot.
            def first_marks(h):
                """Les points de la première lettre."""
                marks = []
                for c in h[1:]:
                    if c in HEBREW_LETTERS:
                        break
                    marks.append(c)
                return "".join(marks)

            for letter in "בכפ":
                with_dagesh = [h for h in cands if h[:1] == letter and DAGESH in first_marks(h)]
                if with_dagesh:
                    cands = [h for h in cands if h[:1] != letter or h in with_dagesh]
            for heb in cands:
                wr = self.word(form, heb)
                # le latin doit rendre le mot entier : un préfixe hébreu qu'il ne
                # rend pas (וּבֵית pour « beit ») désigne un autre mot du témoin
                if any(x[0] == "prefixe_non_translittere" for x in wr.signals):
                    continue
                if wr.ok and (wr.strict_cost or 0) <= STRICT:
                    outs.setdefault(wr.new, []).append((heb, wr))
            if len(outs) == 1:
                (new, lst), = outs.items()
                rules = set().union(*(w.rules for _, w in lst))
                result = (new, rules, " · ".join(sorted({h for h, _ in lst})))
            elif len(outs) > 1:
                result = (None, "strong_ambigu", " | ".join(sorted(outs)))
        self._strong_cache[key] = result
        return result

    def word(self, latin: str, hebrew: str, lemma: bool = False, pron: bool = False) -> WordResult:
        """`lemma` : l'hébreu est une forme de dictionnaire (Source d'une fiche,
        tableau du §3, puce du §2.5) — elle ne porte pas de préfixe, sauf si
        le témoin l'atteste avec un article."""
        key = (latin, hebrew, lemma, pron)
        if key in self._cache:
            return self._cache[key]
        status, pref = self.witness.lookup(hebrew) if self.witness.loaded else ("absent", None)
        seg = self.expert_seg.get(hebrew_key(hebrew))
        if seg is not None:
            status, pref = "expert", Prefixes(pieces=seg, status="expert")
        known = status not in ("ambigu", "absent")
        if status == "absent":
            pref = latin_declared_prefix(latin, hebrew)
            known = pref is not None or lemma
        if status == "ambigu":
            r = convert_word(latin, hebrew, None, witness_known=False, pron=pron)
            r.signals.append(("segmentation_ambigue", "le témoin coupe ce mot de deux façons"))
        else:
            r = convert_word(latin, hebrew, pref, witness_known=known, pron=pron)
        self._cache[key] = r
        return r

    def phrase(self, latin: str, hebrew_field: str, lemma: bool = False) -> PhraseResult:
        hebrew = clean_hebrew_field(hebrew_field)
        res = PhraseResult(old=latin, new=latin, hebrew=hebrew)
        if re.search(r"[A-Za-z]", hebrew):
            res.ok = False
            res.signals.append(("hebreu_mele", hebrew))
            return res
        hwords, hlinks = split_hebrew(hebrew)
        pieces, between = split_latin(latin)
        if not hwords or not pieces:
            res.ok = False
            res.signals.append(("alignement_impossible", "champ vide"))
            return res
        P, H = len(pieces), len(hwords)
        INF = 10**9
        f = [[INF] * (H + 1) for _ in range(P + 1)]
        bk: list[list[list]] = [[[] for _ in range(H + 1)] for _ in range(P + 1)]
        f[0][0] = 0
        memo = {}
        for i in range(P):
            for j in range(H):
                if f[i][j] >= INF:
                    continue
                for k in range(1, 4):
                    if i + k > P:
                        break
                    if k > 1 and between[i + k - 2].strip() != "-":
                        break
                    seg = latin[pieces[i][0]:pieces[i + k - 1][1]]
                    key = (seg, j)
                    if key not in memo:
                        memo[key] = self.word(seg, hwords[j], lemma)
                    wr = memo[key]
                    c = (wr.cost if wr.cost is not None else 5000) + (0 if wr.ok else 2000)
                    tot = f[i][j] + c
                    if tot < f[i + k][j + 1]:
                        f[i + k][j + 1] = tot
                        bk[i + k][j + 1] = [(i, j, k)]
                    elif tot == f[i + k][j + 1]:
                        bk[i + k][j + 1].append((i, j, k))
        if f[P][H] >= INF:
            res.ok = False
            res.signals.append(("nombre_de_mots", f"{P} morceaux latins pour {H} mots hébreux"))
            return res
        groupings = []

        def walk(i, j, acc):
            if len(groupings) > 8:
                return
            if (i, j) == (0, 0):
                groupings.append(list(reversed(acc)))
                return
            for (pi, pj, k) in bk[i][j]:
                acc.append((pi, k, pj))
                walk(pi, pj, acc)
                acc.pop()

        walk(P, H, [])
        outputs = {}
        for g in groupings:
            out, words, rules, signals, ok = self._rebuild(latin, pieces, between, hwords, hlinks, g, memo)
            outputs.setdefault(out, (words, rules, signals, ok))
        if len(outputs) > 1:
            res.ok = False
            res.signals.append(("alignement_ambigu", " | ".join(sorted(outputs))))
            return res
        (out, (words, rules, signals, ok)), = outputs.items()
        res.new, res.words, res.rules, res.signals, res.ok = out, words, rules, signals, ok
        return res

    def _rebuild(self, latin, pieces, between, hwords, hlinks, grouping, memo):
        words = []
        rules: set = set()
        signals: list = []
        ok = True
        out = []
        cursor = 0
        for idx, (i, k, j) in enumerate(grouping):
            start, end = pieces[i][0], pieces[i + k - 1][1]
            seg = latin[start:end]
            wr = memo[(seg, j)]
            words.append(wr)
            if idx > 0:
                sep = latin[cursor:start]
                if j > 0 and j - 1 < len(hlinks) and hlinks[j - 1] == "maqqef" and sep == " ":
                    sep = "-"
                    rules.add("maqqef")
                out.append(sep)
            else:
                out.append(latin[cursor:start])
            if wr.ok:
                new = wr.new
                if idx > 0 and "prefixe" in wr.rules and wr.stem_new and seg[:1].isupper():
                    # « Shir ha-Shirim », non « Shir Ha-shirim » : le préfixe ne
                    # prend la capitale que s'il ouvre le titre.
                    head = new[:len(new) - len(wr.stem_new)]
                    new = head.lower() + _transfer_case("X", wr.stem_new)
                out.append(new)
                rules |= wr.rules
            else:
                out.append(seg)
                ok = False
            signals.extend((s, d, seg, wr.hebrew) for s, d in wr.signals)
            cursor = end
        out.append(latin[cursor:])
        return "".join(out), words, rules, signals, ok


# ─────────────────────────────────────────────────────────────────────────────
# La clé de jointure de l'app — `slugify` d'`inline.rs`, à l'identique
# ─────────────────────────────────────────────────────────────────────────────

SAVANTES = "ḥḤṭṬṣṢḳḲšŠśŚḇḆ"


def slugify(value: str) -> str:
    protect = {c: chr(0xF8F0 + i) for i, c in enumerate(SAVANTES)}
    restore = {v: k for k, v in protect.items()}
    s = "".join(protect.get(c, c) for c in value)
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if not unicodedata.category(c).startswith("M"))
    s = "".join(restore.get(c, c) for c in s).lower()
    out = []
    pending = False
    for c in s:
        if c in ("'", "\u2019", "\u02BC"):
            continue
        if c in ("ʾ", "ʿ") or c in SAVANTES.lower() or (c.isascii() and c.isalnum()):
            if pending and out:
                out.append("-")
            pending = False
            out.append(c)
        else:
            pending = True
    return "".join(out)


# ─────────────────────────────────────────────────────────────────────────────
# Le corpus : où sont les formes, et lesquelles on a le droit de toucher
# ─────────────────────────────────────────────────────────────────────────────

TRANSLIT = re.compile(r"\(\*([^*\n]+?)\*\s*/\s*([^)\n]+?)\)")
MD_LINK = re.compile(r"\[([^\]\n]*)\]\(([^)\n]*)\)")
TERM_FORBIDDEN = re.compile(r"[.;!?]\s|\n")


@dataclass
class Span:
    kind: str  # niveau3, gras, lien_cible, lien_libelle, italique
    start: int
    end: int
    extra: str = ""  # l'hébreu d'un niveau 3
    extra_start: int = 0


def _find_gloss_end(s: str, i: int) -> int | None:
    depth = 0
    while i < len(s) - 1:
        if s[i] == "[":
            depth += 1
        elif s[i] == "]":
            if depth == 0 and s[i + 1] == "*":
                return i
            depth = max(0, depth - 1)
        i += 1
    return None


def _find_em_end(s: str, i: int) -> int | None:
    while i < len(s):
        if s[i] == "*":
            if i + 1 < len(s) and s[i + 1] == "*":
                j = s.find("**", i + 2)
                if j < 0:
                    return None
                i = j + 2
                continue
            return i
        i += 1
    return None


def scan_inline(s: str, offset: int = 0) -> list[Span]:
    out: list[Span] = []
    i = 0
    n = len(s)
    while i < n:
        c = s[i]
        if s.startswith("*[", i):
            end = _find_gloss_end(s, i + 2)
            if end is not None:
                out += scan_inline(s[i + 2:end], offset + i + 2)
                i = end + 2
                continue
        if c == "(":
            if s.startswith("((", i):
                j = s.find("))", i + 2)
                if j > 0:
                    i = j + 2
                    continue
            m = TRANSLIT.match(s, i)
            if m and HEBREW_LETTER.search(m.group(2)):
                lat = m.group(1)
                ls = m.start(1)
                # la translittération sans ses espaces de bord
                lead = len(lat) - len(lat.lstrip())
                out.append(Span("niveau3", offset + ls + lead, offset + ls + len(lat.rstrip()), m.group(2),
                                 offset + m.start(2)))
                i = m.end()
                continue
        if s.startswith("**", i) and not s.startswith("***", i):
            j = s.find("**", i + 2)
            if j > i + 2:
                v = s[i + 2:j]
                if len(v) <= 48 and not TERM_FORBIDDEN.search(v) and v.strip() == v:
                    out.append(Span("gras", offset + i + 2, offset + j))
                    i = j + 2
                    continue
            i += 2
            continue
        if s.startswith("==", i):
            j = s.find("==", i + 2)
            if j > i + 2:
                out += scan_inline(s[i + 2:j], offset + i + 2)
                i = j + 2
                continue
            i += 2
            continue
        if s.startswith("[[", i):
            j = s.find("]]", i + 2)
            if j > i + 2:
                inner = s[i + 2:j]
                if "|" in inner:
                    t, l = inner.split("|", 1)
                    out.append(Span("lien_cible", offset + i + 2, offset + i + 2 + len(t)))
                    ls = i + 2 + len(t) + 1
                    out.append(Span("lien_libelle", offset + ls, offset + j))
                else:
                    out.append(Span("lien_cible", offset + i + 2, offset + j, "seul"))
                i = j + 2
                continue
        if c == "[":
            m = MD_LINK.match(s, i)
            if m:
                out += scan_inline(m.group(1), offset + i + 1)
                i = m.end()
                continue
        if c == "*" and not s.startswith("**", i) and i + 1 < n and s[i + 1] not in " [*":
            j = _find_em_end(s, i + 1)
            if j is not None and j > i + 1:
                inner = s[i + 1:j]
                if re.search(r"[*\[\]()=`]", inner):
                    out += scan_inline(inner, offset + i + 1)
                elif inner.strip() == inner:
                    out.append(Span("italique", offset + i + 1, offset + j))
                i = j + 1
                continue
        i += 1
    return out


def scope_files(vault: Path) -> list[Path]:
    files = []
    for top in LOCKED + DRAFTS:
        files += sorted((vault / top).rglob("*.md"))
    files += sorted((vault / "lexique").glob("*.md"))
    return files


def claude_regions(lines: list[str]) -> dict:
    """Les lignes de `CLAUDE.md` qui sont des déclarations, et de quel genre."""
    regions = {}
    sec = None
    in_puce = False
    for i, line in enumerate(lines):
        if line.startswith("#"):
            in_puce = False
            if line.startswith("### 2.5 Marquage"):
                sec = "2.5"
            elif line.startswith("### 2.6 "):
                sec = "2.6"
            elif line.startswith("### 3.1") or line.startswith("### 3.2") or line.startswith("### 3.3"):
                sec = "3"
            elif line.startswith("### ") or line.startswith("## "):
                sec = None
            continue
        if sec == "2.5":
            if line.startswith("- "):
                in_puce = True
                regions[i] = "puce"
            elif in_puce and line.startswith("  "):
                regions[i] = "puce"
            elif in_puce and not line.strip():
                regions[i] = None
            else:
                in_puce = False
        elif sec in ("2.6", "3") and line.startswith("|") and HEBREW_LETTER.search(line):
            regions[i] = "tableau_" + sec
    return {k: v for k, v in regions.items() if v}


def split_cells(line: str) -> list[tuple[int, int]]:
    """Les cellules d'une ligne de tableau, en positions."""
    bars = [m.start() for m in re.finditer(r"(?<!\\)\|", line)]
    cells = []
    for a, b in zip(bars, bars[1:]):
        cells.append((a + 1, b))
    return cells


FRENCH_STOP = set(
    """a à au aux avec ce ces dans de des du elle elles en est et eux il ils je la le les leur
    lui ma mais me mes moi mon ne ni nous on ou où par pas pour qu que qui sa se ses si son sur
    ta te tes toi ton tu un une vos votre vous y ô oh ah non oui car donc or plus moins bien
    tout tous toute toutes même chose fait dit voir""".split()
)
BOOK_NAME_RULE = "livre"


# ─────────────────────────────────────────────────────────────────────────────
# L'essai
# ─────────────────────────────────────────────────────────────────────────────


class Table:
    """Ancienne forme → nouvelle, chaque issue avec sa provenance."""

    def __init__(self):
        self.entries: dict = collections.defaultdict(lambda: collections.defaultdict(list))
        self.rules: dict = collections.defaultdict(set)
        self.refused: dict = collections.defaultdict(set)
        self.lower: dict = {}
        self.books: set = set()
        self.hebrew: dict = {}

    def add(self, old: str, new: str, prov: str, rules=(), decl: bool = False, hebrew: str = ""):
        """`decl` : la forme vient d'une déclaration (Source, §2.5, §3, §2.6).

        Une déclaration l'emporte sur un niveau 3 : un verset cité porte l'état
        de la lettre dans SON contexte (un ב sans dagesh après une voyelle),
        la déclaration porte le mot.
        """
        old = unicodedata.normalize("NFC", old)
        new = unicodedata.normalize("NFC", new)
        self.entries[old][new].append(("decl:" if decl else "n3:") + prov)
        self.rules[(old, new)] |= set(rules)
        if hebrew and (old, new) not in self.hebrew:
            self.hebrew[(old, new)] = hebrew

    def refuse(self, old: str, reason: str):
        self.refused[unicodedata.normalize("NFC", old)].add(reason)

    def _issues(self, old: str) -> dict:
        news = self.entries[old]
        decl = {n: p for n, p in news.items() if any(x.startswith("decl:") for x in p)}
        return decl or dict(news)

    def finalize(self):
        idx = collections.defaultdict(lambda: collections.defaultdict(set))
        self.lower_hebrew = {}
        for old in list(self.entries):
            for new in self._issues(old):
                idx[old.lower()][new.lower()] |= self.rules[(old, new)]
                if (old, new) in self.hebrew:
                    self.lower_hebrew.setdefault((old.lower(), new.lower()), self.hebrew[(old, new)])
        self.lower = idx

    def hebrew_for(self, form: str, new: str) -> str:
        """L'hébreu qui justifie une conversion de la table (pour le rapport)."""
        if (form, new) in self.hebrew:
            return self.hebrew[(form, new)]
        h = self.lower_hebrew.get((form.lower(), new.lower()))
        if h:
            return h
        for sep in (" ", "-"):
            if sep in form:
                parts = []
                for piece in form.split(sep):
                    r, _, why = self.resolve(piece)
                    if not why:
                        h2 = self.hebrew_for(piece, r) if (piece, r) != (form, new) else ""
                        if h2:
                            parts.append(h2)
                return " + ".join(parts)
        return ""

    def resolve(self, form: str):
        """(nouvelle forme, règles, raison) — raison vaut None si résolue."""
        form = unicodedata.normalize("NFC", form)
        if form in self.entries:
            news = self._issues(form)
            if len(news) == 1:
                (new,) = news
                return new, self.rules[(form, new)], None
            return None, set(), "forme_en_conflit"
        upp = sum(1 for c in form if c.isupper())
        if upp <= 1:
            low = form.lower()
            news = self.lower.get(low)
            if news:
                if len(news) == 1:
                    ((new, rules),) = news.items()
                    return _transfer_case(form, new), set(rules), None
                return None, set(), "forme_en_conflit"
        if form in self.refused:
            return None, set(), "forme_refusee_au_niveau_3"
        for sep in (" ", "-"):
            if sep in form:
                return self._compose(form, sep)
        return None, set(), "forme_inconnue"

    def _compose(self, form: str, sep: str):
        """Une forme composée dont chaque morceau est connu.

        Un morceau qui commence par un bet ne se compose pas : derrière une
        voyelle, l'hébreu l'écrit sans dagesh (ḇ), et la table ne connaît que
        la forme du dictionnaire (b). La composition rendrait la mauvaise lettre.
        """
        parts = form.split(sep)
        outs, rules = [], set()
        for k, p in enumerate(parts):
            if p == "YHWH":
                outs.append(p)
                continue
            if sep == "-" and k < len(parts) - 1 and p.lower() in LATIN_PREFIXES:
                # « u-va-YHWH » : וּבַיהוָה porte un bet, pas un vav. Un morceau
                # de forme préfixée ne se convertit pas sans l'hébreu du tout.
                return None, set(), "forme_prefixee_sans_hebreu"
            r, rr, why = self.resolve(p)
            if why:
                return None, set(), why
            if k > 0 and r[:1].lower() in ("b", "ḇ"):
                return None, set(), "composition_sur_un_bet"
            outs.append(r)
            rules |= rr
        return sep.join(outs), rules, None


def _transfer_case(model: str, new: str) -> str:
    """La casse du modèle, reportée morceau par morceau quand les morceaux se
    correspondent (« ha-Elohim » garde sa capitale sur Elohim), sinon sur la
    première lettre. La passe ne change aucune majuscule d'un intraduisible."""
    mp = re.split(r"([ -])", model)
    np_ = re.split(r"([ -])", new)
    if len(mp) == len(np_) > 1:
        return "".join(_transfer_case_one(a, b) if k % 2 == 0 else b
                       for k, (a, b) in enumerate(zip(mp, np_)))
    return _transfer_case_one(model, new)


def _transfer_case_one(model: str, new: str) -> str:
    def first_cased(s):
        for k, ch in enumerate(s):
            if ch.isalpha() and ch.lower() != ch.upper():
                return k
        return None

    a, b = first_cased(model), first_cased(new)
    if a is None or b is None:
        return new
    if model[a].isupper():
        return new[:b] + new[b].upper() + new[b + 1:]
    return new[:b] + new[b].lower() + new[b + 1:]


class Essai:
    def __init__(self, vault: Path, witness: Witness, corrections: Path | None = None,
                 skip_auto: bool = False):
        self.vault = vault
        self.skip_auto = skip_auto
        self.conv = Converter(witness)
        self.table = Table()
        self.mods: list[dict] = []
        self.signals: list[dict] = []
        self.renames: list[dict] = []
        self.collisions: list[dict] = []
        self.random = random.Random(16)
        self.infos: collections.Counter = collections.Counter()
        self.resolved: list[dict] = []
        self.load_corrections(corrections or CORRECTIONS)
        self.fiche_strongs: dict = {}
        self.slug_strongs: dict = collections.defaultdict(set)
        self.puce_heads: list = []

    # ── utilitaires ──────────────────────────────────────────────────────────

    def rel(self, p: Path) -> str:
        return str(p.relative_to(self.vault))

    def load_corrections(self, path: Path):
        data = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
        self.expert_n3 = {}
        for e in data.get("niveau3", []):
            self.expert_n3[(e["fichier"], e["avant"], hebrew_key(e["hebreu"]))] = e
        self.expert_formes = {}
        for e in data.get("formes", []):
            # préparer repart de l'état réel : les résolutions automatiques
            # d'une passe précédente ne masquent pas ce qu'elle doit retrouver
            if getattr(self, "skip_auto", False) and e.get("origine") in AUTO_ORIGINS:
                continue
            self.expert_formes[(e.get("fichier", "*"), e["forme"])] = e
        self.expert_fiches = {e["ancienne"]: e for e in data.get("fiches", [])}
        self.expert_claude = data.get("claude", [])
        self.expert_links = {e["cible"]: e for e in data.get("liens", [])}
        self.expert_lines = data.get("lignes", [])
        self.expert_puces = data.get("puces", [])
        self.expert_prons = data.get("prononciations_laissees", [])
        self.conv.expert_seg = {hebrew_key(e["hebreu"]): tuple(tuple(x) for x in e["prefixes"])
                                for e in data.get("segmentations", [])}

    def signal(self, raison, fichier, ligne, forme, detail="", hebreu=""):
        if raison in INFO_REASONS:
            self.infos[raison] += 1
            return
        if raison == "prefixe_non_translittere":
            # « la forme nue quand on nomme un peuple » (§2.9), et la forme nue
            # d'un mot cité hors de sa préposition : la convention, non un défaut
            self.infos["forme_nue_sans_prefixe"] += 1
            return
        self.signals.append({"raison": raison, "fichier": fichier, "ligne": ligne,
                             "forme": forme, "detail": detail, "hebreu": hebreu})

    def mod(self, fichier, ligne, col, avant, apres, regles, hebreu="", contexte="", voie=""):
        """`voie` : d'où vient la preuve — niveau 3, table, témoin par Strong,
        Source d'une fiche, ou correction d'une faute."""
        if avant == apres:
            return
        self.mods.append({"fichier": fichier, "ligne": ligne, "col": col, "avant": avant,
                          "apres": apres, "regle": "+".join(sorted(regles)) or "table",
                          "regles": sorted(regles), "hebreu": hebreu, "contexte": contexte,
                          "voie": voie or contexte})

    def read_lines(self, p: Path) -> list[str]:
        return p.read_text(encoding="utf-8").split("\n")

    # ── passe 1 : les niveaux 3 et les déclarations ─────────────────────────

    def pass_niveau3(self, rel: str, lineno: int, line: str, spans: list[Span]):
        for sp in spans:
            if sp.kind != "niveau3":
                continue
            latin = line[sp.start:sp.end]
            hebrew = clean_hebrew_field(sp.extra)
            if self.apply_expert_n3(rel, lineno, line, sp, latin, hebrew):
                continue
            pr = self.conv.phrase(latin, sp.extra)
            for s in pr.signals:
                if len(s) == 4:
                    raison, detail, forme, heb = s
                else:
                    raison, detail = s
                    forme, heb = latin, hebrew
                self.signal(raison, rel, lineno, forme, detail, heb)
            if pr.ok or pr.new != latin:
                self.mod(rel, lineno, sp.start, latin, pr.new, pr.rules, hebrew, "niveau3", "niveau 3")
            self._learn(pr, rel, lineno)

    def apply_expert_n3(self, rel, lineno, line, sp, latin, hebrew) -> bool:
        """Une résolution connue : confrontée à l'hébreu (corrigé s'il l'est), puis notée."""
        name = Path(rel).name
        hk = hebrew_key(hebrew)
        e = self.expert_n3.get((name, latin, hk)) or self.expert_n3.get(("*", latin, hk))
        if e is None:
            return False
        target_heb = e.get("hebreu_corrige") or hebrew
        if e["apres"] == latin and not e.get("hebreu_corrige"):
            self.resolved.append({"fichier": rel, "ligne": lineno, "forme": latin, "preuve": e["preuve"]})
            return True
        pr = self.conv.phrase(e["apres"], target_heb)
        if not pr.ok or pr.new != e["apres"]:
            self.signal("correction_refusee", rel, lineno, latin,
                        f"{e['apres']} → {pr.new} : " + "; ".join(x[0] for x in pr.signals), target_heb)
            return True
        fault = e.get("origine", "").startswith(("faute", "décision"))
        rules = set(pr.rules) | ({"faute_preexistante"} if fault else set())
        if pr.new == latin and not e.get("hebreu_corrige"):
            self.resolved.append({"fichier": rel, "ligne": lineno, "forme": latin, "preuve": e["preuve"]})
            return True
        self.mod(rel, lineno, sp.start, latin, pr.new, rules or {"correction_experte"}, target_heb,
                 "niveau3", ("faute : " if fault else "correction experte : ") + e["preuve"])
        if e.get("hebreu_corrige"):
            raw = line[sp.extra_start:sp.extra_start + len(sp.extra)]
            k = raw.find(hebrew)
            if k < 0:
                self.signal("correction_refusee", rel, lineno, hebrew, "hébreu introuvable dans le champ", hebrew)
            else:
                self.mod(rel, lineno, sp.extra_start + k, hebrew, e["hebreu_corrige"], {"faute_preexistante"},
                         e["hebreu_corrige"], "hebreu_niveau3", "faute : " + e["preuve"])
        if fault and not e["preuve"].startswith(("état du verset", "même cas")):
            self.table.add(latin, pr.new, f"{rel}:{lineno} (faute)", rules, hebrew=target_heb)
        return True

    def _learn(self, pr: PhraseResult, rel, lineno):
        prov = f"{rel}:{lineno}"
        if pr.ok:
            self.table.add(pr.old, pr.new, prov, pr.rules, hebrew=pr.hebrew)
        for wr in pr.words:
            if wr.ok:
                self.table.add(wr.old, wr.new, prov, wr.rules, hebrew=wr.hebrew)
                if wr.stem_old and wr.stem_new and "gemination_prefixe" not in wr.rules:
                    stem_old = wr.stem_old.lstrip("-")
                    stem_new = wr.stem_new.lstrip("-")
                    if stem_old and stem_old != wr.old:
                        self.table.add(stem_old, stem_new, prov + " (radical)", wr.rules - {"prefixe"},
                                       hebrew=wr.hebrew + " (radical)")
            else:
                self.table.refuse(wr.old, ";".join(s for s, _ in wr.signals))

    def learn_declarations(self, lines: list[str], regions: dict):
        """§2.5 : un terme et l'hébreu de sa puce ; §3 et §2.6 : une ligne de tableau."""
        puce = []
        blocks = []
        for i, line in enumerate(lines):
            kind = regions.get(i)
            if kind == "puce":
                if line.startswith("- ") and puce:
                    blocks.append(puce)
                    puce = []
                puce.append(i)
            elif puce:
                blocks.append(puce)
                puce = []
        if puce:
            blocks.append(puce)
        for blk in blocks:
            text = "\n".join(lines[i] for i in blk)
            head = lines[blk[0]]
            # Seuls les termes de la tête — avant le premier tiret long — sont
            # déclarés par la puce ; les autres gras y sont des renvois
            # (« même racine que **gibbor** » dans la puce de *gevurah*).
            decl_zone = head.split(" — ", 1)[0]
            terms = []
            for sp in scan_inline(decl_zone):
                if sp.kind == "gras":
                    terms.append(decl_zone[sp.start:sp.end])
            hebs = re.findall(r"\(([\u0590-\u05FF][\u0590-\u05FF\s\u05BE·/]*?)\)", text)
            hebs += re.findall(r"\(([\u0590-\u05FF][\u0590-\u05FF\s\u05BE]*?)\s*/", text)
            hebs = [h.strip() for h in hebs if h.strip()]
            self.puce_heads.append(list(dict.fromkeys(terms)))
            for t in dict.fromkeys(terms):
                best = []
                for h in dict.fromkeys(hebs):
                    for hh in re.split(r"\s*[·/]\s*", h):
                        pr = self.conv.phrase(t, hh, lemma=True)
                        if pr.ok and all((w.strict_cost or 0) <= STRICT for w in pr.words):
                            c = sum(w.cost or 0 for w in pr.words)
                            best.append((c, pr, hh))
                if not best:
                    continue
                best.sort(key=lambda x: x[0])
                if len(best) > 1 and best[0][0] == best[1][0] and best[0][1].new != best[1][1].new:
                    continue
                self.table.add(t, best[0][1].new, f"CLAUDE.md:{blk[0] + 1} (puce §2.5)", best[0][1].rules,
                               decl=True, hebrew=best[0][2])
                self._learn_words(best[0][1], f"CLAUDE.md:{blk[0] + 1} (puce §2.5)")
        # §2.6, colonne des notes : « *Yaʿaqov* (יַעֲקֹב) ».
        for i, kind in regions.items():
            if kind != "tableau_2.6":
                continue
            for m in re.finditer(r"\*([^*|]+)\*\s*\(([\u0590-\u05FF][\u0590-\u05FF\s\u05BE]*)\)", lines[i]):
                pr = self.conv.phrase(m.group(1), m.group(2), lemma=True)
                if pr.ok and all((w.strict_cost or 0) <= STRICT for w in pr.words):
                    tag = f"CLAUDE.md:{i + 1} (§2.6, note)"
                    self.table.add(m.group(1), pr.new, tag, pr.rules, decl=True, hebrew=m.group(2))
                    self._learn_words(pr, tag)
        # §3 et §2.6 : une ligne de tableau, son hébreu et sa translittération.
        for i, kind in regions.items():
            if not kind.startswith("tableau"):
                continue
            for (latin, heb, col, rules_extra) in self._table_pairs(lines[i], kind):
                if heb is None:
                    continue
                pr = self.conv.phrase(latin, heb, lemma=(kind == "tableau_3"))
                if pr.ok and all((w.strict_cost or 0) <= STRICT for w in pr.words):
                    tag = f"CLAUDE.md:{i + 1} ({'§2.6' if kind == 'tableau_2.6' else '§3'})"
                    self.table.add(latin, pr.new, tag, pr.rules, decl=True, hebrew=heb)
                    self._learn_words(pr, tag)
                    if kind == "tableau_2.6" and pr.new != latin:
                        self.table.books.add(latin)

    def _learn_words(self, pr: PhraseResult, tag: str):
        """Chaque mot d'une déclaration à plusieurs mots est déclaré avec elle."""
        if len(pr.words) < 2:
            return
        for wr in pr.words:
            if wr.ok and (wr.strict_cost or 0) <= STRICT:
                self.table.add(wr.old, wr.new, tag + " (mot)", wr.rules, decl=True, hebrew=wr.hebrew)

    def _table_pairs(self, line: str, kind: str):
        """(translittération, hébreu, position, règles) d'une ligne de tableau."""
        cells = split_cells(line)
        texts = [line[a:b] for a, b in cells]
        heb_idx = next((k for k, t in enumerate(texts) if HEBREW_LETTER.search(t)), None)
        if heb_idx is None:
            return []
        heb_cell = texts[heb_idx].strip()
        hebs = [h.strip() for h in re.split(r"\s+/\s+", heb_cell)]
        out = []
        if kind == "tableau_3":
            cand_idx = [heb_idx + 1]
            extra = set()
        else:
            cand_idx = [k for k in range(1, heb_idx)]
            extra = {BOOK_NAME_RULE}
        for k in cand_idx:
            if k >= len(cells):
                continue
            a, b = cells[k]
            cell = line[a:b]
            forms = []
            for m in re.finditer(r"\*([^*]+)\*", cell):
                forms.append((m.group(1), a + m.start(1)))
            if not forms and kind == "tableau_2.6":
                t = cell.strip()
                if t:
                    forms.append((t, a + cell.index(t)))
            sub = []
            for f, pos in forms:
                for piece in re.finditer(r"[^/]+", f):
                    p = piece.group(0).strip()
                    if p:
                        sub.append((p, pos + piece.start() + piece.group(0).index(p)))
            for idx, (p, pos) in enumerate(sub):
                # une forme de plus que d'hébreux (« ʾamar/wayomer » face à
                # אָמַר) : la forme fléchie n'a pas son hébreu, elle passe par la table
                h = hebs[idx] if idx < len(hebs) else None
                out.append((p, h, pos, extra))
        return out

    # ── passe 2 : ce qui n'a pas d'hébreu à côté ─────────────────────────────

    def convert_form(self, form, rel, lineno, col, contexte, extra_rules=(), strongs=frozenset()):
        if not form or not re.search(r"[A-Za-zḥḤḇḆʾʿ]", form):
            return
        e = self.expert_formes.get((Path(rel).name, form)) or self.expert_formes.get(("*", form))
        if e is not None:
            self.apply_expert_form(e, form, rel, lineno, col, contexte, extra_rules)
            return
        new, rules, why = self.table.resolve(form)
        voie = "table"
        heb_proof = ""
        if why and why not in ("forme_en_conflit", "composition_sur_un_bet"):
            anchor = frozenset(strongs) | frozenset(self.slug_strongs.get(slugify(form), ()))
            if anchor and not (contexte == "italique" and form.lower() in FRENCH_STOP):
                n2, r2, d2 = self.resolve_by_strong(form, anchor)
                if n2 is not None:
                    new, rules, why, voie, heb_proof = n2, r2, None, "témoin par Strong", d2
                elif r2 == "strong_ambigu":
                    self.signal(r2, rel, lineno, form, d2, "")
                    return
        if why and (form in getattr(self, "book_titles", ()) or self._is_book_reference(form)):
            # un titre de livre : la règle `livre` est exclue par décision
            self.infos["titre_de_livre_exclu"] += 1
            return
        if why:
            if contexte == "italique":
                low = form.lower()
                tokens = {t.strip(".,;:!?«»()").lower() for t in form.split()}
                if low in FRENCH_STOP or not self._looks_hebrew(form) or tokens & FRENCH_STOP or "—" in form:
                    if tokens & FRENCH_STOP or "—" in form:
                        self.infos["italique_en_francais"] += 1
                    return
            self.signal(why, rel, lineno, form, contexte)
            return
        if contexte == "italique" and form.lower() in FRENCH_STOP:
            if new != form:
                self.signal("italique_mot_francais", rel, lineno, form, f"→ {new} non appliqué")
            return
        if contexte == "italique" and form in getattr(self, "book_titles", self.table.books):
            extra_rules = set(extra_rules) | {BOOK_NAME_RULE}
        self.mod(rel, lineno, col, form, new, set(rules) | set(extra_rules),
                 heb_proof or self.table.hebrew_for(form, new), contexte, voie)

    def convert_beside_hebrew(self, form, rel, lineno, col, after) -> bool:
        """« de *arav* (עָרַב) » : l'hébreu écrit juste après l'italique la prouve.

        On suit cet hébreu-là comme un niveau 3 suit son verset. Si l'alignement
        n'est pas sûr, on retombe sur la voie ordinaire.
        """
        m = re.match(r"\s*\(([\u0590-\u05FF\u05BE\s]+)\)", after)
        if not m or (Path(rel).name, form) in self.expert_formes or ("*", form) in self.expert_formes:
            return False
        hebrew = m.group(1).strip()
        pr = self.conv.phrase(form, hebrew)
        if not pr.ok or any((x.strict_cost or 0) > STRICT for x in pr.words):
            return False
        if any(sg[0] not in INFO_REASONS for sg in pr.signals):
            return False
        new = re.sub(r"'([ʾʿ])|([ʾʿ])'", lambda m: m.group(1) or m.group(2), pr.new)
        rules = set(pr.rules)
        if form in getattr(self, "book_titles", ()):
            rules.add(BOOK_NAME_RULE)
        if new != form:
            self.mod(rel, lineno, col, form, new, rules, hebrew, "italique_avec_hebreu",
                     "hébreu écrit à côté")
        return True

    def apply_expert_form(self, e, form, rel, lineno, col, contexte, extra_rules=()):
        if e["apres"] == form:
            self.resolved.append({"fichier": rel, "ligne": lineno, "forme": form, "preuve": e["preuve"]})
            return
        rules = {"correction_experte"}
        if e.get("hebreu"):
            pr = self.conv.phrase(form, e["hebreu"])
            if pr.ok and pr.new == e["apres"]:
                rules = set(pr.rules) or rules
        self.mod(rel, lineno, col, form, e["apres"], rules | set(extra_rules), e.get("hebreu", ""),
                 contexte, "correction experte : " + e["preuve"])

    def resolve_by_strong(self, form: str, strongs: frozenset):
        """Une forme sans hébreu, cherchée dans le témoin par Strong et squelette.

        Une forme de plusieurs mots se résout mot à mot : chaque mot par la
        table ou par le témoin ; un mot qui commence par un bet, après un autre
        mot, ne se compose pas (son dagesh dépend du mot d'avant).
        """
        if " " in form:
            outs, rules, proofs = [], set(), []
            for k, w in enumerate(form.split(" ")):
                if w == "YHWH":
                    outs.append(w)
                    continue
                r, rr, why = self.table.resolve(w)
                if why:
                    r, rr, proof = self.conv.by_strong(w, strongs)
                    if r is None:
                        return None, rr, proof
                    proofs.append(proof)
                if k > 0 and r[:1].lower() in ("b", "ḇ"):
                    return None, "composition_sur_un_bet", ""
                outs.append(r)
                rules |= set(rr)
            return " ".join(outs), rules, " + ".join(proofs)
        return self.conv.by_strong(form, strongs)

    def _is_book_reference(self, form: str) -> bool:
        """« Bereshit 10:17 », « 1 Shemuel », « Divrei Hayamim alef »,
        « El HaRomiyim » : un titre de livre, avec son rang ou son renvoi.
        La règle `livre` est exclue par décision ; ce n'est pas une forme à
        convertir, ni un défaut à signaler."""
        titles = getattr(self, "_book_folds", None)
        if titles is None:
            titles = self._book_folds = {_fold_title(t) for t in getattr(self, "book_titles", ())}
        t = re.sub(r"^[0-9]+\s+", "", form.strip())
        t = re.sub(r"[\s.]*(?:[0-9][0-9:,\-–]*|alef|bet|gimel|amplifié)\.?$", "", t).strip()
        return bool(t) and _fold_title(t) in titles

    def _looks_hebrew(self, form: str) -> bool:
        """Une italique inconnue ne vaut un signal que si elle a l'air d'une translittération."""
        if re.search(r"[ʾʿḥḤḇḆ]", form):
            return True
        if " " in form:
            # une citation de plusieurs mots : hébraïque si l'un de ses mots est
            # une forme connue du vault, et qu'aucun n'est un mot-outil français
            # ou anglais (« Avraham, Avraham », « tov vara », mais pas un titre
            # d'ouvrage). Sans cela elle passait sans signal ni conversion.
            toks = [t.strip(".,;:!?«»()…").lower() for t in form.split()]
            if set(toks) & (FRENCH_STOP | {"the", "of", "for", "and", "to", "a", "an"}):
                return False
            for t in toks:
                if not t:
                    continue
                n, _, why = self.table.resolve(t)
                if not why and n.lower() != t:
                    return True
            return False
        if len(form) < 3:
            return False
        low = form.lower()
        if re.search(r"(ch|kh|sh|ts|v)", low) and not re.search(r"[éèêàùçôîû]", low):
            # beaucoup de mots français ont « ch » : on ne signale que ce qui
            # ressemble à une forme du vault déjà connue à une lettre près
            stems = {k.lower() for k in self.table.entries}
            return any(_one_edit(low, s) for s in stems if abs(len(s) - len(low)) <= 1)
        return False

    def pass_forms(self, rel: str, lineno: int, line: str, spans: list[Span],
                   allowed=("gras", "lien_cible", "lien_libelle", "italique"), in_pron=False,
                   strongs=frozenset()):
        last_target = None
        skip_label = False
        for sp in spans:
            if sp.kind not in allowed:
                continue
            form = line[sp.start:sp.end]
            if sp.kind == "lien_libelle" and skip_label:
                skip_label = False
                continue
            skip_label = False
            if sp.kind == "lien_cible" and form in self.expert_links:
                e = self.expert_links[form]
                end = line.find("]]", sp.end) + 2
                self.mod(rel, lineno, sp.start - 2, line[sp.start - 2:end], e["remplacement"],
                         {"couche"}, e.get("hebreu", ""), "lien_remplace", "correction experte : " + e["preuve"])
                skip_label = sp.extra != "seul"
                continue
            if sp.kind == "lien_cible":
                self.convert_link_target(form, rel, lineno, sp.start)
                last_target = form
            elif sp.kind == "lien_libelle":
                target_strongs = self.fiche_strongs.get(last_target, frozenset())
                self.convert_form(form, rel, lineno, sp.start, sp.kind, strongs=target_strongs)
            elif sp.kind == "italique":
                if in_pron:
                    continue
                if self.convert_beside_hebrew(form, rel, lineno, sp.start, line[sp.end + 1:]):
                    continue
                self.convert_form(form, rel, lineno, sp.start, "italique", strongs=strongs)
            else:
                self.convert_form(form, rel, lineno, sp.start, sp.kind, strongs=strongs)

    def convert_link_target(self, target, rel, lineno, col):
        base, sharp, anchor = target.partition("#")
        if base in self.rename_map:
            new = self.rename_map[base]
            if new != base:
                self.mod(rel, lineno, col, base, new, self.rename_rules.get(base, set()),
                         self.rename_hebrew.get(base, ""), "lien_cible")
            return
        self.convert_form(base, rel, lineno, col, "lien_cible",
                          strongs=frozenset(self.slug_strongs.get(slugify(base), ())))

    # ── les fiches ──────────────────────────────────────────────────────────

    def fiche_source(self, p: Path):
        return self.fiche_meta(p)[0]

    def fiche_meta(self, p: Path):
        """(hébreu de la Source, numéros de Strong, formes déclarées) d'une fiche."""
        t = p.read_text(encoding="utf-8")
        heb, strongs, formes = None, frozenset(), []
        m = re.search(r"^## Source\s*\n(.*?)(?=^## |\Z)", t, re.M | re.S)
        if m:
            for line in m.group(1).split("\n"):
                if "·" in line:
                    left, right = line.split("·", 1)
                    strongs = frozenset(re.findall(r"\d+(?: [a-z]\b)?", left))
                    right = re.sub(r"\*\(.*?\)\*", "", right).strip()
                    heb = right if HEBREW_LETTER.search(right) else None
                    break
        m = re.search(r"^## Formes\s*\n(.*?)(?=^## |\Z)", t, re.M | re.S)
        if m:
            for line in m.group(1).split("\n"):
                formes += [f.strip() for f in line.split("·") if f.strip()]
        return heb, strongs, formes

    def plan_renames(self, fiches: list[Path]):
        self.rename_map: dict = {}
        self.rename_rules: dict = {}
        self.rename_hebrew: dict = {}
        self.deletions: list = []
        merged = {}
        for p in fiches:
            stem = unicodedata.normalize("NFC", p.stem)
            e = self.expert_fiches.get(stem)
            if e and e.get("fusion_dans"):
                merged[stem] = e
                continue
            heb = self.fiche_source(p)
            parts = stem.split("-")
            new = None
            rules: set = set()
            provenance = ""
            ex = self.expert_fiches.get(stem)
            if ex and ex.get("nouvelle") == stem:
                self.rename_map[stem] = stem
                self.resolved.append({"fichier": f"lexique/{p.name}", "ligne": 0, "forme": stem,
                                      "preuve": ex["preuve"]})
                continue
            if stem in self.expert_fiches and not heb and self.expert_fiches[stem].get("hebreu"):
                heb = self.expert_fiches[stem]["hebreu"]
            if stem in self.expert_fiches and heb:
                target = self.expert_fiches[stem]["nouvelle"]
                pr = self.conv.phrase(target, heb, lemma=True)
                if pr.ok and all((w.strict_cost or 0) <= STRICT for w in pr.words):
                    ex = self.expert_fiches[stem]
                    tag = {"couche"} if ex.get("couche") else (
                        {"faute_preexistante"} if "faute" in ex.get("preuve", "") else set())
                    new, rules, provenance = pr.new, set(pr.rules) | tag, "décision" if tag != {"faute_preexistante"} else "faute"
                    self.table.add(stem, new, f"lexique/{p.name} (faute)", rules, hebrew=heb)
                else:
                    self.signal("faute_correction_refusee", f"lexique/{p.name}", 0, stem, target, heb)
            if heb and new is None:
                for k in range(len(parts), 0, -1):
                    head = "-".join(parts[:k])
                    pr = self.conv.phrase(head, heb, lemma=True)
                    if pr.ok and all((w.strict_cost or 0) <= STRICT for w in pr.words):
                        tail = []
                        for w in parts[k:]:
                            r, rr, why = self.table.resolve(w) if w.lower() not in FRENCH_STOP else (None, set(), "fr")
                            tail.append(w if why else r)
                            if not why:
                                rules |= rr
                        new = "-".join([pr.new] + tail)
                        rules |= pr.rules
                        provenance = "Source"
                        self.table.add(head, pr.new, f"lexique/{p.name} (Source)", pr.rules, decl=True,
                                       hebrew=heb)
                        break
            if new is None and heb:
                self.signal("source_divergente", f"lexique/{p.name}", 0, stem,
                            "le nom de la fiche ne translittère pas sa Source de près", heb)
            if new is None:
                r, rr, why = self.table.resolve(stem)
                if why and "-" in stem:
                    r2, rr2, why2 = self.table.resolve(stem.replace("-", " "))
                    if not why2:
                        r, rr, why = r2.replace(" ", "-"), rr2, None
                if not why:
                    new, rules, provenance = r, rr, "table"
                else:
                    for k in range(len(parts) - 1, 0, -1):
                        head = "-".join(parts[:k])
                        r, rr, why = self.table.resolve(head)
                        if not why:
                            tail = []
                            rules = set(rr)
                            for w in parts[k:]:
                                r2, rr2, why2 = self.table.resolve(w) if w.lower() not in FRENCH_STOP else (None, set(), "fr")
                                tail.append(w if why2 else r2)
                                if not why2:
                                    rules |= rr2
                            new, provenance = "-".join([r] + tail), "table"
                            break
            if new is None:
                self.signal("fiche_non_resolue", f"lexique/{p.name}", 0, stem,
                            "ni Source alignable ni forme connue" if not heb else "Source non alignable", heb or "")
                self.rename_map[stem] = stem
                continue
            self.rename_map[stem] = new
            self.rename_rules[stem] = rules
            self.rename_hebrew[stem] = heb or self.table.hebrew_for(stem, new)
            if new != stem:
                self.renames.append({"ancienne": stem, "nouvelle": new, "regles": sorted(rules),
                                     "provenance": provenance, "hebreu": heb or "",
                                     "cle_ancienne": slugify(stem), "cle_nouvelle": slugify(new)})
        for stem, e in merged.items():
            target = self.rename_map.get(e["fusion_dans"], e["fusion_dans"])
            self.rename_map[stem] = target
            self.rename_rules[stem] = {"fusion"}
            self.deletions.append({"fiche": stem, "fusion_dans": target, "preuve": e["preuve"]})
        # Les collisions, sur la clé que l'app calcule.
        final_keys = collections.defaultdict(list)
        gone = {d["fiche"] for d in self.deletions}
        for old, new in self.rename_map.items():
            if old not in gone:
                final_keys[slugify(new)].append((old, new))
        for key, lst in final_keys.items():
            if len(lst) > 1:
                self.collisions.append({"cle": key, "fiches": [{"ancienne": o, "nouvelle": n} for o, n in lst]})
        bad = {o for c in self.collisions for f in c["fiches"] for o in [f["ancienne"]]}
        for r in self.renames:
            r["collision"] = r["ancienne"] in bad

    def build_strongs(self, fiches: list[Path]):
        """Chaque forme déclarée, rattachée au Strong de la fiche qui la porte."""
        by_slug = {}
        for p in fiches:
            stem = unicodedata.normalize("NFC", p.stem)
            heb, strongs, formes = self.fiche_meta(p)
            if not strongs:
                continue
            self.fiche_strongs[stem] = strongs
            by_slug[slugify(stem)] = strongs
            self.slug_strongs[slugify(stem)] |= strongs
            for f in formes:
                self.slug_strongs[slugify(f)] |= strongs
        for terms in self.puce_heads:
            found = next((by_slug[slugify(t)] for t in terms if slugify(t) in by_slug), None)
            if found:
                for t in terms:
                    self.slug_strongs[slugify(t)] |= found

    def convert_fiche_texts(self, p: Path, lines: list[str]):
        """Le titre d'une fiche renommée suit son nouveau nom ; sa prononciation
        convertit les mêmes lettres, alignée sur la Source."""
        stem = unicodedata.normalize("NFC", p.stem)
        new_name = self.rename_map.get(stem, stem)
        if new_name == stem:
            return
        rel = self.rel(p)
        heb = self.fiche_source(p)
        if lines and lines[0].startswith("# "):
            self.convert_title(rel, lines[0][2:], stem, new_name, heb)
        for i, line in enumerate(lines):
            if line.strip().startswith("## Prononciation"):
                for j in range(i + 1, len(lines)):
                    if lines[j].strip():
                        if lines[j].startswith("*") and heb:
                            self.convert_pron(rel, j + 1, lines[j], heb)
                        break
                break

    def convert_title(self, rel, title, stem, new_name, heb):
        def norm(x):
            return re.sub(r"[\u02BE\u02BF'\u2019]", "", x).lower().replace("-", " ")

        cand = None
        if heb:
            pr = self.conv.phrase(title, heb, lemma=True)
            if pr.ok and all((w.strict_cost or 0) <= STRICT for w in pr.words):
                cand = (pr.new, pr.rules)
        if cand is None:
            r, rr, why = self.table.resolve(title)
            if not why:
                cand = (r, rr)
        if cand is None and norm(title) == norm(stem):
            cand = (_transfer_case(title, new_name), self.rename_rules.get(stem, set()))
        if cand is None and "," in title:
            head, rest = title.split(",", 1)
            head_new, head_rules = None, set()
            if heb:
                pr = self.conv.phrase(head, heb, lemma=True)
                if pr.ok and all((w.strict_cost or 0) <= STRICT for w in pr.words):
                    head_new, head_rules = pr.new, set(pr.rules)
            else:
                r, rr, why = self.table.resolve(head)
                if not why:
                    head_new, head_rules = r, set(rr)
            if head_new is not None:
                words = []
                rules = set(head_rules)
                for w in rest.split(" "):
                    r, rr, why = self.table.resolve(w) if w and w.lower() not in FRENCH_STOP else (None, set(), "fr")
                    words.append(w if why else r)
                    rules |= set(rr) if not why else set()
                cand = (head_new + "," + " ".join(words), rules)
        if cand is None:
            self.signal("titre_non_converti", rel, 1, title, f"la fiche devient « {new_name} »", heb or "")
            return
        self.mod(rel, 1, 2, title, cand[0], cand[1], heb or "", "titre_de_fiche", "Source")

    def convert_pron(self, rel, lineno, line, heb):
        m = re.match(r"\*([^*]+)\*", line)
        if not m:
            return
        pron = m.group(1)
        if "-" not in pron and not re.search(r"[A-Z]{2}", pron):
            return
        if any(e["fichier"] == rel and e["avant"] in line for e in self.expert_lines):
            return
        kept = next((e for e in self.expert_prons if e["fichier"] == rel and e["forme"] == pron), None)
        if kept:
            self.resolved.append({"fichier": rel, "ligne": lineno, "forme": pron, "preuve": kept["preuve"]})
            return
        hwords = split_hebrew(clean_hebrew_field(heb))[0]
        words = pron.split(" ")
        if len(words) != len(hwords):
            self.signal("prononciation_non_convertie", rel, lineno, pron, "mots et hébreu ne se comptent pas pareil", heb)
            return
        outs, rules = [], set()
        for w, h in zip(words, hwords):
            sylls = w.split("-")
            stripped = "".join(sylls)
            bounds, acc = [], 0
            for sy in sylls[:-1]:
                acc += len(sy)
                bounds.append(acc)
            wr = self.conv.word(stripped.lower(), h, lemma=True, pron=True)
            if not wr.ok:
                self.signal("prononciation_non_convertie", rel, lineno, pron,
                            "; ".join(x[0] for x in wr.signals), heb)
                return
            out = wr.new
            cuts = sorted({_map_boundary(wr.events, b, len(out)) for b in bounds})
            pieces, last = [], 0
            for c in cuts:
                pieces.append(out[last:c])
                last = c
            pieces.append(out[last:])
            joined = _move_gemination("-".join(pieces))
            joined = re.sub(r"-([^\W\d_aeiouéèêëàâîïôûüùáíóú\u02BE\u02BF]+)([\u02BE\u02BF])",
                            r"\1-\2", joined)
            new_sylls = joined.split("-")
            if len(new_sylls) == len(sylls):
                new_sylls = [_syllable_case(o, n) for o, n in zip(sylls, new_sylls)]
            outs.append("-".join(new_sylls))
            rules |= wr.rules
        new = " ".join(outs)
        rules.discard("prefixe")
        self.mod(rel, lineno, m.start(1), pron, new, rules, heb, "prononciation", "Source")

    def convert_book_names(self, rel, lines, spans_by_line):
        """Les noms de livres en texte nu : titres `# Bereshit 1`, renvois, pieds.

        Jamais dans un span de code, un chemin, la cible d'un lien, ni un
        identifiant : ceux-là attendent l'étape 5.
        """
        if not self.book_new:
            return
        pat = re.compile(r"(?<![\w\u02BE\u02BF/.-])(" + "|".join(
            sorted(map(re.escape, self.book_new), key=len, reverse=True)) + r")(?![\w\u02BE\u02BF/-])")
        done = collections.defaultdict(list)
        for m in self.mods:
            if m["fichier"] == rel:
                done[m["ligne"]].append((m["col"], m["col"] + len(m["avant"])))
        for i, line in enumerate(lines):
            protected = [(s.start, s.end) for s in spans_by_line[i]
                         if s.kind in ("niveau3", "gras", "lien_cible", "lien_libelle")]
            protected += [(x.start(), x.end()) for x in re.finditer(r"`[^`]*`", line)]
            protected += [(x.start(1), x.end(1)) for x in re.finditer(r"\]\(([^)]*)\)", line)]
            protected += done.get(i + 1, [])
            for x in pat.finditer(line):
                if any(a < x.end() and x.start() < b for a, b in protected):
                    continue
                if line[x.end():].startswith(".md"):
                    continue
                old = x.group(1)
                new, rules, heb = self.book_new[old]
                self.mod(rel, i + 1, x.start(), old, new, set(rules) | {BOOK_NAME_RULE}, heb,
                         "nom_de_livre", "table (§2.6)")

    # ── le tout ────────────────────────────────────────────────────────────

    def run(self):
        files = scope_files(self.vault)
        fiches = sorted((self.vault / "lexique").glob("*.md"))
        claude = self.vault / "CLAUDE.md"
        claude_lines = self.read_lines(claude)
        regions = claude_regions(claude_lines)
        # Passe 1 — niveaux 3 du périmètre, puis déclarations.
        cache = {}
        for p in files:
            lines = self.read_lines(p)
            rel = self.rel(p)
            spans_by_line = []
            for i, line in enumerate(lines):
                spans = scan_inline(line)
                spans_by_line.append(spans)
                self.pass_niveau3(rel, i + 1, line, spans)
            cache[p] = (lines, spans_by_line)
        for i, kind in regions.items():
            if kind == "puce":
                self.pass_niveau3("CLAUDE.md", i + 1, claude_lines[i], scan_inline(claude_lines[i]))
        self.learn_declarations(claude_lines, regions)
        self.table.finalize()
        self.plan_renames(fiches)
        self.table.finalize()
        self.build_strongs(fiches)
        self.book_titles = set(self.table.books) | corpus_book_titles(self.vault)
        self.book_new = {}
        for old in sorted(self.table.books):
            new, rules, why = self.table.resolve(old)
            if not why and old[:1].isupper():
                self.book_new[old] = (new, rules, self.table.hebrew_for(old, new))
        # Passe 2 — formes sans hébreu.
        gone = {f"lexique/{d['fiche']}.md" for d in self.deletions}
        for p in files:
            lines, spans_by_line = cache[p]
            rel = self.rel(p)
            if unicodedata.normalize("NFC", rel) in gone:
                continue
            in_formes = False
            in_pron = False
            strongs = (self.fiche_strongs.get(unicodedata.normalize("NFC", p.stem), frozenset())
                       if p.parent.name == "lexique" else frozenset())
            for i, line in enumerate(lines):
                if line.startswith("#"):
                    in_formes = p.parent.name == "lexique" and line.strip() == "## Formes"
                    in_pron = line.strip().startswith("## Prononciation")
                    # un titre porte aussi des mots d'or et des liens
                    # (« ## La séparation d'[[ʾAvram]] et de Lot »)
                    self.pass_forms(rel, i + 1, line, spans_by_line[i], strongs=strongs)
                    continue
                if in_formes and line.strip():
                    for m in re.finditer(r"[^·]+", line):
                        form = m.group(0).strip()
                        if form:
                            col = m.start() + m.group(0).index(form)
                            self.convert_form(form, rel, i + 1, col, "formes", strongs=strongs)
                    continue
                self.pass_forms(rel, i + 1, line, spans_by_line[i], in_pron=in_pron, strongs=strongs)
            if p.parent.name == "lexique":
                self.convert_fiche_texts(p, lines)
            self.convert_book_names(rel, lines, spans_by_line)
        # CLAUDE.md : seules les déclarations.
        for i, kind in sorted(regions.items()):
            line = claude_lines[i]
            if kind == "puce":
                self.pass_forms("CLAUDE.md", i + 1, line, scan_inline(line), allowed=("gras",))
            else:
                self.pass_table_line(i, line, kind)
        self.fix_reform_examples(claude_lines)
        self.apply_expert_lines(claude_lines, regions)
        self.check_joins(fiches)

    def apply_expert_lines(self, claude_lines, regions):
        """Les changements de texte décidés à la main : une chaîne exacte, unique
        dans son fichier ; et les puces nouvelles du §2.5."""
        for e in self.expert_lines:
            p = self.vault / e["fichier"]
            if not p.exists():
                # fiche déjà renommée par une passe précédente
                self.infos["correction_deja_appliquee"] += 1
                continue
            lines = self.read_lines(p)
            if e["apres"] != e["avant"] and e["apres"] in "\n".join(lines):
                # rejouer l'essai après l'application ne doit rien doubler
                self.infos["correction_deja_appliquee"] += 1
                continue
            hits = [(i, l.find(e["avant"])) for i, l in enumerate(lines) if e["avant"] in l]
            if len(hits) != 1 or lines[hits[0][0]].count(e["avant"]) != 1:
                self.signal("correction_refusee", e["fichier"], 0, e["avant"], f"{len(hits)} lignes la portent")
                continue
            i, col = hits[0]
            self.mod(e["fichier"], i + 1, col, e["avant"], e["apres"], set(e.get("regles", ["couche"])),
                     e.get("hebreu", ""), "ligne", "correction experte : " + e["preuve"])
        for e in self.expert_puces:
            if e["texte"] in "\n".join(claude_lines):
                self.infos["correction_deja_appliquee"] += 1
                continue
            heads = [i for i, k in regions.items() if k == "puce" and claude_lines[i].startswith(e["apres_la_puce"])]
            if len(heads) != 1:
                self.signal("correction_refusee", "CLAUDE.md", 0, e["apres_la_puce"], f"{len(heads)} puces")
                continue
            i = heads[0]
            while i + 1 in regions and regions[i + 1] == "puce" and not claude_lines[i + 1].startswith("- "):
                i += 1
            last = claude_lines[i]
            self.mod("CLAUDE.md", i + 1, 0, last, last + "\n" + e["texte"], {"couche"}, e.get("hebreu", ""),
                     "puce_nouvelle", "correction experte : " + e["preuve"])

    def fix_reform_examples(self, lines):
        """Les exemples du tableau de la réforme, mis d'accord avec ses règles."""
        start = next((i for i, l in enumerate(lines) if l.startswith("#### La réforme du 16 décembre")), None)
        if start is None:
            return
        end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("#### ")), len(lines))
        for e in self.expert_claude:
            hits = [(i, lines[i].find(e["avant"])) for i in range(start, end) if e["avant"] in lines[i]]
            if len(hits) != 1:
                self.signal("correction_refusee", "CLAUDE.md", start + 1, e["avant"],
                            f"{len(hits)} occurrences dans la section de la réforme")
                continue
            i, col = hits[0]
            self.mod("CLAUDE.md", i + 1, col, e["avant"], e["apres"], {"exemple_de_la_reforme"}, "",
                     "reforme_exemple", "correction experte : " + e["preuve"])

    def pass_table_line(self, i, line, kind):
        for (latin, heb, col, extra) in self._table_pairs(line, kind):
            if heb is None:
                self.convert_form(latin, "CLAUDE.md", i + 1, col, "declaration_" + kind)
                continue
            pr = self.conv.phrase(latin, heb, lemma=(kind == "tableau_3"))
            for s in pr.signals:
                self.signal(s[0], "CLAUDE.md", i + 1, s[2] if len(s) == 4 else latin, s[1], heb)
            if pr.ok:
                self.mod("CLAUDE.md", i + 1, col, latin, pr.new, set(pr.rules) | extra, heb,
                         "declaration_" + kind)
        if kind == "tableau_3":
            cells = split_cells(line)
            for k in (2, 3):
                if k >= len(cells):
                    continue
                a, b = cells[k]
                for sp in scan_inline(line[a:b], a):
                    if sp.kind == "gras":
                        self.convert_form(line[sp.start:sp.end], "CLAUDE.md", i + 1, sp.start, "gras")

    def check_joins(self, fiches):
        """Un mot d'or qui ouvrait une fiche doit l'ouvrir encore après."""
        old_keys = {}
        for p in fiches:
            stem = unicodedata.normalize("NFC", p.stem)
            old_keys[slugify(stem)] = stem
        for m in self.mods:
            if m["contexte"] not in ("gras", "lien_cible"):
                continue
            ok_before = slugify(m["avant"]) in old_keys
            if not ok_before:
                continue
            target = old_keys[slugify(m["avant"])]
            if slugify(m["apres"]) != slugify(self.rename_map.get(target, target)):
                self.signal("jointure_rompue", m["fichier"], m["ligne"], m["avant"],
                            f"→ {m['apres']} n'ouvre plus « {self.rename_map.get(target, target)} »")


def _map_boundary(events, b: int, total: int) -> int:
    """Où tombe, dans la graphie nouvelle, une coupure de syllabe de l'ancienne.

    Un alef ou un ayin muet inséré là appartient à la syllabe d'avant (*reʾ-shit*) ;
    celui qui porte une voyelle ouvre la syllabe d'après (*me-ʾod*).
    """
    for opos, olen, npos, nlen, quiescent in events:
        if olen == 0 and opos == b:
            if quiescent:
                continue
            return npos
        if opos <= b < opos + olen:
            return npos + min(b - opos, nlen)
    return total


def _move_gemination(s: str) -> str:
    """Une consonne doublée se partage entre deux syllabes : `i-shshah` → `ish-shah`."""
    return re.sub(r"-(shsh|tts|([a-zḥḇṭṣšś])\2)",
                  lambda m: {"shsh": "sh-sh", "tts": "t-ts"}[m.group(1)] if m.group(2) is None
                  else m.group(2) + "-" + m.group(2),
                  s)


def _syllable_case(old: str, new: str) -> str:
    letters = [c for c in old if c.isalpha() and c.lower() != c.upper()]
    if len(letters) >= 2 and all(c.isupper() for c in letters):
        return new.upper()
    if letters and letters[0].isupper():
        return _transfer_case("X", new)
    return new.lower()


def _one_edit(a: str, b: str) -> bool:
    if a == b:
        return False
    if abs(len(a) - len(b)) > 1:
        return False
    if len(a) == len(b):
        return sum(x != y for x, y in zip(a, b)) == 1
    if len(a) > len(b):
        a, b = b, a
    for k in range(len(b)):
        if b[:k] + b[k + 1:] == a:
            return True
    return False


# ─────────────────────────────────────────────────────────────────────────────
# Le rapport
# ─────────────────────────────────────────────────────────────────────────────

RULE_LABELS = {
    "het": "ח → ḥ",
    "vav": "ו consonne : v → w",
    "bet": "ב : v/b → ḇ, ou v → b sous dagesh",
    "alef": "א → ʾ (ajouté ou normalisé)",
    "ayin": "ע → ʿ (ajouté ou normalisé)",
    "prefixe": "trait d'union de préfixe",
    "gemination": "dagesh fort du mot : consonne doublée",
    "gemination_prefixe": "redoublement d'un préfixe retiré",
    "maqqef": "maqqef : espace → trait d'union",
    "livre": "nom de livre (tableau du §2.6)",
    "table": "forme convertie par la table, sans règle propre",
}

SIGNAL_LABELS = {
    "alignement_impossible": "aucun alignement lettre à lettre",
    "alignement_douteux": "alignement trop coûteux pour être sûr",
    "alignement_ambigu": "deux alignements, deux graphies",
    "nombre_de_mots": "pas autant de mots latins qu'hébreux",
    "hebreu_mele": "du latin dans le champ hébreu",
    "segmentation_inconnue": "mot absent du témoin : pas de trait d'union deviné",
    "segmentation_ambigue": "le témoin coupe ce mot de deux façons",
    "segmentation_approchee": "témoin retrouvé sans les voyelles",
    "prefixe_compose_a_trancher": "préposition composée : lexicalisée ou non ?",
    "prefixe_interrogatif": "ha- interrogatif : hors de la liste des préfixes",
    "prefixe_non_translittere": "le préfixe hébreu n'a pas de rendu latin",
    "dagesh_indecidable": "dagesh doux ou fort : la position ne tranche pas",
    "gemination_sans_morphologie": "gémination en tête de mot sans morphologie",
    "double_sans_dagesh_fort": "consonne doublée sans dagesh fort",
    "gemination_non_ecrite": "dagesh fort sur une graphie qu'on ne double pas (th, ph, tz…)",
    "he_final_absent": "he final non rendu (§2.9 : h)",
    "lettre_non_conforme": "écart de graphie hors réforme",
    "lettre_non_rendue": "lettre hébraïque sans rendu latin",
    "hebreu_non_vocalise": "hébreu sans points : seules les lettres sont sûres",
    "forme_inconnue": "forme sans hébreu, absente de la table",
    "forme_en_conflit": "forme qui a deux issues dans la table",
    "forme_refusee_au_niveau_3": "forme connue seulement par un niveau 3 refusé",
    "italique_mot_francais": "italique qui est aussi un mot français",
    "fiche_non_resolue": "fiche dont le nom ne se résout pas",
    "nom_de_livre_hors_italique": "nom de livre en texte nu (titre, renvoi)",
    "jointure_rompue": "mot d'or qui n'ouvrirait plus sa fiche",
    "collision_de_cle": "deux fiches sur une même clé",
    "source_divergente": "nom de fiche qui ne translittère pas sa Source de près",
    "segmentation_par_le_latin": "coupe lue dans un trait d'union déjà écrit",
    "segmentation_majoritaire": "coupe du témoin majoritaire à 85-95 %",
    "composition_sur_un_bet": "composition refusée devant un bet",
    "chevauchement": "deux remplacements sur les mêmes caractères",
}


# ── la passe du texte nu (reprise du 16 décembre) ────────────────────────────

NAME_EDGE_BEFORE = r"(?<![\wʾʿ'’\-])"
NAME_EDGE_AFTER = r"(?![\wʾʿ\-])"
NESTED_ITALIC = re.compile(r"(?<![\*\w])\*([A-Za-zʾʿḥḤḇḆ'][^*\n]{0,60}?)\*(?![\*\w])")


def _cap_variant(old: str) -> set:
    """La forme et sa variante capitalisée (en ouvrant une phrase)."""
    k = 1 if old[:1] in "ʾʿ" else 0
    return {old, old[:k] + old[k:k + 1].upper() + old[k + 1:]}


def run_texte_nu(essai: Essai, cfg: dict) -> None:
    """Les anciennes graphies hors de toute balise, et les italiques imbriquées.

    La passe principale ne voyait que les mots balisés : un nom écrit nu dans
    la prose (« la tour de Bavel »), un `==Moav==`, une italique logée dans une
    note elle-même en italique gardaient leur graphie d'avant. Les paires sont
    déclarées (renommages de fiches, variantes, locutions), chacune avec sa
    preuve ; les exclusions disent pourquoi un emploi ne bouge pas.
    """
    pairs = sorted(cfg.get("paires", []), key=lambda e: -len(e["ancienne"]))
    excl = {(e["fichier"], e["ligne"], e["forme"]) for e in cfg.get("exclusions", [])}
    nested = {(e.get("fichier", "*"), e["forme"]): e for e in cfg.get("imbriquees", [])}
    tagged = {e["forme"]: e for e in cfg.get("formes_balisees", [])}
    for p in scope_files(essai.vault):
        rel = essai.rel(p)
        name = p.name
        lines = essai.read_lines(p)
        for i, line in enumerate(lines):
            lineno = i + 1
            spans = scan_inline(line)
            covered = [False] * (len(line) + 2)
            exact = [False] * (len(line) + 2)
            for sp in spans:
                if sp.kind in ("gras", "italique", "lien_cible", "lien_libelle", "niveau3"):
                    for k in range(max(0, sp.start - 2), min(len(line), sp.end + 2)):
                        covered[k] = True
                    for k in range(sp.start, sp.end):
                        exact[k] = True
                if sp.kind in ("gras", "italique", "lien_libelle") and line[sp.start:sp.end] in tagged:
                    e = tagged[line[sp.start:sp.end]]
                    essai.mod(rel, lineno, sp.start, e["forme"], e["apres"], set(e.get("regles", [])),
                              e.get("hebreu", ""), "forme_balisee", "décision : " + e["preuve"])
            # F. la tête d'une note en italique (« - *Avon (עָוֹן) — … »)
            mh = re.match(r"- \*(==)?([^—*=\[\]]+?)(==)?\s+—", line)
            if mh and (name, lineno, "*") not in excl:
                start = mh.start(2)
                for part in re.finditer(r"[^/]+", mh.group(2)):
                    txt = part.group(0)
                    form = txt.strip()
                    a = start + part.start() + (len(txt) - len(txt.lstrip()))
                    mheb = re.match(r"(.+?)\s*\(([\u0590-\u05FF\s\u05BE]+)\)$", form)
                    new, heb, proof, rules = None, "", "", set()
                    if mheb:
                        form, heb = mheb.group(1), mheb.group(2).strip()
                        pr = essai.conv.phrase(form, heb)
                        if pr.ok and all((x.strict_cost or 0) <= STRICT for x in pr.words) \
                                and not any(sg[0] not in INFO_REASONS for sg in pr.signals):
                            new, rules, proof = pr.new, set(pr.rules), "hébreu écrit dans la tête de la note"
                    else:
                        e = nested.get((name, form))
                        if e is not None:
                            new, heb, proof, rules = e["apres"], e.get("hebreu", ""), e["preuve"], set(e.get("regles", []))
                    b = a + len(form)
                    if new and new != form and not any(covered[a:b]):
                        essai.mod(rel, lineno, a, form, new, rules or {"correction_experte"}, heb,
                                  "tete_de_note", proof)
                        for k in range(a, b):
                            covered[k] = exact[k] = True
            # A. les paires, la plus longue d'abord
            for e in pairs:
                if e.get("seulement_dans") and name not in e["seulement_dans"]:
                    continue
                for v in _cap_variant(e["ancienne"]):
                    rx = NAME_EDGE_BEFORE + re.escape(v) + NAME_EDGE_AFTER
                    for m in re.finditer(rx, line):
                        a, b = m.start(), m.end()
                        if any(covered[a:b]):
                            continue
                        if (name, lineno, v) in excl or (name, 0, v) in excl or (name, lineno, "*") in excl:
                            essai.infos["texte_nu_exclu"] += 1
                            continue
                        before, after = line[:a], line[b:]
                        if e.get("livre_si_chapitre") and re.match(r"\s*\*?\s*\d", after):
                            essai.infos["texte_nu_livre"] += 1
                            continue
                        if re.search(r"[ḤC]h?azon[\s*=]*$", before):
                            essai.infos["texte_nu_livre"] += 1
                            continue
                        new = e["nouvelle"] if v == e["ancienne"] else _transfer_case_one(v, e["nouvelle"])
                        essai.mod(rel, lineno, a, v, new, set(e.get("regles", [])), e.get("hebreu", ""),
                                  "texte_nu", e["preuve"])
                        for k in range(a, b):
                            covered[k] = exact[k] = True
            # B. les italiques logées dans une italique
            for m in NESTED_ITALIC.finditer(line):
                a, b = m.start(1), m.end(1)
                # le texte du jeton lui-même, non les marges qui gardent les astérisques
                if any(exact[a:b]):
                    continue
                form = m.group(1)
                if (name, lineno, "*") in excl or (name, lineno, form) in excl:
                    continue
                e = nested.get((name, form)) or nested.get(("*", form))
                if e is None:
                    ex = essai.expert_formes.get((name, form)) or essai.expert_formes.get(("*", form))
                    if ex is not None and ex["apres"] != form and not ex.get("ligne_seule"):
                        e = {"apres": ex["apres"], "hebreu": ex.get("hebreu", ""), "preuve": ex["preuve"]}
                if e is None or e["apres"] == form:
                    continue
                essai.mod(rel, lineno, a, form, e["apres"], set(e.get("regles", [])) or {"correction_experte"},
                          e.get("hebreu", ""), "italique_imbriquee", e["preuve"])
                for k in range(a, b):
                    covered[k] = True
    # C. les lignes réécrites à la main (prononciations, citations entières)
    for e in cfg.get("lignes", []):
        p = essai.vault / e["fichier"]
        if not p.exists():
            essai.signal("correction_refusee", e["fichier"], 0, e["avant"][:40], "fichier absent")
            continue
        lines = essai.read_lines(p)
        hits = [(i, l.find(e["avant"])) for i, l in enumerate(lines) if e["avant"] in l]
        if e["apres"] != e["avant"] and any(e["apres"] in l for l in lines) and not hits:
            essai.infos["correction_deja_appliquee"] += 1
            continue
        if len(hits) != 1 or lines[hits[0][0]].count(e["avant"]) != 1:
            essai.signal("correction_refusee", e["fichier"], 0, e["avant"][:40], f"{len(hits)} lignes la portent")
            continue
        i, col = hits[0]
        essai.mod(e["fichier"], i + 1, col, e["avant"], e["apres"], set(e.get("regles", [])) or {"prononciation_expliquee"},
                  e.get("hebreu", ""), "ligne", e["preuve"])


def drop_overlaps(essai: Essai) -> list[dict]:
    """Deux remplacements qui se chevauchent sur une ligne : aucun n'est gardé."""
    mods = sorted(essai.mods, key=lambda m: (m["fichier"], m["ligne"], m["col"]))
    keep: list[dict] = []
    bad = set()
    # Une décision écrite à la main l'emporte sur la passe automatique qui
    # tombe sur les mêmes caractères ; deux passes automatiques s'annulent.
    manual = {"ligne", "puce_nouvelle", "lien_remplace", "reforme_exemple"}
    for a, b in zip(mods, mods[1:]):
        if (a["fichier"], a["ligne"]) == (b["fichier"], b["ligne"]) and b["col"] < a["col"] + len(a["avant"]):
            if a["contexte"] in manual and b["contexte"] not in manual:
                bad.add(id(b))
            elif b["contexte"] in manual and a["contexte"] not in manual:
                bad.add(id(a))
            else:
                bad.add(id(a))
                bad.add(id(b))
    for m in mods:
        if id(m) in bad:
            if not any(o is not m and (o["fichier"], o["ligne"]) == (m["fichier"], m["ligne"])
                       and o["contexte"] in manual and id(o) not in bad for o in mods):
                essai.signal("chevauchement", m["fichier"], m["ligne"], m["avant"], "remplacement écarté", m["hebreu"])
        else:
            keep.append(m)
    return keep


def write_reports(essai: Essai, out: Path):
    out.mkdir(parents=True, exist_ok=True)
    gone = {unicodedata.normalize("NFC", f"lexique/{d['fiche']}.md") for d in essai.deletions}
    essai.mods = [m for m in essai.mods if unicodedata.normalize("NFC", m["fichier"]) not in gone]
    mods = drop_overlaps(essai)
    (out / "modifications.json").write_text(json.dumps(
        {"schema": 1, "vault_head": _git_head(essai.vault), "modifications": mods},
        ensure_ascii=False, indent=1), encoding="utf-8")
    sig = sorted(essai.signals, key=lambda s: (s["raison"], s["fichier"], s["ligne"]))
    (out / "signalements.json").write_text(json.dumps(sig, ensure_ascii=False, indent=1), encoding="utf-8")
    (out / "renommages-fiches.json").write_text(json.dumps(
        {"schema": 1, "renommages": essai.renames, "collisions": essai.collisions,
         "suppressions": essai.deletions},
        ensure_ascii=False, indent=1), encoding="utf-8")
    (out / "rapport.md").write_text(render_report(essai, mods, sig), encoding="utf-8")


def _git_head(vault: Path) -> str:
    """Le commit sur lequel l'essai a été mesuré (lecture seule)."""
    import subprocess
    try:
        out = subprocess.run(["git", "-C", str(vault), "rev-parse", "HEAD"],
                             capture_output=True, text=True, check=True)
        return out.stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return ""


def render_report(essai: Essai, mods, sig) -> str:
    L = []
    L.append("# Essai de la réforme de la graphie — 16 décembre 2026\n")
    L.append("**Rien n'est appliqué.** Ce rapport décrit ce que `--appliquer` ferait, "
             "à partir de `modifications.json` et de `renommages-fiches.json`.\n")
    by_rule = collections.Counter()
    for m in mods:
        for r in (m["regles"] or ["table"]):
            by_rule[r] += 1
    L.append("## Ce qui changerait\n")
    L.append(f"- **{len(mods)}** remplacements (un par niveau 3, terme en gras, lien, italique ou forme)")
    L.append(f"- dans **{len({m['fichier'] for m in mods})}** fichiers")
    L.append(f"- **{len(essai.renames)}** fiches renommées, **{len(essai.collisions)}** collisions de clé")
    L.append(f"- **{len(sig)}** signalements, laissés tels quels\n")
    L.append("### Par règle\n")
    L.append("Un remplacement peut porter plusieurs règles : il est compté sous chacune.\n")
    L.append("| règle | remplacements |")
    L.append("|---|---:|")
    for r, n in by_rule.most_common():
        L.append(f"| {RULE_LABELS.get(r, r)} (`{r}`) | {n} |")
    L.append("")
    L.append("### Par contexte\n")
    L.append("| contexte | remplacements |")
    L.append("|---|---:|")
    for c, n in collections.Counter(m["contexte"] for m in mods).most_common():
        L.append(f"| {c} | {n} |")
    L.append("")
    L.append("### Par fichier\n")
    L.append("| fichier | remplacements |")
    L.append("|---|---:|")
    for f, n in sorted(collections.Counter(m["fichier"] for m in mods).items()):
        L.append(f"| `{f}` | {n} |")
    L.append("")
    L.append("## Trente exemples par règle, tirés au hasard\n")
    for r, _ in by_rule.most_common():
        pool = [m for m in mods if r in (m["regles"] or ["table"])]
        sample = essai.random.sample(pool, min(30, len(pool)))
        L.append(f"### {RULE_LABELS.get(r, r)} (`{r}`) — {len(pool)}\n")
        L.append("| avant | après | hébreu | où |")
        L.append("|---|---|---|---|")
        for m in sorted(sample, key=lambda m: (m["fichier"], m["ligne"])):
            L.append(f"| `{m['avant']}` | `{m['apres']}` | {m['hebreu'] or '—'} | "
                     f"`{Path(m['fichier']).name}:{m['ligne']}` |")
        L.append("")
    L.append("## Les signalements, groupés par raison\n")
    groups = collections.defaultdict(list)
    for s in sig:
        groups[s["raison"]].append(s)
    L.append("| raison | nombre |")
    L.append("|---|---:|")
    for r, lst in sorted(groups.items(), key=lambda x: -len(x[1])):
        L.append(f"| {SIGNAL_LABELS.get(r, r)} (`{r}`) | {len(lst)} |")
    L.append("")
    L.append("Chaque forme une fois, avec le nombre de ses occurrences et leurs "
             "emplacements ; le détail ligne à ligne est dans `signalements.json`.\n")
    for r, lst in sorted(groups.items(), key=lambda x: -len(x[1])):
        L.append(f"### {SIGNAL_LABELS.get(r, r)} (`{r}`) — {len(lst)}\n")
        L.append("| n | forme | hébreu | détail | où |")
        L.append("|---:|---|---|---|---|")
        by_form = collections.defaultdict(list)
        for x in lst:
            by_form[(x["forme"], x["hebreu"], str(x["detail"]))].append(x)
        for (forme, heb, det), occ in sorted(by_form.items(), key=lambda kv: (-len(kv[1]), kv[0])):
            where = ", ".join(f"`{Path(o['fichier']).name}:{o['ligne']}`" for o in occ[:4])
            if len(occ) > 4:
                where += f" … (+{len(occ) - 4})"
            det = det.replace("|", "\\|")
            L.append(f"| {len(occ)} | `{forme}` | {heb or '—'} | {det or '—'} | {where} |")
        L.append("")
    L.append("## Les fiches renommées\n")
    L.append("| ancienne | nouvelle | clé nouvelle | hébreu | provenance | collision |")
    L.append("|---|---|---|---|---|---|")
    for r in essai.renames:
        L.append(f"| `{r['ancienne']}` | `{r['nouvelle']}` | `{r['cle_nouvelle']}` | {r['hebreu'] or '—'} | "
                 f"{r['provenance']} | {'**oui**' if r['collision'] else 'non'} |")
    L.append("")
    if essai.collisions:
        L.append("### Collisions de clé\n")
        for c in essai.collisions:
            L.append(f"- `{c['cle']}` : " + ", ".join(f"`{f['ancienne']}` → `{f['nouvelle']}`" for f in c["fiches"]))
        L.append("")
    L.append(render_doubts(mods, sig, essai))
    return "\n".join(L) + "\n"


def render_doubts(mods, sig, essai) -> str:
    """Ce que la règle produit et qu'un hébraïste ne signerait pas sans l'auteur.

    Les chiffres sont mesurés sur cet essai ; le texte dit pourquoi ils comptent.
    """
    def count(pred):
        return sum(1 for m in mods if pred(m))

    nsig = collections.Counter(x["raison"] for x in sig)
    fautes = [m for m in mods if "faute_preexistante" in m["regles"]]
    D = ["## Doutes d'hébraïste — ce que l'auteur devrait trancher\n"]
    D.append(f"""### 1. Les noms de livres : à ne pas appliquer avant le pipeline

{count(lambda m: 'livre' in m['regles'])} remplacements portent la règle `livre`
(italiques, texte nu, titres `# Bereshit 1`, tableau du §2.6). ==Mesuré sur le
vrai pipeline, ils cassent deux jointures== :

- `read_book_names` relie une ligne du §2.6 à un livre par
  `slugify(translittération) == identifiant` : `be-reʾshit` n'est plus
  `bereshit`, et **42 livres** perdent leur hébreu, leur titre retombant sur
  l'identifiant (`El Ha Romiyim`) ;
- les renvois se résolvent par le titre du livre : **985 nœuds, dont 769
  résolus, tombent à 68, aucun résolu** — même « *Genèse* 11:26 ». Et le motif
  `RENVOI` exige une capitale A–Z en tête : `ʾIyyoḇ`, `ʿAmos` n'y entreraient
  pas.

Appliquer avec `--exclure-regle livre` : vérifié, bilan, livres et renvois
identiques à avant. Les noms de livres attendent l'étape 5, ou un `slugify`
replié dans `read_book_names` et un motif `RENVOI` qui accepte ʾ et ʿ.
""")
    D.append(f"""### 2. Les fautes antérieures — {len(fautes)} corrections, sous `faute_preexistante`

Trois familles, à relire séparément :

- **le he final** ajouté là où l'hébreu le porte (`Moshe → Mosheh`,
  `berakha → berakhah`, `ʾElisha → ʾElishah`), selon le §2.9 ;
- **des niveaux 3 dont le latin ne rend pas son hébreu** (`ḥehel → heḥel`
  pour הֵחֵל, `yam ḥaMelah → yam ha-Melaḥ`, `nifredah → nifredu`,
  `nivneh levenim → nilbenah leḇenim`, `qin → qayin`) : chaque correction est
  confrontée à l'hébreu, et sa raison est dans `voie` ;
- **l'état du verset pour le kaf et le pe** (`kaved → khaḇed`,
  `sarei Parʿoh → sarei Farʿoh`, `ʿasu kalah → ʿasu khalah`) : c'est la
  décision 3, prise pour le bet, étendue au kaf et au pe. ==À accepter ou à
  refuser en groupe== — *Farʿoh* est la conséquence la plus visible.

Ce que l'outil ne corrige pas, parce que la faute est **dans l'hébreu cité**,
qu'il ne touche jamais : עֵצֵי pour עֲצֵי (*Genèse* 6:14), הִחִלָּם pour הַחִלָּם
(11:6), בֶּארֹת pour בֶּאֱרֹת (14:10), `וַיַּשֵּׁב otam` (15:11 — du latin dans le
champ hébreu), וּרַחֲצוּ pour וְרַחֲצוּ (18:4). Le latin y rend l'hébreu du vault,
et la note le dit.

Et une faute dans **un terme déclaré** : **nakar** (נָכַר) porte un kaf sans
dagesh, donc *nakhar* selon le §2.9 — fiche, puce et 49 emplois. Non touché.
""")
    D.append(f"""### 3. Le témoin par Strong — {count(lambda m: m['voie'] == 'témoin par Strong')} formes

Les formes sans hébreu sont cherchées dans le témoin par le Strong de leur
fiche ou de leur puce, et par leur squelette (`neviʾim → neḇiʾim`,
`yirat YHWH → yirʾat YHWH`, `u-va-YHWH → u-ḇa-YHWH`). Un bet de citation y
garde son dagesh doux (décision 3), et un candidat dont le préfixe hébreu n'est
pas rendu est écarté. {nsig['strong_ambigu']} restent ambiguës, et c'est juste :
`qara` peut être *qaraʾ* ou *qarʾah*, `vaseter` peut commencer par un ב ou un ו.
""")
    D.append(f"""### 4. Ce qui reste sans hébreu

{nsig['forme_inconnue']} formes inconnues (lignes `## Formes`, italiques de la
prose), {nsig['forme_prefixee_sans_hebreu']} formes préfixées sans l'hébreu
du tout (règle (a) : jamais un morceau converti seul), {nsig['forme_en_conflit']}
en conflit. Donner l'hébreu à leur déclaration suffit au passage suivant.
""")
    D.append(f"""### 5. Ce que la règle produit et qu'on remarquera

`ʾishah → ʾishshah` et `ʿitsavon → ʿittsaḇon` (décision 1) ; `ḥattat →
ḥattaʾt`, `Yishmaʿel → Yishmaʿeʾl` (l'alef muet suit le point : sous l'ayin,
`-eʾl` ; sous l'alef, `-ʾel`) ; `miqqedem → mi-qedem` (le redoublement est
celui de *min*) ; `wayehi khen → wa-yehi-khen` (maqqef) ; et les composés d'un
bloc gardent leur redoublement (`mittokh`), puisqu'il n'y a plus de frontière.
Le tableau de la réforme écrit encore `*wa-yomer*` et `*Divrei ha-Yamim*` :
les règles donnent `wa-yoʾmer` et `Diḇrei` — ==le tableau est à corriger==.
""")
    D.append(f"""### 6. Les fiches : nom, titre, prononciation

{len(essai.renames)} fiches renommées, sans collision ; leur titre suit
({count(lambda m: m['contexte'] == 'titre_de_fiche')}) et leur prononciation
aussi ({count(lambda m: m['contexte'] == 'prononciation')}) : mêmes lettres,
alignées sur la Source, sans le he final qu'elle omet exprès. Une consonne
doublée se partage entre deux syllabes (`I-SHAH → ʾIsh-SHAH`) ; la consonne
qui précède un alef à voyelle ferme la syllabe d'avant (`la-LEL → lal-ʾEL`).
{nsig['prononciation_non_convertie']} prononciations résistent (`gu` français,
tréma). `gibbarayaʾ` ne translittère pas sa Source גֻּבְרַיָּא : fiche laissée.
`Tsevoim` et `Tsevoyim` sont deux fiches pour une ville.
""")
    D.append("""### Ce que l'outil ne sait pas faire

- **Les voyelles** : il ne les touche pas, même fausses.
- **L'araméen non vocalisé** : seules les lettres sont sûres ; un alef à deux
  places possibles (`ʿAzazel`, `Baraqel`) est laissé.
- **La segmentation hors témoin** : un trait d'union n'est posé que si le
  latin l'écrit déjà, vérifié sur la lettre ; un trait d'union latin là où le
  témoin ne voit aucun préfixe (`mi-mennah`) tombe.
- **Le seuil d'alignement** (100 + 10 par lettre) est une mesure, pas une
  preuve ; la traîne au-delà de 100 a été lue à la main pour le fixer.
""")
    return "\n".join(D)


# ─────────────────────────────────────────────────────────────────────────────
# L'application — jamais lancée par l'essai
# ─────────────────────────────────────────────────────────────────────────────


def apply(vault: Path, rapport: Path, exclure: set) -> int:
    data = json.loads((rapport / "modifications.json").read_text(encoding="utf-8"))
    mods = [m for m in data["modifications"] if not (set(m["regles"]) & exclure)]
    by_file = collections.defaultdict(list)
    for m in mods:
        by_file[m["fichier"]].append(m)
    errors = 0
    for rel, lst in sorted(by_file.items()):
        p = vault / rel
        lines = p.read_text(encoding="utf-8").split("\n")
        ok = True
        for m in sorted(lst, key=lambda m: (m["ligne"], -m["col"])):
            line = lines[m["ligne"] - 1]
            if line[m["col"]:m["col"] + len(m["avant"])] != m["avant"]:
                print(f"refusé : {rel}:{m['ligne']} a changé depuis l'essai ({m['avant']!r})", file=sys.stderr)
                ok = False
                break
            lines[m["ligne"] - 1] = line[:m["col"]] + m["apres"] + line[m["col"] + len(m["avant"]):]
        if not ok:
            errors += 1
            continue
        p.write_text("\n".join(lines), encoding="utf-8")
    ren = json.loads((rapport / "renommages-fiches.json").read_text(encoding="utf-8"))
    for d in ren.get("suppressions", []):
        src = vault / "lexique" / f"{d['fiche']}.md"
        if src.exists():
            os.remove(src)
        else:
            print(f"refusé : {src.name} n'existe pas", file=sys.stderr)
            errors += 1
    for r in ren["renommages"]:
        if r.get("collision"):
            print(f"laissé : {r['ancienne']} (collision de clé)", file=sys.stderr)
            continue
        src = vault / "lexique" / f"{r['ancienne']}.md"
        dst = vault / "lexique" / f"{r['nouvelle']}.md"
        if not src.exists() or dst.exists():
            print(f"refusé : {src.name} → {dst.name}", file=sys.stderr)
            errors += 1
            continue
        os.rename(src, dst)
    return 1 if errors else 0


# ─────────────────────────────────────────────────────────────────────────────
# Préparer les résolutions : une forme sans hébreu, retrouvée dans le verset
# que le texte cite autour d'elle
# ─────────────────────────────────────────────────────────────────────────────

BOOK_CODES = {
    "Genèse": "Gen", "Exode": "Exod", "Lévitique": "Lev", "Nombres": "Num",
    "Deutéronome": "Deut", "Josué": "Josh", "Juges": "Judg", "1 Samuel": "1Sam",
    "2 Samuel": "2Sam", "1 Rois": "1Kgs", "2 Rois": "2Kgs", "Ésaïe": "Isa", "Isaïe": "Isa",
    "Jérémie": "Jer", "Ézéchiel": "Ezek", "Osée": "Hos", "Joël": "Joel", "Amos": "Amos",
    "Abdias": "Obad", "Jonas": "Jonah", "Michée": "Mic", "Nahoum": "Nah", "Habacuc": "Hab",
    "Sophonie": "Zeph", "Aggée": "Hag", "Zacharie": "Zech", "Malachie": "Mal",
    "Psaumes": "Ps", "Psaume": "Ps", "Proverbes": "Prov", "Job": "Job", "Cantique": "Song",
    "Ruth": "Ruth", "Lamentations": "Lam", "Ecclésiaste": "Eccl", "Esther": "Esth",
    "Daniel": "Dan", "Esdras": "Ezra", "Néhémie": "Neh", "1 Chroniques": "1Chr",
    "2 Chroniques": "2Chr", "Gn": "Gen", "Ex": "Exod", "Lv": "Lev", "Nb": "Num", "Dt": "Deut",
}
REF_RE = re.compile(r"\*?(" + "|".join(sorted(map(re.escape, BOOK_CODES), key=len, reverse=True))
                    + r")\*?\s+(\d+)[:.](\d+)(?:\s*[-–]\s*(\d+))?")
RANGE_RE = re.compile(r"\(Genèse / \S+ (\d+):(\d+)\s*[-—–]\s*(?:(\d+):)?(\d+)\)")
STRICT_VERSET = 30
AUTO_ORIGINS = ("verset", "lemme du contexte", "témoin, graphie unique", "verset (témoin entier)")
# Les noms de lettres et de points sont de la métalangue : ils ne se cherchent
# pas dans un verset (« vav » y trouverait וְאָב).
METALANGUE = set("""alef bet vet gimel dalet he vav waw zayin het ḥet tet yod kaf khaf lamed mem nun
    samekh ayin pe fe tsade qof resh shin sin tav sheva shva patah patach qamats tsere segol hiriq
    holam qubuts shuruq dagesh mappiq maqqef hataf meteg""".split())
RESOLVABLE = {"forme_inconnue", "forme_prefixee_sans_hebreu", "strong_ambigu",
              "composition_sur_un_bet", "forme_refusee_au_niveau_3", "forme_en_conflit"}


def cited_verses(witness: Witness, text: str) -> list[str]:
    """Les versets qu'un texte cite (« *Genèse* 15:6 », « Gn 1:2-4 »)."""
    refs = []
    for m in REF_RE.finditer(text):
        code, c, v1, v2 = BOOK_CODES[m.group(1)], int(m.group(2)), int(m.group(3)), m.group(4)
        for v in range(v1, (int(v2) if v2 else v1) + 1):
            r = f"{code}.{c}.{v}"
            if r in witness.verses:
                refs.append(r)
    return refs


def unit_verses(witness: Witness, lines: list[str]) -> list[str]:
    """La plage de Genèse qu'une unité annonce sous son titre."""
    for line in lines[:6]:
        m = RANGE_RE.search(line)
        if m:
            c1, v1, c2, v2 = int(m.group(1)), int(m.group(2)), m.group(3), int(m.group(4))
            c2 = int(c2) if c2 else c1
            out = []
            for r, _ in witness.verses.items():
                b, c, v = r.split(".")
                if b == "Gen" and (c1, v1) <= (int(c), int(v)) <= (c2, v2):
                    out.append(r)
            return out
    return []


def _fold_title(t: str) -> str:
    """Un titre replié : casse, traits d'union, demi-anneaux et doublements
    ôtés, lettres savantes ramenées (« ve-Chavah » = « ve-Ḥawwah »)."""
    t = unicodedata.normalize("NFC", t).lower()
    t = re.sub(r"[\s\-ʾʿ'’]", "", t)
    t = t.replace("ḥ", "ch").replace("ḇ", "v").replace("w", "v")
    return re.sub(r"(.)\1", r"\1", t)


def corpus_book_titles(vault: Path) -> set:
    """Les titres de livres de `corpus-order.md` : exclus avec la règle `livre`."""
    p = vault / "corpus-order.md"
    if not p.exists():
        return set()
    out = set()
    for line in p.read_text(encoding="utf-8").split("\n"):
        m = re.match(r"\|\s*\d+\s*\|\s*\*([^*]+)\*", line)
        if m:
            out.add(m.group(1).strip())
    return out


_WORD_CONS: dict = {}


def global_phrase_search(conv, form: str, n: int) -> dict:
    """Les fenêtres de n mots du témoin entier dont le squelette et l'alignement
    conviennent à la forme. Rend {graphie: (hébreu, référence)}."""
    w = conv.witness
    if not _WORD_CONS:
        for r, words in w.verses.items():
            _WORD_CONS[r] = ["".join(FINALS.get(c, c) for c in x if HEBREW_LETTER.match(c)) for x in words]
    parts = form.replace(",", " ").replace("?", " ").split()
    if len(parts) != n:
        return {}
    first = latin_skeleton_regex(parts[0])
    rx = latin_skeleton_regex("".join(parts))
    if first is None or rx is None:
        return {}
    outs: dict = {}
    for r, cons in _WORD_CONS.items():
        words = w.verses[r]
        for k in range(0, len(cons) - n + 1):
            if not first.fullmatch(cons[k]) and not first.match(cons[k]):
                continue
            if not rx.fullmatch("".join(cons[k:k + n])):
                continue
            heb = " ".join(words[k:k + n])
            pr = conv.phrase(" ".join(parts), heb)
            if not pr.ok or any((x.strict_cost or 0) > STRICT_VERSET for x in pr.words):
                continue
            if any(sg[0] == "prefixe_non_translittere" for sg in pr.signals):
                continue
            outs.setdefault(pr.new, (heb, r))
            if len(outs) > 1:
                return outs
    return outs


def prepare_corrections(vault: Path, essai: Essai, path: Path) -> dict:
    """Cherche chaque forme sans hébreu dans les versets que son texte cite.

    Une seule graphie possible → une résolution, avec le verset pour preuve.
    Les résolutions entrent dans `corrections-expertes.json` (origine « verset »),
    à côté de celles écrites à la main, qui ne sont jamais écrasées.
    """
    conv = essai.conv
    w = conv.witness
    found: dict = {}
    conflicts = set()
    cache_lines: dict = {}
    for sig in essai.signals:
        if sig["raison"] not in RESOLVABLE or not sig["ligne"]:
            continue
        rel = sig["fichier"]
        if rel not in cache_lines:
            cache_lines[rel] = (vault / rel).read_text(encoding="utf-8").split("\n")
        lines = cache_lines[rel]
        line = lines[sig["ligne"] - 1]
        form = sig["forme"]
        # D'abord les versets que la ligne cite ; à défaut, ceux de la fiche ou
        # la plage de l'unité. La preuve la plus proche l'emporte.
        tiers = [cited_verses(w, line)]
        tiers.append(cited_verses(w, "\n".join(lines)) if rel.startswith("lexique/") else unit_verses(w, lines))
        n = len(form.split(" "))
        rx = latin_skeleton_regex(form.replace(" ", ""))
        if rx is None or form.lower() in METALANGUE:
            continue
        outs: dict = {}
        for refs in tiers:
            for r in dict.fromkeys(refs):
                words = w.verses[r]
                for k in range(0, len(words) - n + 1):
                    window = words[k:k + n]
                    cons = "".join(FINALS.get(c, c) for c in "".join(window) if HEBREW_LETTER.match(c))
                    if not rx.match(cons):
                        continue
                    heb = " ".join(window)
                    pr = conv.phrase(form, heb)
                    # le latin doit rendre CE mot, voyelles comprises : un hiriq
                    # lu e ou un hataf lu o désigne un autre mot du verset
                    if not pr.ok or any((x.strict_cost or 0) > STRICT_VERSET for x in pr.words):
                        continue
                    if any(sg[0] == "prefixe_non_translittere" for sg in pr.signals):
                        continue
                    outs.setdefault(pr.new, (heb, r))
            if outs:
                break
        origine = "verset"
        if not outs and n >= 2:
            # Une citation de plusieurs mots, cherchée dans tout le témoin : deux
            # mots qui s'alignent ensemble ne se trouvent pas par hasard. Toutes
            # les occurrences doivent donner la même graphie.
            outs = global_phrase_search(conv, form, n)
            origine = "verset (témoin entier)"
        if not outs and n == 1 and len(form) > 2 and form.lower() not in FRENCH_STOP:
            # Une racine citée seule dans une glose (« de *shamar* : garder ») :
            # une forme ATTESTÉE d'un lemme PRÉSENT dans les versets du contexte.
            # Jamais le témoin entier — une graphie unique n'y prouve pas le mot
            # (« tsavah » y aurait trouvé צָבָה, enfler, au lieu de צוה, ordonner).
            lems = {lem for refs in tiers for r in refs for lem in w.verse_lems.get(r, []) if lem}
            for lem in lems:
                for heb in w.by_lem.get(lem, {}):
                    cons = "".join(FINALS.get(c, c) for c in heb if HEBREW_LETTER.match(c))
                    if not rx.match(cons):
                        continue
                    wr = conv.word(form, heb)
                    if not wr.ok or (wr.strict_cost or 0) > STRICT_VERSET:
                        continue
                    if any(sg[0] == "prefixe_non_translittere" for sg in wr.signals):
                        continue
                    ctx = next((r for refs in tiers for r in refs if lem in w.verse_lems.get(r, [])), "")
                    outs.setdefault(wr.new, (heb, w.first_ref.get(heb, ""), lem, ctx))
            origine = "lemme du contexte"
        key = (Path(rel).name, form)
        if len(outs) == 1:
            (new, info), = outs.items()
            heb, r = info[0], info[1]
            book, c, v = r.split(".")
            if origine == "verset":
                preuve = f"{book} {c}:{v} (témoin, verset cité autour)"
            elif origine == "verset (témoin entier)":
                preuve = f"{book} {c}:{v} (témoin ; seule graphie possible dans tout le témoin)"
            else:
                cb, cc, cv = info[3].split(".")
                preuve = (f"lemme {info[2]}, présent en {cb} {cc}:{cv} ; forme attestée {heb} "
                          f"({book} {c}:{v})")
            entry = {"fichier": key[0], "forme": form, "hebreu": heb, "apres": new,
                     "preuve": preuve, "origine": origine}
            if key in found and found[key]["apres"] != new:
                conflicts.add(key)
            found.setdefault(key, entry)
        elif len(outs) > 1:
            conflicts.add(key)
    for k in conflicts:
        found.pop(k, None)
    data = json.loads(path.read_text(encoding="utf-8"))
    manual = [e for e in data.get("formes", []) if e.get("origine") not in AUTO_ORIGINS]
    known = {(e.get("fichier", "*"), e["forme"]) for e in manual}
    everywhere = {e["forme"] for e in manual if e.get("fichier", "*") == "*"}
    data["formes"] = manual + [e for k, e in sorted(found.items())
                               if k not in known and k[1] not in everywhere]
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return {"resolues": len(found), "conflits": len(conflicts)}


def lexicon_table(avant: Path, apres: Path, out: Path, declared: dict | None = None) -> dict:
    """La table des clés du lexique, de `dist-avant` vers `dist-apres`.

    Le glossaire s'apparie par Strong et hébreu ; les Shemot par un squelette
    univoque (lettres savantes repliées, demi-anneaux et doublements ôtés), et,
    quand une faute a changé une consonne (`Iskah` → `Yiskah`), par Strong et
    hébreu. Conditions du site : chaque `to` est un lemme vivant d'après, aucun
    `from` ne l'est, aucun doublon. Ce qui ne s'apparie pas est listé.
    """
    def heb(x):
        return strip_hebrew(x.get("hebrew") or "")

    def fold(lemma):
        t = unicodedata.normalize("NFC", lemma).lower()
        t = re.sub(r"[\u02BE\u02BF'\u2019\s-]", "", t)
        t = t.replace("ḥ", "h").replace("ḇ", "v").replace("b", "v").replace("w", "v")
        return re.sub(r"(.)\1", r"\1", t)

    def load(d, f):
        return json.loads((d / f).read_text(encoding="utf-8"))["entries"]

    pairs, impossible = [], []
    for f, mode in (("glossary.json", "strong"), ("shemot.json", "squelette")):
        a, b = load(avant, f), load(apres, f)
        la, lb = {x["lemma"] for x in a}, {x["lemma"] for x in b}
        gone = [x for x in a if x["lemma"] not in lb]
        new = [x for x in b if x["lemma"] not in la]
        used = set()
        for x in gone:
            how = "Strong et hébreu"
            if mode == "squelette":
                cands = [y for y in new if fold(y["lemma"]) == fold(x["lemma"])]
                how = "squelette univoque"
                twins = [z for z in gone if fold(z["lemma"]) == fold(x["lemma"])]
                if len(cands) != 1 or len(twins) != 1:
                    cands = [y for y in new if x.get("strong") and
                             (y.get("strong"), heb(y)) == (x.get("strong"), heb(x))]
                    how = "repli : Strong et hébreu"
            else:
                cands = [y for y in new if (y.get("strong"), heb(y)) == (x.get("strong"), heb(x))]
            if len(cands) == 1 and cands[0]["lemma"] not in used:
                used.add(cands[0]["lemma"])
                pairs.append({"from": x["lemma"], "to": cands[0]["lemma"], "fichier": f, "par": how})
            else:
                impossible.append({"from": x["lemma"], "fichier": f, "candidats": [y["lemma"] for y in cands]})
        impossible += [{"to_sans_origine": y["lemma"], "fichier": f} for y in new if y["lemma"] not in used]
    # Une clé qui change de couche (Shem → glossaire) ou qu'une fusion fait
    # disparaître ne s'apparie pas dans sa couche : la déclaration de l'auteur
    # (corrections-expertes.json, « fiches ») dit où elle va.
    live = {x["lemma"] for f in ("glossary.json", "shemot.json") for x in load(apres, f)}
    same_key = []
    for old_key, (new_key, why) in (declared or {}).items():
        imp = [x for x in impossible if x.get("from") == old_key]
        if not imp or new_key not in live:
            continue
        impossible = [x for x in impossible if x.get("from") != old_key and x.get("to_sans_origine") != new_key]
        if old_key == new_key:
            # la clé ne change pas, seule la couche change (Moreh) : rien à
            # renommer, mais une adresse de Shem à rediriger vers le lexique
            same_key.append({"cle": old_key, "de": imp[0]["fichier"], "par": why})
            continue
        pairs.append({"from": old_key, "to": new_key, "fichier": imp[0]["fichier"], "par": why})
    froms, tos = [p["from"] for p in pairs], [p["to"] for p in pairs]
    fused = {t for t in tos if tos.count(t) > 1 and any(
        "fusion" in p["par"] for p in pairs if p["to"] == t)}
    conditions = {
        "chaque_to_vivant": all(t in live for t in tos),
        "aucun_from_vivant": not any(x in live for x in froms),
        "aucun_doublon": len(set(froms)) == len(froms)
                         and all(tos.count(t) == 1 or t in fused for t in tos),
    }
    out.mkdir(parents=True, exist_ok=True)
    (out / "renames.json").write_text(json.dumps(
        {"schema": 1, "lexicon": [{"from": p["from"], "to": p["to"]} for p in pairs]},
        ensure_ascii=False, indent=1), encoding="utf-8")
    detail = {"paires": pairs, "impossibles": impossible, "conditions": conditions,
              "changements_de_couche_sans_renommage": same_key}
    (out / "renames-detail.json").write_text(json.dumps(detail, ensure_ascii=False, indent=1), encoding="utf-8")
    return detail


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--essai", action="store_true", help="n'écrit que le rapport (par défaut)")
    g.add_argument("--appliquer", action="store_true", help="rejoue modifications.json sur le vault")
    ap.add_argument("--vault", type=Path, default=VAULT)
    ap.add_argument("--rapport", type=Path, required=True, help="dossier du rapport")
    ap.add_argument("--corrections", type=Path, default=CORRECTIONS,
                    help="les résolutions expertes (par défaut scripts/corrections-expertes.json)")
    ap.add_argument("--exclure-regle", action="append", default=[],
                    help="à l'application : laisser les remplacements qui portent cette règle")
    ap.add_argument("--avec-les-livres", action="store_true",
                    help="à l'application : inclure la règle `livre` (elle casse aujourd'hui "
                         "la jointure du §2.6 et les renvois — voir le rapport)")
    g.add_argument("--preparer-corrections", action="store_true",
                   help="cherche les formes sans hébreu dans leurs versets, et l'écrit dans --corrections")
    g.add_argument("--texte-nu", action="store_true",
                   help="la passe du texte nu : anciennes graphies hors balise, italiques imbriquées")
    g.add_argument("--table-du-lexique", nargs=2, type=Path, metavar=("DIST_AVANT", "DIST_APRES"),
                   help="écrit renames.json dans le dossier du rapport, sans rien lire du vault")
    args = ap.parse_args(argv)
    if args.table_du_lexique:
        declared = {}
        if args.corrections.exists():
            for e in json.loads(args.corrections.read_text(encoding="utf-8")).get("fiches", []):
                if e.get("fusion_dans"):
                    declared[slugify(e["ancienne"])] = (slugify(e["cible_finale"]), "déclaration : fusion de deux fiches")
                elif e.get("couche"):
                    declared[slugify(e["ancienne"])] = (slugify(e["nouvelle"]), "déclaration : " + e["couche"])
        d = lexicon_table(*args.table_du_lexique, args.rapport, declared)
        print(f"{len(d['paires'])} paires, {len(d['impossibles'])} impossibles, conditions {d['conditions']}")
        return 0 if all(d["conditions"].values()) and not d["impossibles"] else 1
    if args.appliquer:
        exclure = set(args.exclure_regle)
        if not args.avec_les_livres:
            exclure.add(BOOK_NAME_RULE)
        return apply(args.vault, args.rapport, exclure)
    witness = Witness(args.vault / "sources" / "he-wlc")
    if args.texte_nu:
        essai = Essai(args.vault, witness, args.corrections)
        essai.renames, essai.collisions, essai.deletions = [], [], []
        cfg = json.loads(args.corrections.read_text(encoding="utf-8")).get("texte_nu", {})
        run_texte_nu(essai, cfg)
        out = args.rapport
        out.mkdir(parents=True, exist_ok=True)
        mods = drop_overlaps(essai)
        essai.mods = mods
        (out / "modifications.json").write_text(json.dumps(
            {"schema": 1, "vault_head": _git_head(essai.vault), "modifications": mods},
            ensure_ascii=False, indent=1), encoding="utf-8")
        (out / "signalements.json").write_text(json.dumps(essai.signals, ensure_ascii=False, indent=1),
                                               encoding="utf-8")
        (out / "renommages-fiches.json").write_text(json.dumps(
            {"schema": 1, "renommages": [], "collisions": [], "suppressions": []}), encoding="utf-8")
        print(f"texte nu écrit dans {args.rapport}")
        print(f"  {len(essai.mods)} remplacements, {len(essai.signals)} signalements, "
              f"{dict(essai.infos)}")
        return 0
    essai = Essai(args.vault, witness, args.corrections, skip_auto=args.preparer_corrections)
    essai.run()
    if args.preparer_corrections:
        r = prepare_corrections(args.vault, essai, args.corrections)
        print(f"{r['resolues']} formes retrouvées par leur verset, {r['conflits']} ambiguës")
        return 0
    write_reports(essai, args.rapport)
    print(f"essai écrit dans {args.rapport}")
    print(f"  {len(essai.mods)} remplacements, {len(essai.signals)} signalements, "
          f"{len(essai.renames)} fiches renommées, {len(essai.collisions)} collisions")
    return 0


if __name__ == "__main__":
    sys.exit(main())
