"""Oberflächentests zu Hauptfenster (Issue #25)."""
import unittest
from unittest import mock

from src.oberflaeche.hauptfenster import Hauptfenster
from tests.oberflaeche_hilfen import (
    HEUTE,
    dienste_aufbauen,
    eingeben,
    meldung_abfangen,
    widget_finden,
    wurzel_erzeugen,
)


class TestHauptfenster(unittest.TestCase):

    def setUp(self):
        self.wurzel = wurzel_erzeugen(self)
        dienste_aufbauen(self)
        self.meldung = meldung_abfangen(self)

    def _fenster_erzeugen(self):
        return Hauptfenster(
            self.wurzel,
            self.modul_service,
            self.aktivitaet_service,
            lambda: HEUTE,
        )

    # TC-I-OBF-19 · Issue #25: Fenster mit Bereichen für Aktivitäten
    # und Module
    def test_fenster_aufbau(self):
        self._fenster_erzeugen()

        self.assertEqual(self.wurzel.title(), "Lernzeit-Tracker")
        breite, hoehe = self.wurzel.minsize()
        self.assertGreater(breite, 0)
        self.assertGreater(hoehe, 0)
        bereiche = widget_finden(self.wurzel, "bereiche")
        self.assertEqual(
            [bereiche.tab(tab, "text") for tab in bereiche.tabs()],
            ["Aktivität eintragen", "Module"],
        )
        # Start im Bereich zum Eintragen (NFR-01: wenige Schritte)
        self.assertEqual(bereiche.index("current"), 0)

    # TC-I-OBF-20 · AC-01.1: neues Modul ist bei einer Lernaktivität
    # auswählbar
    def test_neues_modul_in_modulauswahl(self):
        self._fenster_erzeugen()

        eingeben(widget_finden(self.wurzel, "name_eingabe"), "Mathematik")
        widget_finden(self.wurzel, "anlegen_knopf").invoke()

        self.assertEqual(
            tuple(widget_finden(self.wurzel, "modul_auswahl").cget("values")),
            ("Mathematik",),
        )

    # TC-I-OBF-21 · Issue #25: starten öffnet die Ereignisschleife
    def test_starten(self):
        fenster = self._fenster_erzeugen()

        with mock.patch.object(self.wurzel, "mainloop") as schleife:
            fenster.starten()

        schleife.assert_called_once_with()
