#!/usr/bin/env python3
"""Éprouve le générateur sur des mots dont la lecture est établie.

    python3 scripts/eprouver-la-translitteration.py

Chaque ligne est un cas où le générateur s'est trompé une fois, ou une règle qui
porte beaucoup de mots. Les lectures viennent de la grammaire (Gesenius-Kautzsch,
§9 et §61 surtout) et d'une comparaison mot à mot avec la transcription de
l'ETCBC, le 23 décembre 2026. Une erreur trouvée s'ajoute ici avant d'être
corrigée dans `translitterer.py` : elle ne peut plus revenir sans rougir.
"""

import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
_spec = importlib.util.spec_from_file_location("tables", HERE / "translitterer-les-sources.py")
tables = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(tables)

# (verset, place du mot, lecture attendue)
CASES = [
    ("Gen.43.26", 3, "wa-yāvīʾū"),
    ("Job.33.21", 6, "řuʾū"),
    ("Gen.15.21", 1, "hā-ʾĔmořī"),
    ("1Chr.11.4", 4, "Yəřūshālayim"),
    ("1Chr.15.3", 6, "Yəřūshālāyim"),
    ("1Kgs.10.2", 1, "Yəřūshālaymāh"),
    ("1Chr.23.25", 9, "bī-Řūshālayim"),
    ("1Chr.12.33", 1, "Yissākhāř"),
    ("1Chr.10.9", 14, "hā-ʿām"),
    ("1Chr.4.41", 15, "shāmmāh"),
    ("1Chr.17.17", 11, "hā-ʾādām"),
    ("1Chr.28.2", 0, "wa-yāqom"),
    ("1Chr.1.44", 0, "wa-yāmoth"),
    ("1Chr.20.3", 17, "wa-yāshov"),
    ("Exod.14.24", 11, "wa-yāhom"),
    ("1Kgs.18.46", 7, "wa-yāřots"),
    ("Ruth.1.2", 5, "Noʿŏmī"),
    ("1Chr.1.52", 1, "ʾOhŏlīvāmāh"),
    ("Esth.2.5", 6, "Mořdŏkhay"),
    ("Gen.14.1", 8, "Kədořlāʿomèř"),
    ("1Kgs.17.9", 2, "Tsāřəfathāh"),
    ("1Kgs.4.15", 6, "Bāsəmath"),
    ("1Chr.6.57", 7, "Dāvəřath"),
    ("Dan.6.2", 2, "Dāřəyāwèsh"),
    ("Dan.3.3", 19, "lo-qŏvél"),
    ("1Chr.1.23", 6, "kol"),
    ("1Chr.11.1", 1, "khol"),
    ("1Sam.20.34", 4, "bo-ḥŏřī"),
    ("1Sam.1.11", 8, "bo-ʿŏnī"),
    ("Jer.35.7", 13, "bā-ʾŏhālīm"),
    ("Exod.25.5", 2, "məʾoddāmīm"),
    ("Ps.4.2", 7, "ḥonnénī"),
    ("Ps.67.2", 1, "yəḥonnénū"),
    ("Ps.72.20", 0, "kollū"),
    ("Hab.2.8", 5, "yəshollūkhā"),
    ("Exod.15.13", 6, "və-ʿozzəkhā"),
    ("Lev.10.13", 5, "ḥoqkhā"),
    ("2Kgs.19.16", 2, "ʾoznəkhā"),
    ("1Sam.20.30", 16, "lə-voshtəkhā"),
    ("1Sam.20.2", 17, "ʾoznī"),
    ("2Sam.15.19", 15, "nokhřī"),
    ("Exod.15.2", 0, "ʿozzī"),
    ("2Kgs.23.7", 11, "bāttīm"),
    ("1Kgs.12.10", 25, "qotonnī"),
    ("Ezek.26.9", 1, "qovollō"),
    ("1Kgs.14.21", 10, "bə-molkhō"),
    ("Gen.27.42", 19, "lə-hořgèkhā"),
    ("Deut.28.14", 15, "lə-ʿovdām"),
    ("Gen.2.17", 9, "ʾăkholkhā"),
    ("Exod.23.20", 5, "li-shmořkhā"),
    ("Gen.3.5", 5, "ʾăkholkhèm"),
    ("Isa.30.12", 6, "moʾoskhèm"),
    ("Deut.20.2", 1, "kə-qořovkhèm"),
    ("Deut.5.9", 4, "thoʿovdém"),
    ("Ps.16.1", 2, "shomřénī"),
    ("2Chr.6.42", 6, "zokhřāh"),
    ("Job.10.12", 5, "shāməřāh"),
    ("1Kgs.5.9", 2, "ḥokhmāh"),
    ("Jer.49.7", 13, "ḥokhmāthām"),
    ("1Sam.9.10", 4, "dəvāřəkhā"),
    ("1Sam.17.25", 28, "ḥofshī"),
    ("Ps.45.3", 0, "yofyāfīthā"),
    ("Job.20.26", 4, "təʾokhléhū"),
    ("2Chr.2.15", 1, "nikhřoth"),
    ("1Chr.5.21", 12, "ʾādām"),
    ("1Chr.18.8", 13, "yām"),
    ("Exod.15.25", 14, "ḥoq"),
    ("Eccl.1.18", 3, "řov"),
    ("1Chr.13.8", 7, "ʿoz"),
    ("Jer.32.19", 0, "gədol"),
    ("1Chr.23.13", 8, "qodāshīm"),
    ("2Chr.5.7", 13, "ha-qədāshīm"),
    ("Hos.14.6", 6, "shořāshāw"),
    ("1Chr.3.4", 9, "ḥŏdāshīm"),
    ("Dan.2.20", 9, "ʿāləmāʾ"),
    ("Ezra.4.8", 4, "sāfəřāʾ"),
    ("Dan.2.20", 13, "ḥokhməthāʾ"),
    ("Dan.4.31", 18, "sholtān"),
    ("Dan.3.31", 10, "shəlāməkhōn"),
    ("Ezra.7.17", 10, "ū-minḥāthəhōn"),
    ("Dan.7.4", 0, "qadmāyəthāʾ"),
    ("Dan.3.2", 8, "gədāvəřayyāʾ"),
    ("1Sam.12.21", 11, "thohū"),
    ("1Chr.3.1", 13, "DāniyyÉʾl"),
    ("1Chr.2.26", 6, "hīʾ"),
    ("1Kgs.2.15", 19, "hāythāh"),
    ("1Chr.2.19", 2, "wa-yiqqaḥ"),
    ("1Chr.3.9", 3, "mi-lə-vad"),
    ("Gen.18.21", 3, "ha-kə-tsaʿăqāthāh"),
    ("2Chr.13.8", 20, "lé-ʾlohīm"),
    ("1Chr.4.10", 19, "ʾĔlohīm"),
    ("Job.3.4", 6, "ʾĔlōah"),
    ("1Chr.12.15", 5, "ʾèḥād"),
    ("Lev.11.42", 3, "gāḥōn"),
    # Le nom de Dieu prend sa majuscule ; le faucon et la Moabite n'en portent pas.
    ("1Kgs.17.1", 1, "ʾÉliYYāhū"),
    ("2Chr.26.22", 6, "YəshaʿYāhū"),
    ("Gen.32.29", 8, "YisřāʾÉl"),
    ("Gen.16.11", 10, "YishmāʿÉʾl"),
    ("1Kgs.4.12", 12, "lə-YizřəʿÈʾl"),
    ("1Chr.26.3", 4, "ʾÈlYəhōʿénay"),
    ("Gen.36.24", 3, "wə-ʾAyyāh"),
    ("1Kgs.1.7", 5, "Tsəřūyāh"),
    ("Gen.22.22", 9, "BəthūʾÉl"),
    ("Ruth.1.22", 3, "ha-Mōʾăviyyāh"),
]


def main() -> int:
    verses: dict[str, list] = {}
    for book in sorted({ref.split(".")[0] for ref, _, _ in CASES}):
        for line in (tables.WITNESS / f"{book}.jsonl").read_text(encoding="utf-8").splitlines():
            verse = json.loads(line)
            verses[verse["ref"]] = verse["w"]
    wrong = 0
    for ref, place, expected in CASES:
        words = verses[ref]
        read = tables.transliterate_word(words[place], ref, place, place == len(words) - 1)
        if read != expected:
            wrong += 1
            print(f"{ref} {words[place]['t']} : lu {read}, attendu {expected}", file=sys.stderr)
    print(f"{len(CASES) - wrong} lectures justes sur {len(CASES)}.")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
