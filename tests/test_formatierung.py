"""Tests zu formatierung (Anzeige von Werten in der Oberfläche)."""
import unittest
from datetime import date

from src.oberflaeche.formatierung import datum_text_erzeugen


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
