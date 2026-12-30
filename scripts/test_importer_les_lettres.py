"""Épreuves des lettres que le codex marque, sur un livre de papier."""
import importlib.util
import pathlib
import tempfile
import unittest

SCRIPT = pathlib.Path(__file__).with_name("importer-les-textes-sources.py")
spec = importlib.util.spec_from_file_location("importer", SCRIPT)
importer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(importer)

OSIS = "http://www.bibletechnologies.net/2003/OSIS/namespace"
BOOK = f"""<?xml version="1.0" encoding="utf-8"?>
<osis xmlns="{OSIS}"><osisText><div type="book" osisID="Deut">
<chapter osisID="Deut.6">
<verse osisID="Deut.6.4"><w lemma="8085" id="a">שְׁמַ֖<seg type="x-large">ע</seg></w><w lemma="259" id="b">אֶחָֽ<seg type="x-large">ד</seg></w><seg type="x-sof-pasuq">׃</seg></verse>
<verse osisID="Deut.6.5"><w lemma="c/5372" id="c">וְ֝/נִרְגָּ֗<seg type="x-small">ן</seg></w><w id="d">רְשָׁ<seg type="x-suspended">עִ֣</seg>ים</w><seg type="x-sof-pasuq">׃</seg>
<seg type="x-reversednun">׆</seg></verse>
<verse osisID="Deut.6.6"><w id="e">דָּבָר</w></verse>
</chapter></div></osisText></osis>
"""


class LettresDuCodex(unittest.TestCase):
    def lire(self):
        with tempfile.TemporaryDirectory() as dossier:
            chemin = pathlib.Path(dossier) / "Deut.xml"
            chemin.write_text(BOOK, encoding="utf-8")
            return importer.lire_hebreu(chemin)

    def test_the_word_is_whole_and_the_large_letter_is_placed(self):
        _, _, mots, _ = self.lire()[0]
        shema = mots[0]
        self.assertEqual(shema["t"], "שְׁמַ֖ע")
        lettre = shema["lettres"][0]
        self.assertEqual(lettre["forme"], "grande")
        self.assertEqual(shema["t"][lettre["debut"]:lettre["fin"]], "ע")

    def test_the_place_is_counted_after_the_oshb_slashes(self):
        _, _, mots, _ = self.lire()[1]
        mot = mots[0]
        self.assertEqual(mot["t"], "וְ֝נִרְגָּ֗ן")
        lettre = mot["lettres"][0]
        self.assertEqual(mot["t"][lettre["debut"]:lettre["fin"]], "ן")

    def test_a_suspended_letter_inside_the_word(self):
        _, _, mots, _ = self.lire()[1]
        mot = mots[1]
        self.assertEqual(mot["t"], "רְשָׁעִ֣ים")
        lettre = mot["lettres"][0]
        self.assertEqual((lettre["forme"], mot["t"][lettre["debut"]:lettre["fin"]]),
                         ("suspendue", "עִ֣"))

    def test_the_inverted_nun_belongs_to_the_verse_before_it(self):
        versets = self.lire()
        self.assertEqual([extra for *_, extra in versets],
                         [{}, {"nun_inverse": True}, {}])

    def test_a_plain_word_carries_no_letters_field(self):
        _, _, mots, _ = self.lire()[2]
        self.assertNotIn("lettres", mots[0])

    def test_an_unknown_tag_inside_a_word_stops_the_import(self):
        livre = BOOK.replace('<seg type="x-large">ד</seg>',
                             '<seg type="x-nouveau">ד</seg>')
        with tempfile.TemporaryDirectory() as dossier:
            chemin = pathlib.Path(dossier) / "Deut.xml"
            chemin.write_text(livre, encoding="utf-8")
            with self.assertRaises(ValueError):
                importer.lire_hebreu(chemin)


if __name__ == "__main__":
    unittest.main()
