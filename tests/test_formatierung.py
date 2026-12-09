"""Tests zu formatierung (Anzeige von Werten in der Oberfläche)."""
import unittest
from datetime import date

from src.oberflaeche.formatierung import (
    datum_text_erzeugen,
    stunden_text_erzeugen,
    woche_text_erzeugen,
    ziel_text_erzeugen,
)


class TestDatumText(unittest.TestCase):

    # TC-U-FMT-02 · E18
    def test_format_tt_mm_jjjj(self):
        faelle = (
            (date(2026, 11, 12), "12.11.2026"),
            (date(2026, 2, 1), "01.02.2026"),
        )
        for datum, erwartet in faelle:
            with self.subTest(datum=datum):
                self.assertEqual(datum_text_erzeugen(datum), erwartet)


class TestStundenText(unittest.TestCase):

    # TC-U-FMT-01 · AC-04.3, AC-04.15, AC-04.17 (Issue #26)
    def test_minuten_als_stunden_und_minuten(self):
        faelle = (
            (75, "1:15"), (105, "1:45"), (180, "3:00"), (0, "0:00"),
            (59, "0:59"), (60, "1:00"), (10080, "168:00"),
        )
        for minuten, erwartet in faelle:
            with self.subTest(minuten=minuten):
                self.assertEqual(stunden_text_erzeugen(minuten), erwartet)


class TestZielText(unittest.TestCase):

    # TC-U-FMT-03 · AC-04.1, AC-04.16, AC-04.17 (Issue #26): Einzahl
    # nur bei 1 Stunde
    def test_ganze_stunden(self):
        faelle = (
            (1, "1 Stunde"), (2, "2 Stunden"), (20, "20 Stunden"),
            (168, "168 Stunden"),
        )
        for stunden, erwartet in faelle:
            with self.subTest(stunden=stunden):
                self.assertEqual(ziel_text_erzeugen(stunden), erwartet)


class TestWocheText(unittest.TestCase):

    # TC-U-FMT-04 · E10, E11, AC-05.6 (Issue #26): KW und Datumsbereich
    def test_kw_und_datumsbereich(self):
        faelle = (
            (46, date(2026, 11, 9), date(2026, 11, 15),
             "KW 46: 09.11.2026 – 15.11.2026"),
            (53, date(2026, 12, 28), date(2027, 1, 3),
             "KW 53: 28.12.2026 – 03.01.2027"),
            (1, date(2027, 1, 4), date(2027, 1, 10),
             "KW 1: 04.01.2027 – 10.01.2027"),
        )
        for kw_nummer, montag, sonntag, erwartet in faelle:
            with self.subTest(kw=kw_nummer):
                self.assertEqual(
                    woche_text_erzeugen(kw_nummer, montag, sonntag), erwartet
                )
