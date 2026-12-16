"""Épreuves de `reformer-la-graphie.py` — chaque cas est une lettre hébraïque
face à ce qui la rend, avec la règle du §2.9 qui tranche.

    python3 -m unittest scripts/test_reformer_la_graphie.py

Les cas mots-à-mots passent la segmentation à la main (`seg`), comme le
témoin la donnerait : l'épreuve ne dépend pas de `sources/`. Une dernière
classe la vérifie contre le témoin réel, s'il est là.
"""

from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("reformer", HERE / "reformer-la-graphie.py")
R = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(R)


def seg(*pieces, lems=("0",), directional=False):
    """Préfixes à la manière d'OSHB : seg("b", 1) → ((b, 1),)."""
    pairs = tuple((pieces[k], pieces[k + 1]) for k in range(0, len(pieces), 2))
    return R.Prefixes(pieces=pairs, main_lems=frozenset(lems), directional=directional)


def conv(latin, hebrew, prefixes=None, known=True):
    r = R.convert_word(latin, hebrew, prefixes, witness_known=known)
    return r


class TestDemandees(unittest.TestCase):
    """Les cas que la consigne nomme, un par un."""

    def check(self, latin, hebrew, expected, prefixes=None, known=True):
        r = conv(latin, hebrew, prefixes, known)
        self.assertTrue(r.ok, f"{latin} / {hebrew} refusé : {r.signals}")
        self.assertEqual(r.new, expected, f"{latin} / {hebrew} → {r.new} ({r.rules}, {r.signals})")
        return r

    def test_bereshit(self):
        r = self.check("bereshit", "בְּרֵאשִׁית", "be-reʾshit", seg("b", 1))
        self.assertEqual(r.rules, {"prefixe", "alef"})

    def test_vayomer(self):
        # le yod du vav consécutif porte le redoublement du préfixe : il ne s'écrit pas
        r = self.check("vayomer", "וַיֹּאמֶר", "wa-yoʾmer", seg("c", 1))
        self.assertEqual(r.rules, {"prefixe", "vav", "alef"})

    def test_hashamayim(self):
        self.check("hashamayim", "הַשָּׁמַיִם", "ha-shamayim", seg("d", 1))

    def test_hawwah_inchange(self):
        r = self.check("Ḥawwah", "חַוָּה", "Ḥawwah")
        self.assertEqual(r.rules, set())

    def test_davar(self):
        self.check("davar", "דָּבָר", "daḇar")

    def test_shabbat_inchange(self):
        self.check("Shabbat", "שַׁבָּת", "Shabbat")

    def test_vayiqach(self):
        r = self.check("vayiqach", "וַיִּקַּח", "wa-yiqqaḥ", seg("c", 1))
        self.assertEqual(r.rules, {"prefixe", "vav", "gemination", "het"})

    def test_tohu_vavohu(self):
        c = R.Converter(R.Witness(None))
        # sans témoin chargé : on donne la coupe du second mot à la main
        a = conv("tohu", "תֹהוּ")
        b = conv("vavohu", "וָבֹהוּ", seg("c", 1))
        self.assertEqual((a.new, b.new), ("tohu", "wa-ḇohu"))
        del c

    def test_lifnei_inchange(self):
        r = self.check("lifnei", "לִפְנֵי", "lifnei", seg("l", 1, lems=("6440",)))
        self.assertEqual(r.rules, set())

    def test_lakhem_inchange(self):
        # préposition + suffixe : le témoin n'y voit aucun préfixe
        self.check("lakhem", "לָכֶם", "lakhem")

    def test_mipi(self):
        # le noun assimilé de min : le redoublement est celui du préfixe
        self.check("mipi", "מִפִּי", "mi-pi", seg("m", 1))

    def test_erets(self):
        self.check("erets", "אֶרֶץ", "ʾerets")

    def test_ed(self):
        self.check("ed", "עֵד", "ʿed")

    def test_bezeat(self):
        self.check("bezeat", "בְּזֵעַת", "be-zeʿat", seg("b", 1))

    def test_bashamayim(self):
        # l'article absorbé par la préposition : un seul préfixe, et son redoublement tombe
        self.check("bashamayim", "בַּשָּׁמַיִם", "ba-shamayim", seg("bd", 1))

    def test_david(self):
        self.check("David", "דָּוִד", "Dawid")

    def test_avraham(self):
        self.check("Avraham", "אַבְרָהָם", "ʾAḇraham")

    def test_bara_dagesh_doux_initial(self):
        self.check("bara", "בָּרָא", "baraʾ")


