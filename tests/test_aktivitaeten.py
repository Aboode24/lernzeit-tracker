"""Tests der Prüffunktionen für Dauer und Datum: aktivitaeten."""
import unittest
from datetime import date

from src.logik.aktivitaeten import datum_pruefen, dauer_pruefen

# Festes Datum statt date.today(), damit die Tests an jedem Tag
# gleich laufen (S-3); entspricht „heute“ in AC-02.5 und AC-02.9.
HEUTE = date(2026, 11, 13)


class TestDauerPruefen(unittest.TestCase):

    # TC-U-DAU-01 · AC-03.1 · DAU-G1 (Basis)
    def test_gueltige_dauer(self):
        self.assertEqual(dauer_pruefen("45"), 45)

    # TC-U-DAU-02 · AC-02.11 · DAU-G1
    def test_leerzeichen_am_rand_entfernen(self):
        self.assertEqual(dauer_pruefen(" 45 "), 45)

    # TC-U-DAU-03 · E19 · DAU-G1
    def test_fuehrende_null_erlaubt(self):
        self.assertEqual(dauer_pruefen("045"), 45)

    # TC-U-DAU-04 · AC-02.7, AC-02.3 · Grenzwerte DAU-G1
    def test_gueltige_grenzwerte(self):
        for eingabe, minuten in (
            ("1", 1), ("2", 2), ("1439", 1439), ("1440", 1440)
        ):
            with self.subTest(eingabe=eingabe):
                self.assertEqual(dauer_pruefen(eingabe), minuten)

    # TC-U-DAU-05 · AC-02.2 · DAU-U3, Grenzwert 0
    def test_null_minuten(self):
        with self.assertRaisesRegex(
            ValueError, "zwischen 1 und 1440 Minuten"
        ):
            dauer_pruefen("0")

    # TC-U-DAU-06 · AC-02.4 · DAU-U4, Grenzwert 1441
    def test_1441_minuten(self):
        with self.assertRaisesRegex(
            ValueError, "zwischen 1 und 1440 Minuten"
        ):
            dauer_pruefen("1441")

    # TC-U-DAU-07 · AC-02.2 · DAU-U1
    def test_leere_dauer(self):
        for eingabe in ("", "   "):
            with self.subTest(eingabe=eingabe):
                with self.assertRaisesRegex(
                    ValueError, "Bitte gib eine Dauer"
                ):
                    dauer_pruefen(eingabe)

    # TC-U-DAU-08 · AC-02.2 · DAU-U2a Text
    def test_text(self):
        with self.assertRaisesRegex(ValueError, "ganze Zahl"):
            dauer_pruefen("abc")

    # TC-U-DAU-09 · AC-02.8 · DAU-U2b Dezimalzahl
    def test_dezimalzahl(self):
        for eingabe in ("2,5", "2.5"):
            with self.subTest(eingabe=eingabe):
                with self.assertRaisesRegex(ValueError, "ganze Zahl"):
                    dauer_pruefen(eingabe)

    # TC-U-DAU-10 · AC-02.2 · DAU-U2c Vorzeichen
    def test_vorzeichen(self):
        for eingabe in ("-5", "+45"):
            with self.subTest(eingabe=eingabe):
                with self.assertRaisesRegex(ValueError, "ganze Zahl"):
                    dauer_pruefen(eingabe)

    # TC-U-DAU-11 · E19 · DAU-U2d Trennzeichen
    def test_trennzeichen(self):
        for eingabe in ("1_000", "4 5"):
            with self.subTest(eingabe=eingabe):
                with self.assertRaisesRegex(ValueError, "ganze Zahl"):
                    dauer_pruefen(eingabe)

    # TC-U-DAU-12 · E19 · DAU-U2e andere Ziffernzeichen
    def test_andere_ziffernzeichen(self):
        # Arabisch-indische Ziffern für 45; int() nähme sie an
        with self.assertRaisesRegex(ValueError, "ganze Zahl"):
            dauer_pruefen("٤٥")

    # TC-U-DAU-13 · E19 · DAU-U2f Exponent
    def test_exponent(self):
        with self.assertRaisesRegex(ValueError, "ganze Zahl"):
            dauer_pruefen("1e3")


class TestDatumPruefen(unittest.TestCase):

    # TC-U-DAT-01 · AC-02.9 · DAT-G2, Grenzwert heute
    def test_heute(self):
        self.assertEqual(
            datum_pruefen("13.11.2026", HEUTE), date(2026, 11, 13)
        )

    # TC-U-DAT-02 · AC-02.1 · DAT-G1, Grenzwert gestern
    def test_gestern(self):
        self.assertEqual(
            datum_pruefen("12.11.2026", HEUTE), date(2026, 11, 12)
        )

    # TC-U-DAT-03 · AC-02.5 · DAT-U4, Grenzwert morgen
    def test_morgen(self):
        with self.assertRaisesRegex(ValueError, "Zukunft"):
            datum_pruefen("14.11.2026", HEUTE)

    # TC-U-DAT-04 · E19 · DAT-G1
    def test_leerzeichen_am_rand_entfernen(self):
        self.assertEqual(
            datum_pruefen(" 12.11.2026 ", HEUTE), date(2026, 11, 12)
        )

    # TC-U-DAT-05 · AC-02.10 · DAT-U1
    def test_leeres_datum(self):
        with self.assertRaisesRegex(
            ValueError, r"Bitte gib ein Datum.*TT\.MM\.JJJJ"
        ):
            datum_pruefen("", HEUTE)

    # TC-U-DAT-06 · AC-02.10 · DAT-U2
    def test_falsches_format_aus_ac(self):
        for eingabe in ("2026-11-12", "1.2.2026"):
            with self.subTest(eingabe=eingabe):
                with self.assertRaisesRegex(
                    ValueError, r"Format TT\.MM\.JJJJ"
                ):
                    datum_pruefen(eingabe, HEUTE)

    # TC-U-DAT-07 · E18 · DAT-U2
    def test_weitere_falsche_formate(self):
        for eingabe in ("12.11.26", "12/11/2026", "heute"):
            with self.subTest(eingabe=eingabe):
                with self.assertRaisesRegex(
                    ValueError, r"Format TT\.MM\.JJJJ"
                ):
                    datum_pruefen(eingabe, HEUTE)

    # TC-U-DAT-08 · AC-02.10 · DAT-U3
    def test_tag_gibt_es_nicht(self):
        with self.assertRaisesRegex(
            ValueError, r"gibt es nicht.*TT\.MM\.JJJJ"
        ):
            datum_pruefen("31.02.2026", HEUTE)

    # TC-U-DAT-09 · E18 · DAT-U3, Grenzwerte Kalender
    def test_weitere_ungueltige_tage(self):
        for eingabe in (
            "29.02.2026", "31.09.2026", "00.11.2026", "12.13.2026"
        ):
            with self.subTest(eingabe=eingabe):
                with self.assertRaisesRegex(
                    ValueError, "gibt es nicht"
                ):
                    datum_pruefen(eingabe, HEUTE)

    # TC-U-DAT-10 · E18 · DAT-G1, Grenzwerte Kalender
    def test_gueltige_kalendertage(self):
        for eingabe, erwartet in (
            ("28.02.2026", date(2026, 2, 28)),
            ("29.02.2024", date(2024, 2, 29)),
            ("30.09.2026", date(2026, 9, 30)),
        ):
            with self.subTest(eingabe=eingabe):
                self.assertEqual(
                    datum_pruefen(eingabe, HEUTE), erwartet
                )
