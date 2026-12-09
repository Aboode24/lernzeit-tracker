"""Tests zu dialoge (Meldungsfenster der Oberfläche)."""
import unittest
from unittest import mock

from src.oberflaeche import dialoge


class TestMeldungZeigen(unittest.TestCase):

    # TC-I-OBF-24 · AC-01.2, AC-02.2 (Meldung wird angezeigt)
    def test_zeigt_text_als_fehlermeldung(self):
        with mock.patch(
            "src.oberflaeche.dialoge.messagebox.showerror"
        ) as fenster:
            dialoge.meldung_zeigen("Bitte gib einen Modulnamen ein.")

        fenster.assert_called_once_with(
            title="Lernzeit-Tracker",
            message="Bitte gib einen Modulnamen ein.",
        )
