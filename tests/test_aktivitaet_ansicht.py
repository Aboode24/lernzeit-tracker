"""Oberflächentests zu AktivitaetAnsicht (REQ-02, REQ-03, Issue #25)."""
import unittest

from src.logik.aktivitaeten import KATEGORIEN
from src.oberflaeche.aktivitaet_ansicht import AktivitaetAnsicht
from tests.oberflaeche_hilfen import (
    HEUTE,
    ZEILEN_SQL,
    dienste_aufbauen,
    eingeben,
    meldung_abfangen,
    widget_finden,
    wurzel_erzeugen,
)


class TestAktivitaetAnsicht(unittest.TestCase):

    def setUp(self):
        self.wurzel = wurzel_erzeugen(self)
        dienste_aufbauen(self)
        self.meldung = meldung_abfangen(self)

    def _ansicht_erzeugen(self):
        return AktivitaetAnsicht(
            self.wurzel,
            self.aktivitaet_service,
            self.modul_service,
            lambda: HEUTE,
        )

    def _widget(self, name):
        return widget_finden(self.wurzel, name)

    def _speichern(self, datum, dauer, kategorie, modul=""):
        eingeben(self._widget("datum_eingabe"), datum)
        eingeben(self._widget("dauer_eingabe"), dauer)
        self._widget("kategorie_auswahl").set(kategorie)
        self._widget("modul_auswahl").set(modul)
        self._widget("speichern_knopf").invoke()

    def _zeilen(self):
        return self.verbindung.execute(ZEILEN_SQL).fetchall()

    def _modul_id(self, name):
        for modul in self.modul_service.alle_laden():
            if modul.name == name:
                return modul.modul_id
        self.fail(f"Modul {name!r} fehlt")

    # TC-I-OBF-08 · AC-02.6 · KAT-G1
    def test_genau_vier_kategorien(self):
        self._ansicht_erzeugen()

        auswahl = self._widget("kategorie_auswahl")

        self.assertEqual(tuple(auswahl.cget("values")), KATEGORIEN)
        # Nur Auswahl, keine freie Eingabe (KAT-U1 bis U3 nicht
        # erreichbar, Testkonzept 4.1)
        self.assertEqual(str(auswahl.cget("state")), "readonly")

    # TC-I-OBF-09 · E18 · Datum ist mit heute vorbelegt
    def test_datum_mit_heute_vorbelegt(self):
        self._ansicht_erzeugen()

        self.assertEqual(self._widget("datum_eingabe").get(), "13.11.2026")

    # TC-I-OBF-10 · AC-03.1, AC-02.9, AC-02.11 · MOD-G1, DAT-G2
    def test_lernaktivitaet_mit_modul_speichern(self):
        self.modul_service.anlegen("Mathematik")
        self._ansicht_erzeugen()

        self._speichern("13.11.2026", " 45 ", "Lernen", "Mathematik")

        self.assertEqual(
            self._zeilen(),
            [("2026-11-13", 45, "Lernen", self._modul_id("Mathematik"))],
        )
        status = self._widget("aktivitaet_status").cget("text")
        self.assertIn("Gespeichert", status)
        self.assertIn("13.11.2026", status)
        self.assertIn("Mathematik", status)
        # Dauer geleert, damit kein Eintrag versehentlich doppelt
        # gespeichert wird; Datum und Auswahl bleiben stehen.
        self.assertEqual(self._widget("dauer_eingabe").get(), "")
        self.assertEqual(self._widget("datum_eingabe").get(), "13.11.2026")
        self.meldung.assert_not_called()

    # TC-I-OBF-11 · AC-02.1, AC-03.4, AC-02.3, AC-02.7 · MOD-G2
    def test_andere_kategorien_ohne_modul_speichern(self):
        self.modul_service.anlegen("Mathematik")
        self._ansicht_erzeugen()

        self._speichern("12.11.2026", "120", "Arbeit")
        self._speichern("12.11.2026", "1440", "Freizeit")
        self._speichern("12.11.2026", "1", "Sonstiges")

        self.assertEqual(
            self._zeilen(),
            [
                ("2026-11-12", 120, "Arbeit", None),
                ("2026-11-12", 1440, "Freizeit", None),
                ("2026-11-12", 1, "Sonstiges", None),
            ],
        )
        self.meldung.assert_not_called()

    # TC-I-OBF-12 · AC-03.4: andere Kategorie sperrt die Modulauswahl
    def test_modulauswahl_nur_bei_lernen(self):
        self.modul_service.anlegen("Mathematik")
        self._ansicht_erzeugen()
        kategorie = self._widget("kategorie_auswahl")
        modul = self._widget("modul_auswahl")

        kategorie.set("Lernen")
        modul.set("Mathematik")
        self.assertEqual(str(modul.cget("state")), "readonly")

        for andere in ("Arbeit", "Freizeit", "Sonstiges"):
            with self.subTest(kategorie=andere):
                kategorie.set(andere)
                self.assertEqual(str(modul.cget("state")), "disabled")
                self.assertEqual(modul.get(), "")

        kategorie.set("Lernen")
        self.assertEqual(str(modul.cget("state")), "readonly")

    # TC-I-OBF-13 · AC-02.2, AC-02.4, AC-02.8 · DAU-U1 bis U4
    def test_ungueltige_dauer_ablehnen(self):
        self._ansicht_erzeugen()

        for dauer in ("0", "-5", "", "abc", "2,5", "2.5", "1441"):
            with self.subTest(dauer=dauer):
                self.meldung.reset_mock()
                self._speichern("12.11.2026", dauer, "Arbeit")
                self.meldung.assert_called_once()
                self.assertIn("Dauer", self.meldung.call_args.args[0])
                self.assertEqual(self._zeilen(), [])
                # Eingabe bleibt zum Korrigieren stehen
                self.assertEqual(self._widget("dauer_eingabe").get(), dauer)
                self.assertEqual(
                    self._widget("aktivitaet_status").cget("text"), ""
                )

    # TC-I-OBF-14 · AC-02.5, AC-02.10 · DAT-U1 bis U4
    def test_ungueltiges_datum_ablehnen(self):
        self._ansicht_erzeugen()

        for datum in (
            "14.11.2026", "", "31.02.2026", "2026-11-12", "1.2.2026"
        ):
            with self.subTest(datum=datum):
                self.meldung.reset_mock()
                self._speichern(datum, "45", "Arbeit")
                self.meldung.assert_called_once()
                self.assertIn("Datum", self.meldung.call_args.args[0])
                self.assertEqual(self._zeilen(), [])

    # TC-I-OBF-15 · AC-02.10: Meldung nennt das Format TT.MM.JJJJ
    def test_datumsmeldung_nennt_format(self):
        self._ansicht_erzeugen()

        for datum in ("", "31.02.2026", "2026-11-12", "1.2.2026"):
            with self.subTest(datum=datum):
                self.meldung.reset_mock()
                self._speichern(datum, "45", "Arbeit")
                self.assertIn(
                    "TT.MM.JJJJ", self.meldung.call_args.args[0]
                )

    # TC-I-OBF-16 · AC-03.2 · MOD-U1
    def test_lernen_ohne_modul_module_vorhanden(self):
        self.modul_service.anlegen("Mathematik")
        self._ansicht_erzeugen()

        self._speichern("12.11.2026", "45", "Lernen")

        self.meldung.assert_called_once_with(
            "Bitte wähle ein Modul für die Lernaktivität."
        )
        self.assertEqual(self._zeilen(), [])

    # TC-I-OBF-17 · AC-03.3 · MOD-U2
    def test_lernen_ohne_vorhandene_module(self):
        self._ansicht_erzeugen()

        self.assertEqual(
            tuple(self._widget("modul_auswahl").cget("values")), ()
        )
        self._speichern("12.11.2026", "45", "Lernen")

        self.meldung.assert_called_once()
        self.assertIn(
            "zuerst ein Modul an", self.meldung.call_args.args[0]
        )
        self.assertEqual(self._zeilen(), [])

    # TC-I-OBF-18 · REQ-03, AC-01.1, AC-01.4: Modulauswahl aktualisieren
    def test_module_aktualisieren(self):
        ansicht = self._ansicht_erzeugen()
        modul = self._widget("modul_auswahl")

        self.modul_service.anlegen("Mathe")
        self.modul_service.anlegen("BWL")
        ansicht.module_aktualisieren()
        self.assertEqual(tuple(modul.cget("values")), ("Mathe", "BWL"))

        modul.set("Mathe")
        self.modul_service.umbenennen(self._modul_id("Mathe"), "Mathematik")
        ansicht.module_aktualisieren()

        self.assertEqual(
            tuple(modul.cget("values")), ("Mathematik", "BWL")
        )
        # Die Auswahl bleibt beim selben Modul, jetzt mit neuem Namen.
        self.assertEqual(modul.get(), "Mathematik")
        self._speichern("12.11.2026", "30", "Lernen", modul.get())
        self.assertEqual(
            self._zeilen(),
            [("2026-11-12", 30, "Lernen", self._modul_id("Mathematik"))],
        )