class TestPieges(unittest.TestCase):
    """Les cas où une règle juste peut produire une faute."""

    def check(self, latin, hebrew, expected, prefixes=None, known=True):
        r = conv(latin, hebrew, prefixes, known)
        self.assertTrue(r.ok, f"{latin} / {hebrew} refusé : {r.signals}")
        self.assertEqual(r.new, expected)
        return r

    def test_holam_male_n_est_pas_un_vav(self):
        # טוֹב : le ו porte le holam de la consonne d'avant — le v est le ב
        self.check("tov", "טוֹב", "toḇ")
        self.check("kavod", "כָּבוֹד", "kaḇod")

    def test_shuruq_n_est_pas_un_vav(self):
        self.check("teshuvah", "תְּשׁוּבָה", "teshuḇah")

    def test_vav_et_bet_dans_le_meme_mot(self):
        # וַיְבָרֶךְ : le premier v est un ו, le second un ב
        self.check("vayevarekh", "וַיְבָרֶךְ", "wa-yeḇarekh", seg("c", 1))

    def test_vav_final_apres_yod(self):
        # עָלָיו : le yod est muet, le vav est une consonne
        self.check("alav", "עָלָיו", "ʿalaw")

    def test_alef_muet_au_milieu(self):
        self.check("rosh", "רֹאשׁ", "roʾsh")
        self.check("Yeḥezqel", "יְחֶזְקֵאל", "Yeḥezqeʾl")

    def test_alef_muet_final(self):
        self.check("lo", "לֹא", "loʾ")

    def test_alef_entre_deux_voyelles(self):
        self.check("meod", "מְאֹד", "meʾod")

    def test_patah_furtif(self):
        self.check("ruach", "רוּחַ", "ruaḥ")
        self.check("zera", "זֶרַע", "zeraʿ")

    def test_marque_deja_juste_ne_bouge_pas(self):
        r = self.check("ʾElohim", "אֱלֹהִים", "ʾElohim")
        self.assertEqual(r.rules, set())

    def test_apostrophe_devient_demi_anneau(self):
        self.check("Na'amah", "נַעֲמָה", "Naʿamah")

    def test_dagesh_doux_apres_syllabe_fermee(self):
        # מִשְׁפָּט : le pe suit un shva quiescent, son dagesh est doux
        r = self.check("mishpat", "מִשְׁפָּט", "mishpat")
        self.assertEqual(r.rules, set())

    def test_dagesh_fort_apres_voyelle(self):
        self.check("tsadiq", "צַדִּיק", "tsaddiq")
        self.check("gibor", "גִּבֹּר", "gibbor")

    def test_shin_double(self):
        self.check("ʾishah", "אִשָּׁה", "ʾishshah")

    def test_redoublement_d_article_ecrit_est_retire(self):
        r = self.check("hassadeh", "הַשָּׂדֶה", "ha-sadeh", seg("d", 1))
        self.assertIn("gemination_prefixe", r.rules)

    def test_trait_d_union_deja_pose(self):
        r = self.check("ha-ʾAdam", "הָאָדָם", "ha-ʾAdam", seg("d", 1))
        self.assertEqual(r.rules, set())

    def test_deux_prefixes(self):
        self.check("ukheetsem", "וּכְעֶצֶם", "u-khe-ʿetsem", seg("c", 1, "k", 1))

    def test_conjonction_et_article(self):
        self.check("vehaarets", "וְהָאָרֶץ", "we-ha-ʾarets", seg("c", 1, "d", 1))

    def test_article_non_translittere(self):
        # les ethnonymes : le français porte l'article, l'hébreu le sien (§2.9)
        r = self.check("Ḥiwwi", "הַחִוִּי", "Ḥiwwi", seg("d", 1))
        self.assertIn("prefixe_non_translittere", [s for s, _ in r.signals])

    def test_prefixes_composes_d_un_bloc(self):
        # décision du 16 décembre : lemaʿan, liqraʾt, leḇad, mittokh, meʿal…
        self.check("lemaʿan", "לְמַעַן", "lemaʿan", seg("l", 1, lems=("4616",)))
        self.check("levad", "לְבַד", "leḇad", seg("l", 1, lems=("905",)))
        self.check("mitokh", "מִתּוֹךְ", "mittokh", seg("m", 1, lems=("8432",)))
        self.check("meʿal", "מֵעַל", "meʿal", seg("m", 1, lems=("5921 a",)))

    def test_ha_interrogatif(self):
        self.check("hagam", "הֲגַם", "ha-gam", seg("i", 1))
        self.check("halo", "הֲלֹא", "ha-loʾ", seg("i", 1))

    def test_shin_double_shsh(self):
        self.check("ʾishah", "אִשָּׁה", "ʾishshah")

    def test_tsade_double_tts(self):
        # c'est la fermeture [t] qui se tient dans l'affriquée
        self.check("ʿitsavon", "עִצָּבוֹן", "ʿittsaḇon")
        self.check("matsah", "מַצָּה", "mattsah")

    def test_trait_d_union_hors_prefixe_retire(self):
        # מִמֶּנָּה : préposition + suffixe, un seul bloc ; le noun est géminé
        self.check("mi-mennah", "מִמֶּנָּה", "mimmennah")

    def test_mimmenni(self):
        self.check("mimeni", "מִמֶּנִּי", "mimmenni")

    def test_lefanai_reste_d_un_bloc(self):
        self.check("lefanai", "לְפָנַי", "lefanai", seg("l", 1, lems=("6440",)))

    def test_he_mater_final_reste(self):
        r = self.check("Sarah", "שָׂרָה", "Sarah")
        self.assertEqual(r.rules, set())

    def test_he_final_absent_ajoute_comme_faute(self):
        # §2.9 : le he final se rend h ; l'oubli est une faute antérieure
        r = self.check("Moshe", "מֹשֶׁה", "Mosheh")
        self.assertEqual(r.rules, {"faute_preexistante"})

    def test_he_final_jamais_ajoute_dans_une_prononciation(self):
        r = R.convert_word("ge-vou-ra", "גְּבוּרָה", pron=True)
        self.assertEqual(r.new, "ge-ḇou-ra")

    def test_le_nom(self):
        r = self.check("YHWH", "יְהוָה", "YHWH")
        self.assertEqual(r.rules, set())

    def test_nom_avec_prefixe(self):
        self.check("laYHWH", "לַיהוָה", "la-YHWH", seg("l", 1))

    def test_khaf_spirant_reste(self):
        self.check("melekh", "מֶלֶךְ", "melekh")

    def test_kaf_et_pe_suivent_le_point(self):
        # décision du 16 décembre : comme le bet, l'état du verset cité
        self.check("khol", "כֹּל", "kol")
        self.check("kaved", "כָבֵד", "khaḇed")
        self.check("Parʿoh", "פַרְעֹה", "Farʿoh")
        self.check("hifared", "הִפָּרֶד", "hippared")
        self.check("nakar", "נָכַר", "nakhar")

    def test_capitale_conservee(self):
        self.check("Chanokh", "חֲנוֹךְ", "Ḥanokh")
        self.check("Bavel", "בָּבֶל", "Baḇel")

    def test_vav_consonne_avec_holam(self):
        # עָוֹן : le ו porte sa propre voyelle, il est consonne
        self.check("avon", "עָוֹן", "ʿawon")

    def test_mot_absent_du_temoin_sans_trait_d_union(self):
        r = conv("ladeveq", "לַדֶּבֶק", None, known=False)
        self.assertEqual(r.new, "ladeḇeq")
        names = [s for s, _ in r.signals]
        self.assertIn("segmentation_inconnue", names)

    def test_gemination_en_tete_sans_morphologie(self):
        # sans témoin, le dagesh du dalet peut être celui de l'article : on ne double pas
        r = conv("ladeveq", "לַדֶּבֶק", None, known=False)
        self.assertNotIn("dd", r.new)

    def test_arameen_non_vocalise(self):
        r = conv("chelmin", "חלמין", None, known=False)
        self.assertTrue(r.ok)
        self.assertEqual(r.new, "ḥelmin")

    def test_alignement_impossible_refuse(self):
        r = conv("shalom", "אֱלֹהִים")
        self.assertFalse(r.ok)
        self.assertEqual(r.new, "shalom")


