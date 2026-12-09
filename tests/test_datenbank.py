"""Tests der Datenbank: Verbindung, Tabellen und Persistenz (REQ-06)."""
import sqlite3
import tempfile
import unittest
from datetime import date
from pathlib import Path

from src.datenobjekte import Aktivitaet, Modul
from src.logik.aktivitaeten import AktivitaetService
from src.logik.wochenauswertung import WochenuebersichtService
from src.logik.wochenziele import WochenzielService
from src.speicherung.aktivitaet_repository import AktivitaetRepository
from src.speicherung.datenbank import tabellen_anlegen, verbindung_oeffnen
from src.speicherung.modul_repository import ModulRepository
from src.speicherung.wochenziel_repository import WochenzielRepository

# Montage von KW 48 und KW 50/2026 wie im Testkonzept 6.2
KW_48 = date(2026, 11, 23)
KW_49 = date(2026, 11, 30)
KW_50 = date(2026, 12, 7)


def _dateipfad_erzeugen(testfall) -> str:
    """Liefert den Pfad einer Datenbankdatei in einem leeren Ordner.

    Der Ordner wird nach dem Test gelöscht; lernzeit.db wird nie
    benutzt (Coding-Standard, Abschnitt 10).
    """
    ordner = tempfile.TemporaryDirectory()
    testfall.addCleanup(ordner.cleanup)
    return str(Path(ordner.name) / "test.db")


def _oeffnen(testfall, dateipfad: str) -> sqlite3.Connection:
    """Öffnet die Datenbank und schließt sie nach dem Test.

    Die Verbindung muss vor dem Löschen des Ordners geschlossen
    sein; addCleanup arbeitet in umgekehrter Reihenfolge.
    """
    verbindung = verbindung_oeffnen(dateipfad)
    testfall.addCleanup(verbindung.close)
    return verbindung


class TestDatenbankAnlegen(unittest.TestCase):

    # TC-I-DB-01 · AC-06.2
    def test_neue_datei_mit_leeren_tabellen(self):
        dateipfad = _dateipfad_erzeugen(self)
        self.assertFalse(Path(dateipfad).exists())

        verbindung = _oeffnen(self, dateipfad)
        tabellen_anlegen(verbindung)

        self.assertTrue(Path(dateipfad).exists())
        self.assertEqual(
            verbindung.execute("PRAGMA foreign_keys").fetchone()[0], 1
        )
        self.assertEqual(ModulRepository(verbindung).alle_laden(), [])
        # Für Aktivitäten und Wochenziele gibt es noch keine
        # Repositories (#19, #21); deshalb hier direkt per SQL.
        for sql in ("SELECT COUNT(*) FROM aktivitaet",
                    "SELECT COUNT(*) FROM wochenziel"):
            with self.subTest(sql=sql):
                self.assertEqual(verbindung.execute(sql).fetchone()[0], 0)

    # TC-I-DB-02 · AC-06.2
    def test_tabellen_zweimal_anlegen(self):
        verbindung = _oeffnen(self, _dateipfad_erzeugen(self))
        tabellen_anlegen(verbindung)
        ModulRepository(verbindung).speichern("Mathematik")

        tabellen_anlegen(verbindung)

        self.assertEqual(
            ModulRepository(verbindung).alle_laden(),
            [Modul(modul_id=1, name="Mathematik")]
        )


