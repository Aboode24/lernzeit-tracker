"""Tests der Kalenderwochen-Funktionen: kalenderwoche."""
import unittest
from datetime import date

from src.logik.kalenderwoche import (
    kalenderwoche_bestimmen,
    woche_wechseln,
    wochenbeginn_bestimmen,
)


class TestWochenbeginn(unittest.TestCase):

    # TC-U-KW-01 · AC-05.3 · Montag, Freitag, Sonntag derselben Woche
    def test_tage_einer_woche(self):
        for datum in (
            date(2026, 11, 9), date(2026, 11, 13), date(2026, 11, 15)
        ):
            with self.subTest(datum=datum):
                self.assertEqual(
                    wochenbeginn_bestimmen(datum), date(2026, 11, 9)
                )

    # TC-U-KW-02 · AC-05.3 · Grenzwert: Montag nach dem Sonntag
    def test_montag_beginnt_neue_woche(self):
        self.assertEqual(
            wochenbeginn_bestimmen(date(2026, 11, 16)),
            date(2026, 11, 16)
        )

    # TC-U-KW-03 · AC-05.6 · Jahreswechsel
    def test_woche_ueber_jahreswechsel(self):
        for datum in (date(2026, 12, 31), date(2027, 1, 3)):
            with self.subTest(datum=datum):
                self.assertEqual(
                    wochenbeginn_bestimmen(datum), date(2026, 12, 28)
                )


class TestWocheWechseln(unittest.TestCase):

    # TC-U-KW-04 · AC-05.7 · vor und zurück über den Jahreswechsel
    def test_wechsel_ueber_jahreswechsel(self):
        naechste = woche_wechseln(date(2026, 12, 28), 1)
        self.assertEqual(naechste, date(2027, 1, 4))
        self.assertEqual(woche_wechseln(naechste, -2), date(2026, 12, 21))


class TestKalenderwoche(unittest.TestCase):

    # TC-U-KW-05 · AC-05.6, AC-05.7, E10 · KW 53, KW 1, KW 49
    def test_kw_nach_iso_8601(self):
        for montag, erwartet in (
            (date(2026, 12, 28), (2026, 53)),
            (date(2027, 1, 4), (2027, 1)),
            (date(2026, 11, 30), (2026, 49)),
        ):
            with self.subTest(montag=montag):
                self.assertEqual(
                    kalenderwoche_bestimmen(montag), erwartet
                )


class TestErgaenzteGrenzfaelle(unittest.TestCase):
    """Mit #51 ergänzte Testfälle (im Testkonzept markiert)."""

    # TC-U-KW-06 · AC-04.9 · Start am Montag 07.12.2026 zeigt KW 50
    def test_start_am_07_12_2026(self):
        montag = wochenbeginn_bestimmen(date(2026, 12, 7))
        self.assertEqual(montag, date(2026, 12, 7))
        self.assertEqual(kalenderwoche_bestimmen(montag), (2026, 50))

    # TC-U-KW-07 · AC-05.7, E10 · KW 52 vor der KW 53
    def test_kw_52(self):
        self.assertEqual(
            kalenderwoche_bestimmen(date(2026, 12, 21)), (2026, 52)
        )

    # TC-U-KW-08 · E10 · Monatswechsel, Schaltjahr, 31.12. in KW 1
    def test_weitere_wochengrenzen(self):
        # Samstag 31.10.2026: Die Woche begann im Oktober
        self.assertEqual(
            wochenbeginn_bestimmen(date(2026, 10, 31)),
            date(2026, 10, 26)
        )
        # Schalttag Do 29.02.2024 und Wechsel über das Monatsende
        self.assertEqual(
            wochenbeginn_bestimmen(date(2024, 2, 29)), date(2024, 2, 26)
        )
        self.assertEqual(
            woche_wechseln(date(2024, 2, 26), 1), date(2024, 3, 4)
        )
        # Di 31.12.2024 gehört nach ISO 8601 zur KW 1 des Jahres 2025
        montag = wochenbeginn_bestimmen(date(2024, 12, 31))
        self.assertEqual(montag, date(2024, 12, 30))
        self.assertEqual(kalenderwoche_bestimmen(montag), (2025, 1))