class TestPhrase(unittest.TestCase):
    def setUp(self):
        self.c = R.Converter(R.Witness(None))

    def test_maqqef(self):
        pr = self.c.phrase("ad olam", "עַד־עוֹלָם")
        self.assertEqual(pr.new, "ʿad-ʿolam")
        self.assertIn("maqqef", pr.rules)

    def test_trait_d_union_latin_deja_present(self):
        pr = self.c.phrase("ʾet-YHWH", "אֶת־יְהוָה")
        self.assertEqual(pr.new, "ʾet-YHWH")

    def test_grec_ignore(self):
        pr = self.c.phrase("qahal", "קָהָל | *ekklêsia* / ἐκκλησία")
        self.assertEqual(pr.new, "qahal")

    def test_latin_dans_l_hebreu_refuse(self):
        pr = self.c.phrase("wayashev", "וַיַּשֵּׁב otam")
        self.assertFalse(pr.ok)


class TestSlug(unittest.TestCase):
    """La clé de jointure doit être celle de l'app, à la lettre."""

    def test_lettres_savantes_gardees(self):
        self.assertEqual(R.slugify("daḇar"), "daḇar")
        self.assertEqual(R.slugify("Ḥawwah"), "ḥawwah")
        self.assertEqual(R.slugify("ʾishshah"), "ʾishshah")

    def test_apostrophe_tombe_demi_anneau_reste(self):
        self.assertEqual(R.slugify("Na'amah"), "naamah")
        self.assertEqual(R.slugify("malʾakh"), "malʾakh")

    def test_composes(self):
        self.assertEqual(R.slugify("basar ʾeḥad"), "basar-ʾeḥad")
        self.assertEqual(R.slugify("Ur Kasdim"), "ur-kasdim")


