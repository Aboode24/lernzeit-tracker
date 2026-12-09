"""Tests zum Startmodul main (S-5, S-7, Issues #25 und #26)."""
import sqlite3
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest import mock

from src import main as startmodul
from src.logik.aktivitaeten import AktivitaetService
from src.logik.module import ModulService
from src.logik.wochenauswertung import WochenuebersichtService
from src.logik.wochenziele import WochenzielService
from src.speicherung.datenbank import verbindung_oeffnen

TABELLEN_SQL = "SELECT name FROM sqlite_master WHERE type = 'table'"


class TestMain(unittest.TestCase):

    def setUp(self):
        # Eigener Ordner statt Projektordner: Tests dürfen die echte
        # lernzeit.db weder anlegen noch ändern (Coding-Standard 10).
        ordner = tempfile.TemporaryDirectory()
        self.addCleanup(ordner.cleanup)
        self.ordner = Path(ordner.name)
        self.verbindungen = []

        def oeffnen(dateipfad):
            verbindung = verbindung_oeffnen(dateipfad)
            self.verbindungen.append(verbindung)
            return verbindung

        for ziel, ersatz in (
            ("src.main.PROJEKTORDNER", self.ordner),
            ("src.main.verbindung_oeffnen", mock.Mock(side_effect=oeffnen)),
            ("src.main.Tk", mock.Mock()),
            ("src.main.Hauptfenster", mock.Mock()),
        ):
            patcher = mock.patch(ziel, ersatz)
            patcher.start()
            self.addCleanup(patcher.stop)

    def _ist_geschlossen(self, verbindung):
        try:
            verbindung.execute("SELECT 1")
        except sqlite3.ProgrammingError:
            return True
        return False

    # TC-I-OBF-22 · S-5, S-7, AC-06.2 · Issue #25: main startet das
    # Fenster. *Seit #26:* mit allen vier Services
    def test_start_baut_anwendung_zusammen(self):
        startmodul.main()

        datei = self.ordner / startmodul.DATENBANKDATEI
        startmodul.verbindung_oeffnen.assert_called_once_with(str(datei))
        self.assertEqual(startmodul.DATENBANKDATEI, "lernzeit.db")

        fenster_klasse = startmodul.Hauptfenster
        fenster_klasse.assert_called_once()
        (wurzel, modul_service, aktivitaet_service, wochenziel_service,
         wochenuebersicht_service, heute_liefern) = (
            fenster_klasse.call_args.args
        )
        self.assertIs(wurzel, startmodul.Tk.return_value)
        self.assertIsInstance(modul_service, ModulService)
        self.assertIsInstance(aktivitaet_service, AktivitaetService)
        self.assertIsInstance(wochenziel_service, WochenzielService)
        self.assertIsInstance(
            wochenuebersicht_service, WochenuebersichtService
        )
        # date.today erzeugt bei jedem Zugriff ein neues Methodenobjekt;
        # deshalb Vergleich mit == statt is.
        self.assertEqual(heute_liefern, date.today)
        fenster_klasse.return_value.starten.assert_called_once_with()

        # Tabellen angelegt, Verbindung nach dem Schließen zu
        self.assertTrue(self._ist_geschlossen(self.verbindungen[0]))
        with sqlite3.connect(str(datei)) as pruefung:
            tabellen = {
                zeile[0] for zeile in pruefung.execute(TABELLEN_SQL)
            }
        pruefung.close()
        self.assertEqual(tabellen, {"modul", "aktivitaet", "wochenziel"})

    # TC-I-OBF-23 · REQ-06: Verbindung wird auch bei einem Fehler
    # geschlossen
    def test_verbindung_bei_fehler_geschlossen(self):
        startmodul.Hauptfenster.return_value.starten.side_effect = (
            RuntimeError("Testfehler")
        )

        with self.assertRaises(RuntimeError):
            startmodul.main()

        self.assertTrue(self._ist_geschlossen(self.verbindungen[0]))
