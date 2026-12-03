import sqlite3
import unittest

from src.anwendungslogik import (
    modul_anlegen,
    modul_umbenennen,
    module_laden,
    modulname_pruefen,
)
from src.speicherung import modultabelle_anlegen


class TestModulname(unittest.TestCase):

    # AC-01.2
    def test_leerer_name(self):
        with self.assertRaises(ValueError):
            modulname_pruefen("")

    # AC-01.2
    def test_nur_leerzeichen(self):
        with self.assertRaises(ValueError):
            modulname_pruefen("   ")

    # AC-01.10
    def test_leerzeichen_entfernen(self):
        self.assertEqual(
            modulname_pruefen("  Mathematik  "),
            "Mathematik"
        )


class TestModulAnlegen(unittest.TestCase):

    # AC-01.3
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

    # AC-01.4 (nur Umbenennen; Erhalt der 75 Minuten noch nicht geprüft)
    def test_modul_umbenennen(self):
        verbindung = sqlite3.connect(":memory:")
        self.addCleanup(verbindung.close)
        modultabelle_anlegen(verbindung)

        modul_anlegen(verbindung, "Mathe")

        modul_id = verbindung.execute(
            "SELECT modul_id FROM modul"
        ).fetchone()[0]

        modul_umbenennen(
            verbindung, modul_id, "Mathematik 1"
        )

        module = verbindung.execute(
            "SELECT name FROM modul"
        ).fetchall()

        self.assertEqual(module, [("Mathematik 1",)])

    # AC-01.5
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
            modul_umbenennen(
                verbindung, modul_id, "Mathematik"
            )

        module = verbindung.execute(
            "SELECT name FROM modul ORDER BY modul_id"
        ).fetchall()

        self.assertEqual(
            module, [("Mathematik",), ("BWL",)]
        )

    # E14: leerer Name auch beim Umbenennen (wie AC-01.2 beim Anlegen)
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
                    modul_umbenennen(
                        verbindung, modul_id, name
                    )

        module = verbindung.execute(
            "SELECT name FROM modul"
        ).fetchall()

        self.assertEqual(module, [("BWL",)])


class TestModulliste(unittest.TestCase):

    # AC-01.1 (Logik und Speicherung; Auswahl in der Oberfläche offen)
    def test_module_laden(self):
        verbindung = sqlite3.connect(":memory:")
        self.addCleanup(verbindung.close)
        modultabelle_anlegen(verbindung)

        modul_anlegen(verbindung, "Mathematik")
        modul_anlegen(verbindung, "BWL")

        module = module_laden(verbindung)

        self.assertEqual(
            module, [(1, "Mathematik"), (2, "BWL")]
        )