class TestScanner(unittest.TestCase):
    def test_zones(self):
        line = "Le **ḥesed** de [[Noaḥ|Noach]] *[de *nacham* (*nacham* / נָחַם)]* et ***Elohim** / x*"
        kinds = [(s.kind, line[s.start:s.end]) for s in R.scan_inline(line)]
        self.assertIn(("gras", "ḥesed"), kinds)
        self.assertIn(("lien_cible", "Noaḥ"), kinds)
        self.assertIn(("lien_libelle", "Noach"), kinds)
        self.assertIn(("italique", "nacham"), kinds)
        self.assertIn(("niveau3", "nacham"), kinds)
        self.assertIn(("gras", "Elohim"), kinds)


class TestTable(unittest.TestCase):
    """Les formes sans hébreu : la table décide, ou elle signale."""

    def setUp(self):
        t = R.Table()
        t.add("tov", "toḇ", "n3", {"bet"}, hebrew="טוֹב")
        t.add("bayit", "ḇayit", "n3 (après voyelle)", {"bet"}, hebrew="בָיִת")
        t.add("bayit", "bayit", "Source", set(), decl=True, hebrew="בַּיִת")
        t.add("lo", "loʾ", "n3", {"alef"}, hebrew="לֹא")
        t.add("lo", "lo", "n3", set(), hebrew="לוֹ")
        t.add("ʿolam", "ʿolam", "n3", set(), hebrew="עוֹלָם")
        t.add("ʿad", "ʿad", "n3", set(), hebrew="עַד")
        t.add("behemah", "behemah", "Source", set(), decl=True, hebrew="בְּהֵמָה")
        t.add("meʾod", "meʾod", "n3", set(), hebrew="מְאֹד")
        t.finalize()
        self.t = t

    def test_declaration_l_emporte(self):
        # le verset cité dit ḇ, la fiche dit b : la déclaration porte le mot
        self.assertEqual(self.t.resolve("bayit")[0], "bayit")

    def test_homographe_signale(self):
        # לֹא et לוֹ : deux mots, une graphie — on ne choisit pas
        self.assertEqual(self.t.resolve("lo")[2], "forme_en_conflit")

    def test_capitale_transferee(self):
        self.assertEqual(self.t.resolve("Tov")[0], "Toḇ")

    def test_composition(self):
        self.assertEqual(self.t.resolve("ʿad-ʿolam")[0], "ʿad-ʿolam")
        self.assertEqual(self.t.resolve("tov meʾod")[0], "toḇ meʾod")

    def test_forme_prefixee_jamais_composee(self):
        # « u-va-YHWH » : וּבַיהוָה porte un bet ; sans l'hébreu du tout, on signale
        self.assertEqual(self.t.resolve("ha-behemah")[2], "forme_prefixee_sans_hebreu")
        self.assertEqual(self.t.resolve("u-va-YHWH")[2], "forme_prefixee_sans_hebreu")

    def test_bet_apres_un_mot_refuse(self):
        # après une voyelle, l'hébreu l'écrirait sans dagesh : la table ne sait pas
        self.assertEqual(self.t.resolve("tov bayit")[2], "composition_sur_un_bet")

    def test_inconnue(self):
        self.assertEqual(self.t.resolve("neviʾim")[2], "forme_inconnue")


