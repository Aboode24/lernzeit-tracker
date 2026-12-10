"""Tests zu formatierung (Anzeige von Werten in der Oberfläche)."""
import unittest
from datetime import date

from src.oberflaeche.formatierung import (
    datum_text_erzeugen,
    fortschritt_prozent_berechnen,
    kennzahl_text_erzeugen,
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


class TestKennzahlText(unittest.TestCase):

    # TC-U-FMT-05 · Issue #74 (Kennzahlen des Dashboards), AC-04.3,
    # AC-04.6: Stunden und Minuten mit „h“; ohne Wert ein Strich
    def test_kennzahl_in_stunden_oder_strich(self):
        faelle = (
            (95, "1:35 h"), (180, "3:00 h"), (0, "0:00 h"),
            (10080, "168:00 h"), (None, "–"),
        )
        for minuten, erwartet in faelle:
            with self.subTest(minuten=minuten):
                self.assertEqual(kennzahl_text_erzeugen(minuten), erwartet)


class TestFortschrittProzent(unittest.TestCase):

    # TC-U-FMT-06 · Issue #74 (Fortschrittsanzeige), E20, VGL-G1 bis
    # G3: kaufmännisch gerundet; unter dem Ziel höchstens 99 und mit
    # Lernzeit mindestens 1; ab dem Ziel der echte Wert
    def test_prozent_mit_grenzwerten(self):
        faelle = (
            (0, 180, 0),        # Ziel, noch keine Lernzeit
            (95, 180, 53),      # Beispiel aus #74: 52,8 → 53
            (90, 180, 50),
            (1, 200, 1),        # 0,5 → 1 (kaufmännisch)
            (3, 200, 2),        # 1,5 → 2
            (1, 10080, 1),      # 0,01 → mindestens 1
            (179, 180, 99),     # 99,4 → 99
            (1799, 1800, 99),   # 99,9 → nicht 100, Ziel nicht erreicht
            (180, 180, 100),    # genau erreicht (E20)
            (200, 180, 111),    # überschritten: echter Wert
            (10080, 60, 16800),
        )
        for lernzeit, ziel, erwartet in faelle:
            with self.subTest(lernzeit=lernzeit, ziel=ziel):
                self.assertEqual(
                    fortschritt_prozent_berechnen(lernzeit, ziel), erwartet
                )
