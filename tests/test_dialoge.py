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


class TestLoeschenBestaetigen(unittest.TestCase):

    # TC-I-OBF-51 · E17, REQ-07 (Issue #26): Ja/Nein-Fenster, „Nein“
    # ist vorgewählt; das Ergebnis wird unverändert zurückgegeben
    def test_ja_nein_fenster(self):
        for antwort in (True, False):
            with self.subTest(antwort=antwort):
                with mock.patch(
                    "src.oberflaeche.dialoge.messagebox.askyesno",
                    return_value=antwort,
                ) as fenster:
                    ergebnis = dialoge.loeschen_bestaetigen(
                        "Soll das Wochenziel wirklich gelöscht werden?"
                    )

                self.assertIs(ergebnis, antwort)
                fenster.assert_called_once_with(
                    title="Lernzeit-Tracker",
                    message="Soll das Wochenziel wirklich gelöscht werden?",
                    icon="warning",
                    default="no",
                )
