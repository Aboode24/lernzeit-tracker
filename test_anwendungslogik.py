import unittest
import sqlite3
from anwendungslogik import modulname_pruefen, modul_anlegen
from speicherung import modultabelle_anlegen


class TestModulname(unittest.TestCase):

    def test_leerer_name(self):
        with self.assertRaises(ValueError):
            modulname_pruefen("")
    def test_nur_leerzeichen(self):
        with self.assertRaises(ValueError):
            modulname_pruefen("   ")

    def test_leerzeichen_entfernen(self):
        self.assertEqual(
            modulname_pruefen("  Mathematik  "),
            "Mathematik"
        )
        
class TestModulAnlegen(unittest.TestCase):

    def test_doppelter_modulname(self):
        verbindung = sqlite3.connect(":memory:")
        self.addCleanup(verbindung.close)
        modultabelle_anlegen(verbindung)

        modul_anlegen(verbindung, "Mathematik")

        with self.assertRaisesRegex(
            ValueError, "Dieses Modul gibt es bereits."
        ):
            modul_anlegen(verbindung, "mathematik")

        module = verbindung.execute(
            "SELECT name FROM modul"
        ).fetchall()

        self.assertEqual(module, [("Mathematik",)])