class TestCasse(unittest.TestCase):
    def test_prefixe_en_minuscule_dans_un_titre(self):
        c = R.Converter(R.Witness(None))
        orig = c.word

        def word(latin, hebrew, lemma=False, pron=False):
            if hebrew == "הַשִּׁירִים":
                return R.convert_word(latin, hebrew, seg("d", 1))
            return orig(latin, hebrew, lemma, pron)

        c.word = word
        self.assertEqual(c.phrase("Shir Hashirim", "שִׁיר הַשִּׁירִים").new, "Shir ha-Shirim")

    def test_prefixe_capital_quand_il_ouvre(self):
        r = R.convert_word("Bereshit", "בְּרֵאשִׁית", seg("b", 1))
        self.assertEqual(r.new, "Be-reʾshit")


class TestCasseGardee(unittest.TestCase):
    """La passe ne change aucune majuscule d'un intraduisible (consigne du 16 décembre)."""

    def test_casse_reportee_morceau_par_morceau(self):
        self.assertEqual(R._transfer_case("ha-Elohim", "ha-ʾelohim"), "ha-ʾElohim")
        self.assertEqual(R._transfer_case("Ruach ha-Qodesh", "ruaḥ ha-qodesh"), "Ruaḥ ha-Qodesh")

    def test_casse_de_la_premiere_lettre_sinon(self):
        # les morceaux ne se correspondent pas : seule la première lettre suit
        self.assertEqual(R._transfer_case("Haʿetz", "ha-ʿetz"), "Ha-ʿetz")


class TestProsodie(unittest.TestCase):
    """Les syllabes de prononciation : mêmes lettres, coupures déplacées au besoin."""

    def test_gemination_partagee(self):
        self.assertEqual(R._move_gemination("ʾi-shshah"), "ʾish-shah")
        self.assertEqual(R._move_gemination("ʿi-ttsaḇon"), "ʿit-tsaḇon")

    def test_casse_par_syllabe(self):
        self.assertEqual(R._syllable_case("VAR", "ḇar"), "ḆAR")
        self.assertEqual(R._syllable_case("da", "da"), "da")


class TestCoupeDuLatin(unittest.TestCase):
    def test_trait_d_union_verifie_sur_la_lettre(self):
        p = R.latin_declared_prefix("ha-Romiyim", "הָרוֹמִיִּים")
        self.assertEqual(p.pieces, (("d", 1),))
        # « ha- » devant un mot qui ne commence pas par un he : pas de coupe
        self.assertIsNone(R.latin_declared_prefix("ha-Romiyim", "רוֹמִיִּים"))

    def test_gemination_apres_l_article_declare(self):
        r = R.convert_word("ha-Romiyim", "הָרוֹמִיִּים",
                           R.latin_declared_prefix("ha-Romiyim", "הָרוֹמִיִּים"))
        self.assertEqual(r.new, "ha-Romiyyim")