class TestPersistenz(unittest.TestCase):

    # TC-I-DB-07 · AC-06.1 (nur Module), REQ-06.1
    def test_module_nach_neuem_oeffnen(self):
        dateipfad = _dateipfad_erzeugen(self)
        verbindung = verbindung_oeffnen(dateipfad)
        tabellen_anlegen(verbindung)
        modul_repository = ModulRepository(verbindung)
        modul_repository.speichern("Mathematik")
        modul_repository.speichern("BWL")
        modul_repository.umbenennen(2, "BWL 1")
        verbindung.close()

        # Neustart nachstellen: neue Verbindung, Tabellen anlegen
        # wie beim Programmstart (S-7)
        neue_verbindung = _oeffnen(self, dateipfad)
        tabellen_anlegen(neue_verbindung)

        self.assertEqual(
            ModulRepository(neue_verbindung).alle_laden(),
            [Modul(modul_id=1, name="Mathematik"),
             Modul(modul_id=2, name="BWL 1")]
        )

    # TC-I-DB-09 · AC-06.1 (Module und Einträge), REQ-06.1 (ergänzt
    # mit #19; Module, Einträge und Ziele gemeinsam prüft TC-I-DB-03)
    def test_eintraege_nach_neuem_oeffnen(self):
        dateipfad = _dateipfad_erzeugen(self)
        verbindung = verbindung_oeffnen(dateipfad)
        tabellen_anlegen(verbindung)
        modul_repository = ModulRepository(verbindung)
        modul_repository.speichern("Mathematik")
        modul_repository.speichern("BWL")
        service = AktivitaetService(
            AktivitaetRepository(verbindung), modul_repository
        )
        heute = date(2026, 11, 13)
        service.eintragen("12.11.2026", "45", "Lernen", 1, heute)
        service.eintragen("13.11.2026", "60", "Lernen", 2, heute)
        service.eintragen("13.11.2026", "120", "Arbeit", None, heute)
        verbindung.close()

        neue_verbindung = _oeffnen(self, dateipfad)
        tabellen_anlegen(neue_verbindung)

        self.assertEqual(
            len(ModulRepository(neue_verbindung).alle_laden()), 2
        )
        # Direkt per SQL, unabhängig von den Lesemethoden aus #22
        # (Coding-Standard, Abschnitt 9).
        self.assertEqual(
            neue_verbindung.execute(
                "SELECT datum, dauer_minuten, kategorie, modul_id "
                "FROM aktivitaet ORDER BY aktivitaet_id"
            ).fetchall(),
            [("2026-11-12", 45, "Lernen", 1),
             ("2026-11-13", 60, "Lernen", 2),
             ("2026-11-13", 120, "Arbeit", None)]
        )

    # TC-I-DB-04 · AC-06.3, REQ-06.1, REQ-07
    def test_geloeschter_eintrag_nach_neuem_oeffnen(self):
        dateipfad = _dateipfad_erzeugen(self)
        verbindung = verbindung_oeffnen(dateipfad)
        tabellen_anlegen(verbindung)
        modul_repository = ModulRepository(verbindung)
        modul_repository.speichern("Mathematik")
        service = AktivitaetService(
            AktivitaetRepository(verbindung), modul_repository
        )
        heute = date(2026, 11, 13)
        service.eintragen("12.11.2026", "45", "Lernen", 1, heute)
        service.eintragen("13.11.2026", "30", "Lernen", 1, heute)
        # Die ID wird per SQL gelesen (Test aus #24, vor den
        # Lesemethoden aus #22 geschrieben).
        aktivitaet_id = verbindung.execute(
            "SELECT aktivitaet_id FROM aktivitaet "
            "WHERE dauer_minuten = ?", (30,)
        ).fetchone()[0]
        service.loeschen(aktivitaet_id)
        verbindung.close()

        neue_verbindung = _oeffnen(self, dateipfad)
        tabellen_anlegen(neue_verbindung)

        self.assertEqual(
            neue_verbindung.execute(
                "SELECT datum, dauer_minuten, kategorie, modul_id "
                "FROM aktivitaet ORDER BY aktivitaet_id"
            ).fetchall(),
            [("2026-11-12", 45, "Lernen", 1)]
        )
        self.assertEqual(
            ModulRepository(neue_verbindung).alle_laden(),
            [Modul(modul_id=1, name="Mathematik")]
        )

    # TC-I-DB-05 · AC-06.4, REQ-06.1, REQ-04.2
    def test_geloeschtes_ziel_nach_neuem_oeffnen(self):
        dateipfad = _dateipfad_erzeugen(self)
        verbindung = verbindung_oeffnen(dateipfad)
        tabellen_anlegen(verbindung)
        service = WochenzielService(WochenzielRepository(verbindung))
        service.festlegen(KW_48, "20")
        service.festlegen(KW_49, "25")
        service.loeschen(KW_49)
        verbindung.close()

        neue_verbindung = _oeffnen(self, dateipfad)
        tabellen_anlegen(neue_verbindung)

        repository = WochenzielRepository(neue_verbindung)
        self.assertIsNone(repository.laden(KW_49))
        self.assertEqual(repository.laden(KW_48), 1200)

    # TC-I-DB-10 · AC-06.1 (nur Ziele), REQ-06.1 (ergänzt mit #21)
    def test_ziele_nach_neuem_oeffnen(self):
        dateipfad = _dateipfad_erzeugen(self)
        verbindung = verbindung_oeffnen(dateipfad)
        tabellen_anlegen(verbindung)
        service = WochenzielService(WochenzielRepository(verbindung))
        service.festlegen(KW_48, "20")
        service.festlegen(KW_50, "30")
        # Auch eine Änderung muss dauerhaft gespeichert sein.
        service.festlegen(KW_50, "35")
        verbindung.close()

        neue_verbindung = _oeffnen(self, dateipfad)
        tabellen_anlegen(neue_verbindung)

        repository = WochenzielRepository(neue_verbindung)
        self.assertEqual(repository.laden(KW_48), 1200)
        self.assertEqual(repository.laden(KW_50), 2100)

    # TC-I-DB-03 · AC-06.1 (Module, Einträge und Ziele), REQ-06.1
    def test_alle_daten_nach_neuem_oeffnen(self):
        dateipfad = _dateipfad_erzeugen(self)
        verbindung = verbindung_oeffnen(dateipfad)
        self.addCleanup(verbindung.close)
        tabellen_anlegen(verbindung)
        modul_repository = ModulRepository(verbindung)
        modul_repository.speichern("Mathematik")
        modul_repository.speichern("BWL")
        aktivitaet_service = AktivitaetService(
            AktivitaetRepository(verbindung), modul_repository
        )
        heute = date(2026, 12, 8)
        aktivitaet_service.eintragen("24.11.2026", "45", "Lernen", 1, heute)
        aktivitaet_service.eintragen("25.11.2026", "60", "Lernen", 2, heute)
        aktivitaet_service.eintragen("08.12.2026", "120", "Arbeit", None,
                                     heute)
        ziel_service = WochenzielService(WochenzielRepository(verbindung))
        ziel_service.festlegen(KW_48, "20")
        ziel_service.festlegen(KW_50, "30")
        verbindung.close()

        neue_verbindung = _oeffnen(self, dateipfad)
        tabellen_anlegen(neue_verbindung)
        aktivitaet_repository = AktivitaetRepository(neue_verbindung)
        ziel_repository = WochenzielRepository(neue_verbindung)
        # Die Wochenübersicht liest nur; danach müssen die Ziele
        # weiterhin unverändert sein.
        uebersicht = WochenuebersichtService(
            aktivitaet_repository, ziel_repository
        ).berechnen(KW_48)

        self.assertEqual(
            ModulRepository(neue_verbindung).alle_laden(),
            [Modul(modul_id=1, name="Mathematik"),
             Modul(modul_id=2, name="BWL")]
        )
        self.assertEqual(
            aktivitaet_repository.im_zeitraum_laden(KW_48,
                                                    date(2026, 12, 13)),
            [Aktivitaet(aktivitaet_id=1, datum=date(2026, 11, 24),
                        dauer_minuten=45, kategorie="Lernen",
                        modul_id=1, modulname="Mathematik"),
             Aktivitaet(aktivitaet_id=2, datum=date(2026, 11, 25),
                        dauer_minuten=60, kategorie="Lernen",
                        modul_id=2, modulname="BWL"),
             Aktivitaet(aktivitaet_id=3, datum=date(2026, 12, 8),
                        dauer_minuten=120, kategorie="Arbeit",
                        modul_id=None, modulname=None)]
        )
        self.assertEqual(
            uebersicht.lernzeit_je_modul, (("Mathematik", 45), ("BWL", 60))
        )
        self.assertEqual(ziel_repository.laden(KW_48), 1200)
        self.assertIsNone(ziel_repository.laden(KW_49))
        self.assertEqual(ziel_repository.laden(KW_50), 1800)


