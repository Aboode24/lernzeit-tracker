"""Tests der Modulverwaltung: module, ModulService, ModulRepository."""
import sqlite3
import unittest

from src.datenobjekte import Modul
from src.logik.module import ModulService, modulname_pruefen
from src.speicherung.datenbank import tabellen_anlegen
from src.speicherung.modul_repository import ModulRepository


def _modul_service_erzeugen(testfall):
    """Erzeugt Verbindung, Repository und Service wie später main."""
    verbindung = sqlite3.connect(":memory:")
    testfall.addCleanup(verbindung.close)
    tabellen_anlegen(verbindung)
    return verbindung, ModulService(ModulRepository(verbindung))


class TestModulname(unittest.TestCase):

    # TC-U-NAM-01 · AC-01.2 · NAME-U1
    def test_leerer_name(self):
        with self.assertRaises(ValueError):
            modulname_pruefen("")

    # TC-U-NAM-02 · AC-01.2 · NAME-U1
    def test_nur_leerzeichen(self):
        with self.assertRaises(ValueError):
            modulname_pruefen("   ")

    # TC-U-NAM-03 · AC-01.10 · NAME-G1
    def test_leerzeichen_entfernen(self):
        self.assertEqual(
            modulname_pruefen("  Statistik  "),
            "Statistik"
        )

    # TC-U-NAM-04 · AC-01.6 · Grenzwerte NAME-G1
    def test_gueltige_laengen(self):
        for laenge in (1, 2, 49, 50):
            with self.subTest(laenge=laenge):
                name = "M" * laenge
                self.assertEqual(modulname_pruefen(name), name)

    # TC-U-NAM-05 · AC-01.7 · NAME-U2, Grenzwert 51 Zeichen
    def test_name_mit_51_zeichen(self):
        with self.assertRaisesRegex(
            ValueError, "höchstens 50 Zeichen"
        ):
            modulname_pruefen("M" * 51)

    # TC-U-NAM-06 · E19 · Grenzwert-Sonderfall
    def test_randleerzeichen_zaehlen_nicht(self):
        name = "M" * 49
        self.assertEqual(modulname_pruefen(" " + name + " "), name)


class TestModulAnlegen(unittest.TestCase):

    # TC-I-MOD-01 · AC-01.3 · NAME-U3
    def test_doppelter_modulname(self):
        verbindung, modul_service = _modul_service_erzeugen(self)

        modul_service.anlegen("Mathematik")

        with self.assertRaisesRegex(
            ValueError, "Dieses Modul gibt es bereits."
        ):
            modul_service.anlegen("mathematik")

        module = verbindung.execute(
            "SELECT name FROM modul"
        ).fetchall()

        self.assertEqual(module, [("Mathematik",)])

    # TC-I-MOD-08 (Anlegen) · AC-01.6 · Grenzwert 50 Zeichen
    def test_name_mit_50_zeichen_anlegen(self):
        verbindung, modul_service = _modul_service_erzeugen(self)
        name = "M" * 50

        modul_service.anlegen(name)

        module = verbindung.execute(
            "SELECT name FROM modul"
        ).fetchall()

        self.assertEqual(module, [(name,)])

    # TC-I-MOD-09 (Anlegen) · AC-01.7 · NAME-U2, Grenzwert 51 Zeichen
    def test_name_mit_51_zeichen_nicht_anlegen(self):
        verbindung, modul_service = _modul_service_erzeugen(self)

        with self.assertRaisesRegex(
            ValueError, "höchstens 50 Zeichen"
        ):
            modul_service.anlegen("M" * 51)

        module = verbindung.execute(
            "SELECT name FROM modul"
        ).fetchall()

        self.assertEqual(module, [])

    # TC-I-MOD-10 · AC-01.10 · NAME-G1
    def test_name_ohne_randleerzeichen_speichern(self):
        verbindung, modul_service = _modul_service_erzeugen(self)

        modul_service.anlegen("  Statistik  ")

        module = verbindung.execute(
            "SELECT name FROM modul"
        ).fetchall()

        self.assertEqual(module, [("Statistik",)])

    # TC-I-MOD-11 · AC-01.2 · NAME-U1
    def test_leeren_namen_nicht_anlegen(self):
        verbindung, modul_service = _modul_service_erzeugen(self)

        for name in ("", "   "):
            with self.subTest(name=name):
                with self.assertRaisesRegex(
                    ValueError, "Bitte gib einen Modulnamen ein."
                ):
                    modul_service.anlegen(name)

        module = verbindung.execute(
            "SELECT name FROM modul"
        ).fetchall()

        self.assertEqual(module, [])