class TestApplication(unittest.TestCase):
    """`apply` sur un vault synthétique, dans un dossier temporaire."""

    def setUp(self):
        import json
        import tempfile
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        (root / "lexique").mkdir()
        (root / "lexique" / "davar.md").write_text("# Davar\n", encoding="utf-8")
        (root / "a.md").write_text("Le **davar** et (*vayomer* / וַיֹּאמֶר).\n", encoding="utf-8")
        self.root, self.rapport = root, root / "rapport"
        self.rapport.mkdir()
        mods = [
            {"fichier": "a.md", "ligne": 1, "col": 5, "avant": "davar", "apres": "daḇar",
             "regle": "bet", "regles": ["bet"], "hebreu": "דָּבָר", "contexte": "gras"},
            {"fichier": "a.md", "ligne": 1, "col": 18, "avant": "vayomer", "apres": "wa-yoʾmer",
             "regle": "alef+prefixe+vav", "regles": ["alef", "prefixe", "vav"],
             "hebreu": "וַיֹּאמֶר", "contexte": "niveau3"},
        ]
        (self.rapport / "modifications.json").write_text(
            json.dumps({"schema": 1, "modifications": mods}, ensure_ascii=False), encoding="utf-8")
        (self.rapport / "renommages-fiches.json").write_text(json.dumps(
            {"schema": 1, "renommages": [{"ancienne": "davar", "nouvelle": "daḇar", "collision": False}],
             "collisions": []}, ensure_ascii=False), encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_rejoue_a_l_identique(self):
        self.assertEqual(R.apply(self.root, self.rapport, set()), 0)
        self.assertEqual((self.root / "a.md").read_text(encoding="utf-8"),
                         "Le **daḇar** et (*wa-yoʾmer* / וַיֹּאמֶר).\n")
        self.assertTrue((self.root / "lexique" / "daḇar.md").exists())

    def test_exclure_une_regle(self):
        R.apply(self.root, self.rapport, {"prefixe"})
        self.assertIn("(*vayomer*", (self.root / "a.md").read_text(encoding="utf-8"))

    def test_refuse_une_ligne_changee(self):
        # le fichier entier est laissé : on n'applique pas la moitié d'une ligne
        (self.root / "a.md").write_text("Le **dabar** et (*vayomer* / וַיֹּאמֶר).\n", encoding="utf-8")
        self.assertEqual(R.apply(self.root, self.rapport, set()), 1)
        self.assertEqual((self.root / "a.md").read_text(encoding="utf-8"),
                         "Le **dabar** et (*vayomer* / וַיֹּאמֶר).\n")


class TestEssaiSynthetique(unittest.TestCase):
    """Un Essai sur un vault minuscule, sans témoin."""

    def setUp(self):
        import json
        import tempfile
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        (root / "lexique").mkdir()
        (root / "locked").mkdir()
        (root / "CLAUDE.md").write_text("# rien\n", encoding="utf-8")
        (root / "corpus-order.md").write_text("| 07 | *Yehoshua* (Josué) |\n", encoding="utf-8")
        (root / "locked" / "a.md").write_text(
            "de *arav* (עָרַב) — se mêler. *Yehoshua* (יְהוֹשֻׁעַ) ouvre les Neviʾim.\n"
            "de *'alam* (עָלַם), cacher.\n", encoding="utf-8")
        self.corr = root / "corrections.json"
        self.corr.write_text(json.dumps({"niveau3": [], "formes": []}), encoding="utf-8")
        self.root = root

    def tearDown(self):
        self.tmp.cleanup()

    def mods(self):
        e = R.Essai(self.root, R.Witness(None), self.corr)
        e.run()
        return {(m["avant"], m["apres"]): m["regles"] for m in e.mods}

    def test_hebreu_ecrit_a_cote_de_l_italique(self):
        self.assertIn(("arav", "ʿaraḇ"), self.mods())

    def test_titre_de_livre_marque_livre(self):
        m = self.mods()
        self.assertIn(R.BOOK_NAME_RULE, m[("Yehoshua", "Yehoshuaʿ")])

    def test_apostrophe_droite_remplacee(self):
        self.assertIn(("'alam", "ʿalam"), self.mods())


class TestTexteNu(unittest.TestCase):
    """La passe du texte nu, sur un vault minuscule."""

    def setUp(self):
        import json
        import tempfile
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        (root / "lexique").mkdir()
        (root / "locked").mkdir()
        (root / "locked" / "a.md").write_text(
            "La tour de Bavel. Yehoshua passe le fleuve ; voir Yehoshua 3:16.\n"
            "Le **Bavel** et [[Bavel]] ne bougent pas ici.\n"
            "- *Avon (עָוֹן) — la torsion, distincte de *tevah*.*\n"
            "Ce passage garde Bavel.\n", encoding="utf-8")
        self.corr = root / "corrections.json"
        self.corr.write_text(json.dumps({"formes": [], "texte_nu": {
            "paires": [{"ancienne": "Bavel", "nouvelle": "Baḇel", "preuve": "test"},
                       {"ancienne": "Yehoshua", "nouvelle": "Yehoshuaʿ", "preuve": "test",
                        "livre_si_chapitre": True}],
            "exclusions": [{"fichier": "a.md", "ligne": 4, "forme": "Bavel", "raison": "test"}],
            "imbriquees": [{"fichier": "*", "forme": "tevah", "apres": "teḇah", "preuve": "test"}],
            "lignes": [], "formes_balisees": []}}), encoding="utf-8")
        self.root = root

    def tearDown(self):
        self.tmp.cleanup()

    def test_passe(self):
        import json
        e = R.Essai(self.root, R.Witness(None), self.corr)
        R.run_texte_nu(e, json.loads(self.corr.read_text())["texte_nu"])
        got = {(m["ligne"], m["avant"], m["apres"]) for m in e.mods}
        self.assertIn((1, "Bavel", "Baḇel"), got)
        self.assertIn((1, "Yehoshua", "Yehoshuaʿ"), got)
        # le livre suivi d'un chapitre ne bouge pas ; les balises non plus
        self.assertEqual(sum(1 for g in got if g[0] == 1 and g[1] == "Yehoshua"), 1)
        self.assertFalse(any(g[0] == 2 for g in got))
        # la tête de note s'aligne sur son hébreu ; l'italique imbriquée se résout
        self.assertIn((3, "Avon", "ʿAwon"), got)
        self.assertIn((3, "tevah", "teḇah"), got)
        # une exclusion écrite tient
        self.assertFalse(any(g[0] == 4 for g in got))


class TestTemoin(unittest.TestCase):
    """Contre le témoin réel, s'il est là : la coupe vient d'OSHB."""

    def test_resolution_par_strong(self):
        # « neviʾim » n'a pas d'hébreu dans le vault : le Strong 5030 et le
        # squelette נביאים le retrouvent dans le témoin
        new, rules, proof = self.c.by_strong("neviʾim", frozenset({"5030"}))
        self.assertEqual(new, "neḇiʾim")
        self.assertIn("נְבִיאִים", proof)

    def test_u_va_yhwh_par_strong(self):
        new, _, proof = self.c.by_strong("u-va-YHWH", frozenset({"3068"}))
        self.assertEqual(new, "u-ḇa-YHWH")

    def test_bet_initial_de_citation(self):
        # le témoin écrit aussi בֵית après une voyelle ; la citation garde le dagesh
        new, _, _ = self.c.by_strong("beit", frozenset({"1004 b"}))
        self.assertEqual(new, "beit")

    @classmethod
    def setUpClass(cls):
        root = HERE.parent / "sources" / "he-wlc"
        if not root.exists():
            raise unittest.SkipTest("sources/he-wlc absent")
        cls.c = R.Converter(R.Witness(root))

    def w(self, latin, hebrew):
        return self.c.word(latin, hebrew).new

    def test_coupes_du_temoin(self):
        self.assertEqual(self.w("bereshit", "בְּרֵאשִׁית"), "be-reʾshit")
        self.assertEqual(self.w("vayomer", "וַיֹּאמֶר"), "wa-yoʾmer")
        self.assertEqual(self.w("bashamayim", "בַּשָּׁמַיִם"), "ba-shamayim")
        self.assertEqual(self.w("lifnei", "לִפְנֵי"), "lifnei")
        self.assertEqual(self.w("lakhem", "לָכֶם"), "lakhem")
        self.assertEqual(self.w("mipi", "מִפִּי"), "mi-pi")
        self.assertEqual(self.w("bezeat", "בְּזֵעַת"), "be-zeʿat")
        self.assertEqual(self.w("ukheetsem", "וּכְעֶצֶם"), "u-khe-ʿetsem")

    def test_segmentation_experte(self):
        # un mot absent du témoin : la coupe écrite dans corrections-expertes.json
        c = R.Converter(self.c.witness)
        c.expert_seg = {R.hebrew_key("כִּמְצַחֵק"): (("k", 1),)}
        self.assertEqual(c.word("kimtsaḥeq", "כִּמְצַחֵק").new, "ki-mtsaḥeq")

    def test_citation_de_plusieurs_mots_dans_le_temoin_entier(self):
        outs = R.global_phrase_search(self.c, "ʾelleh toledot hashamayim vehaʾarets", 4)
        self.assertEqual(list(outs), ["ʾelleh toledot ha-shamayim we-ha-ʾarets"])

    def test_phrase_du_temoin(self):
        self.assertEqual(self.c.phrase("tohu vavohu", "תֹהוּ וָבֹהוּ").new, "tohu wa-ḇohu")


if __name__ == "__main__":
    unittest.main()