class TestDatenbankbedingungen(unittest.TestCase):

    def setUp(self):
        self.verbindung = _oeffnen(self, _dateipfad_erzeugen(self))
        tabellen_anlegen(self.verbindung)
        self.verbindung.execute(
            "INSERT INTO modul (name) VALUES (?)", ("Mathematik",)
        )

    # TC-I-DB-06 · Datenmodell (T-1)
    def test_bedingungen_lehnen_ungueltige_daten_ab(self):
        faelle = (
            ("Name mit 51 Zeichen",
             "INSERT INTO modul (name) VALUES (?)",
             ("M" * 51,)),
            ("Dauer 0",
             "INSERT INTO aktivitaet "
             "(datum, dauer_minuten, kategorie, modul_id) "
             "VALUES (?, ?, ?, ?)",
             ("2026-11-12", 0, "Lernen", 1)),
            ("Lernen ohne Modul",
             "INSERT INTO aktivitaet "
             "(datum, dauer_minuten, kategorie, modul_id) "
             "VALUES (?, ?, ?, ?)",
             ("2026-11-12", 45, "Lernen", None)),
        )
        for fall, sql, werte in faelle:
            with self.subTest(fall=fall):
                with self.assertRaises(sqlite3.IntegrityError):
                    self.verbindung.execute(sql, werte)

    # TC-I-DB-11 · Datenmodell (wochenziel), E9, E10, E15 (ergänzt
    # mit #21)
    def test_bedingungen_der_wochenziele(self):
        sql = "INSERT INTO wochenziel (montag, ziel_minuten) VALUES (?, ?)"
        # Gegenprobe: die Grenzwerte 60 und 10080 an Montagen sind
        # erlaubt
        self.verbindung.execute(sql, ("2026-12-07", 60))
        self.verbindung.execute(sql, ("2026-12-28", 10080))
        # Jeder Fall hat einen eigenen Montag, damit nicht der
        # Primärschlüssel einen Fehler einer CHECK-Bedingung verdeckt.
        faelle = (
            ("59 Minuten", ("2027-01-04", 59)),
            ("10140 Minuten", ("2027-01-11", 10140)),
            ("nicht durch 60 teilbar", ("2027-01-18", 90)),
            ("keine ganze Zahl", ("2027-01-25", 60.5)),
            ("Dienstag", ("2026-12-01", 600)),
            ("Tag gibt es nicht", ("2026-02-30", 600)),
            ("falsches Format", ("07.12.2026", 600)),
            ("zweites Ziel derselben Woche", ("2026-12-07", 600)),
        )
        for fall, werte in faelle:
            with self.subTest(fall=fall):
                with self.assertRaises(sqlite3.IntegrityError):
                    self.verbindung.execute(sql, werte)
        self.assertEqual(
            self.verbindung.execute(
                "SELECT montag, ziel_minuten FROM wochenziel "
                "ORDER BY montag"
            ).fetchall(),
            [("2026-12-07", 60), ("2026-12-28", 10080)]
        )

    # TC-I-DB-08 · Datenmodell (Fremdschlüssel), REQ-03
    def test_fremdschluessel_wirkt(self):
        sql = (
            "INSERT INTO aktivitaet "
            "(datum, dauer_minuten, kategorie, modul_id) "
            "VALUES (?, ?, ?, ?)"
        )
        # Gegenprobe: mit vorhandenem Modul 1 wird gespeichert
        self.verbindung.execute(sql, ("2026-11-12", 45, "Lernen", 1))

        with self.assertRaises(sqlite3.IntegrityError):
            self.verbindung.execute(sql, ("2026-11-12", 45, "Lernen", 99))
