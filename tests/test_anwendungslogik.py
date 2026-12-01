from src import anwendungslogik
import unittest
import sqlite3
from src.anwendungslogik import modulname_pruefen, modul_anlegen
from src.speicherung import modultabelle_anlegen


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

class TestModulUmbenennen(unittest.TestCase):

    def test_modul_umbenennen(self):
        verbindung = sqlite3.connect(":memory:")
        self.addCleanup(verbindung.close)
        modultabelle_anlegen(verbindung)

        modul_anlegen(verbindung, "Mathe")

        modul_id = verbindung.execute(
            "SELECT modul_id FROM modul"
        ).fetchone()[0]

        anwendungslogik.modul_umbenennen(
            verbindung, modul_id, "Mathematik 1"
        )

        module = verbindung.execute(
            "SELECT name FROM modul"
        ).fetchall()

        self.assertEqual(module, [("Mathematik 1",)])


    def test_umbenennen_doppelter_name(self):
        verbindung = sqlite3.connect(":memory:")
        self.addCleanup(verbindung.close)
        modultabelle_anlegen(verbindung)

        modul_anlegen(verbindung, "Mathematik")
        modul_anlegen(verbindung, "BWL")

        modul_id = verbindung.execute(
            "SELECT modul_id FROM modul WHERE name = ?",
            ("BWL",)
        ).fetchone()[0]

        with self.assertRaisesRegex(
            ValueError, "Dieses Modul gibt es bereits."
        ):
            anwendungslogik.modul_umbenennen(
                verbindung, modul_id, "Mathematik"
            )

        module = verbindung.execute(
            "SELECT name FROM modul ORDER BY modul_id"
        ).fetchall()

        self.assertEqual(
            module, [("Mathematik",), ("BWL",)]
        )


    def test_umbenennen_leerer_name(self):
        verbindung = sqlite3.connect(":memory:")
        self.addCleanup(verbindung.close)
        modultabelle_anlegen(verbindung)

        modul_anlegen(verbindung, "BWL")

        modul_id = verbindung.execute(
            "SELECT modul_id FROM modul"
        ).fetchone()[0]

        for name in ("", "   "):
            with self.subTest(name=name):
                with self.assertRaises(ValueError):
                    anwendungslogik.modul_umbenennen(
                        verbindung, modul_id, name
                    )

        module = verbindung.execute(
            "SELECT name FROM modul"
        ).fetchall()

        self.assertEqual(module, [("BWL",)])


class TestModulliste(unittest.TestCase):

    def test_module_laden(self):
        verbindung = sqlite3.connect(":memory:")
        self.addCleanup(verbindung.close)
        modultabelle_anlegen(verbindung)

        modul_anlegen(verbindung, "Mathematik")
        modul_anlegen(verbindung, "BWL")

        module = anwendungslogik.module_laden(verbindung)

        self.assertEqual(
            module, [(1, "Mathematik"), (2, "BWL")]
        )