class TestModulUmbenennen(unittest.TestCase):

    # TC-I-MOD-02 · AC-01.4 · UMB-G1
    # (nur Umbenennen; Erhalt der 75 Minuten prüft TC-I-AKT-16)
    def test_modul_umbenennen(self):
        verbindung, modul_service = _modul_service_erzeugen(self)

        modul_service.anlegen("Mathe")

        modul_id = verbindung.execute(
            "SELECT modul_id FROM modul"
        ).fetchone()[0]

        modul_service.umbenennen(modul_id, "Mathematik 1")

        module = verbindung.execute(
            "SELECT name FROM modul"
        ).fetchall()

        self.assertEqual(module, [("Mathematik 1",)])

    # TC-I-MOD-03 · AC-01.5 · UMB-U3
    def test_umbenennen_doppelter_name(self):
        verbindung, modul_service = _modul_service_erzeugen(self)

        modul_service.anlegen("Mathematik")
        modul_service.anlegen("BWL")

        modul_id = verbindung.execute(
            "SELECT modul_id FROM modul WHERE name = ?",
            ("BWL",)
        ).fetchone()[0]

        with self.assertRaisesRegex(
            ValueError, "Dieses Modul gibt es bereits."
        ):
            modul_service.umbenennen(modul_id, "Mathematik")

        module = verbindung.execute(
            "SELECT name FROM modul ORDER BY modul_id"
        ).fetchall()

        self.assertEqual(
            module, [("Mathematik",), ("BWL",)]
        )

    # TC-I-MOD-04 · AC-01.11 · UMB-U1
    def test_umbenennen_leerer_name(self):
        verbindung, modul_service = _modul_service_erzeugen(self)

        modul_service.anlegen("BWL")

        modul_id = verbindung.execute(
            "SELECT modul_id FROM modul"
        ).fetchone()[0]

        for name in ("", "   "):
            with self.subTest(name=name):
                with self.assertRaises(ValueError):
                    modul_service.umbenennen(modul_id, name)

        module = verbindung.execute(
            "SELECT name FROM modul"
        ).fetchall()

        self.assertEqual(module, [("BWL",)])

    # TC-I-MOD-06 · AC-01.12 · UMB-G2
    def test_eigenen_namen_anders_schreiben(self):
        verbindung, modul_service = _modul_service_erzeugen(self)

        modul_service.anlegen("Mathe")

        modul_id = verbindung.execute(
            "SELECT modul_id FROM modul"
        ).fetchone()[0]

        modul_service.umbenennen(modul_id, "MATHE")

        module = verbindung.execute(
            "SELECT name FROM modul"
        ).fetchall()

        self.assertEqual(module, [("MATHE",)])

    # TC-I-MOD-07 · UMB-U4
    def test_unbekannte_modul_id(self):
        verbindung, modul_service = _modul_service_erzeugen(self)

        modul_service.anlegen("BWL")

        with self.assertRaisesRegex(
            ValueError, "Dieses Modul wurde nicht gefunden."
        ):
            modul_service.umbenennen(99, "Statistik")

        module = verbindung.execute(
            "SELECT name FROM modul"
        ).fetchall()

        self.assertEqual(module, [("BWL",)])

    # TC-I-MOD-08 (Umbenennen) · AC-01.8 · Grenzwert 50 Zeichen
    def test_umbenennen_in_50_zeichen(self):
        verbindung, modul_service = _modul_service_erzeugen(self)
        name = "M" * 50

        modul_service.anlegen("BWL")

        modul_id = verbindung.execute(
            "SELECT modul_id FROM modul"
        ).fetchone()[0]

        modul_service.umbenennen(modul_id, name)

        module = verbindung.execute(
            "SELECT name FROM modul"
        ).fetchall()

        self.assertEqual(module, [(name,)])

    # TC-I-MOD-09 (Umbenennen) · AC-01.9 · Grenzwert 51 Zeichen
    def test_umbenennen_in_51_zeichen(self):
        verbindung, modul_service = _modul_service_erzeugen(self)

        modul_service.anlegen("BWL")

        modul_id = verbindung.execute(
            "SELECT modul_id FROM modul"
        ).fetchone()[0]

        with self.assertRaisesRegex(
            ValueError, "höchstens 50 Zeichen"
        ):
            modul_service.umbenennen(modul_id, "M" * 51)

        module = verbindung.execute(
            "SELECT name FROM modul"
        ).fetchall()

        self.assertEqual(module, [("BWL",)])


class TestModulliste(unittest.TestCase):

    # TC-I-MOD-05 · AC-01.1 (Modulliste), E22
    # Reihenfolge des Anlegens ist nicht alphabetisch, damit eine
    # Sortierung nach Namen auffallen würde.
    def test_module_laden(self):
        _, modul_service = _modul_service_erzeugen(self)

        modul_service.anlegen("Mathematik")
        modul_service.anlegen("BWL")
        modul_service.anlegen("Statistik")

        module = modul_service.alle_laden()

        self.assertEqual(
            module,
            [Modul(modul_id=1, name="Mathematik"),
             Modul(modul_id=2, name="BWL"),
             Modul(modul_id=3, name="Statistik")]
        )
