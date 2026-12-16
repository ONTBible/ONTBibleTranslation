"""Épreuves du relevé des blancs du scribe, sur un livre de papier."""
import importlib.util
import pathlib
import tempfile
import unittest

SCRIPT = pathlib.Path(__file__).with_name("import-scribal-breaks.py")
spec = importlib.util.spec_from_file_location("scribal_breaks", SCRIPT)
scribal_breaks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scribal_breaks)

OSIS = "http://www.bibletechnologies.net/2003/OSIS/namespace"
BOOK = f"""<?xml version="1.0" encoding="utf-8"?>
<osis xmlns="{OSIS}"><osisText><div type="book" osisID="Gen">
<chapter osisID="Gen.1">
<verse osisID="Gen.1.1"><w>a</w><w>b</w><seg type="x-sof-pasuq">׃</seg></verse>
<verse osisID="Gen.1.2"><w>c</w><seg type="x-sof-pasuq">׃</seg><seg type="x-pe">פ</seg></verse>
<verse osisID="Gen.1.3"><w>d</w><w>e</w><seg type="x-samekh">ס</seg><w>f</w></verse>
</chapter></div></osisText></osis>
"""


class ScribalBreaks(unittest.TestCase):
    def scan(self):
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "Gen.xml"
            path.write_text(BOOK, encoding="utf-8")
            return scribal_breaks.scan_book(path)

    def test_a_break_at_the_end_of_a_verse(self):
        first = self.scan()[0]
        self.assertEqual((first["c"], first["v"], first["kind"]), (1, 2, "pe"))
        self.assertEqual(first["words_before"], first["verse_words"])

    def test_a_break_inside_a_verse_keeps_its_place(self):
        # Le cas de 1 Ch 1:34 : le blanc tombe avant la fin du verset.
        second = self.scan()[1]
        self.assertEqual((second["v"], second["kind"]), (3, "samekh"))
        self.assertEqual((second["words_before"], second["verse_words"]), (2, 3))

    def test_other_segments_are_not_breaks(self):
        # Le sof pasuq est un seg aussi ; il ne doit rien produire.
        self.assertEqual(len(self.scan()), 2)


if __name__ == "__main__":
    unittest.main()
