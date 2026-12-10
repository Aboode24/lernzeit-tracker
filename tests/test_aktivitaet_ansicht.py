"""Oberflächentests zu AktivitaetAnsicht (REQ-02, REQ-03, REQ-07).

Issue #25: Eintragen; Issue #26: Liste der Einträge und Löschen.
"""
import unittest
from datetime import date
from tkinter import font
from unittest import mock

from src.logik.aktivitaeten import KATEGORIEN
from src.oberflaeche.aktivitaet_ansicht import AktivitaetAnsicht
from tests.oberflaeche_hilfen import (
    HEUTE,
    ZEILEN_SQL,
    bestaetigung_abfangen,
    dienste_aufbauen,
    eingeben,
    fenster_darstellen,
    fenster_erzeugen,
    meldung_abfangen,
    widget_finden,
    wurzel_erzeugen,
    zeilen_lesen,
)


class TestAktivitaetAnsicht(unittest.TestCase):

    def setUp(self):
        self.wurzel = wurzel_erzeugen(self)
        dienste_aufbauen(self)
        self.meldung = meldung_abfangen(self)
        # Seit #26: Ersatz für Hauptfenster.woche_anzeigen
        self.woche_anzeigen = mock.Mock()

    def _ansicht_erzeugen(self):
        return AktivitaetAnsicht(
            self.wurzel,
            self.aktivitaet_service,
            self.modul_service,
            lambda: HEUTE,
            self.woche_anzeigen,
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

    # TC-I-OBF-46 · E23, L-2, AC-02.12: nach dem Speichern die Woche des
    # Eintrags anzeigen lassen, nach einem Fehler nicht
    def test_woche_des_eintrags_anzeigen(self):
        self._ansicht_erzeugen()

        self._speichern("03.11.2026", "60", "Arbeit")
        self._speichern("03.11.2026", "0", "Arbeit")

        self.woche_anzeigen.assert_called_once_with(date(2026, 11, 3))


class TestEintragLoeschen(unittest.TestCase):
    """Einträge der angezeigten Woche löschen (REQ-07, Issue #26)."""

    def setUp(self):
        self.wurzel = wurzel_erzeugen(self)
        dienste_aufbauen(self)
        self.meldung = meldung_abfangen(self)
        self.modul_service.anlegen("Mathematik")
        self.mathematik = self.modul_service.alle_laden()[0].modul_id

    def _widget(self, name):
        return widget_finden(self.wurzel, name)

    def _eintragen(self, datum, dauer, kategorie="Lernen"):
        modul_id = self.mathematik if kategorie == "Lernen" else None
        self.aktivitaet_service.eintragen(
            datum, dauer, kategorie, modul_id, HEUTE
        )

    def _auswaehlen(self, index):
        liste = self._widget("eintrag_liste")
        liste.selection_set(liste.get_children()[index])

    def _zeilen(self):
        return self.verbindung.execute(ZEILEN_SQL).fetchall()

    # TC-I-OBF-47 · AC-07.1, REQ-07: nach Bestätigung genau den
    # ausgewählten Eintrag löschen; Liste, Summen und Zielvergleich
    # werden neu angezeigt, andere Daten bleiben
    def test_ausgewaehlten_eintrag_loeschen(self):
        self._eintragen("09.11.2026", "45")
        self._eintragen("10.11.2026", "30")
        self._eintragen("11.11.2026", "30")
        self._eintragen("02.11.2026", "50")
        self.wochenziel_service.festlegen(date(2026, 11, 9), "2")
        bestaetigung = bestaetigung_abfangen(self, True)
        fenster_erzeugen(self)
        self.assertEqual(
            self._widget("zielvergleich").cget("text"),
            "Gelernt 1:45 Stunden von 2:00 Stunden, "
            "noch offen 0:15 Stunden.",
        )

        self._auswaehlen(1)
        self._widget("loeschen_knopf").invoke()

        bestaetigung.assert_called_once()
        frage = bestaetigung.call_args.args[0]
        self.assertIn("10.11.2026", frage)
        self.assertIn("30 Minuten", frage)
        self.assertEqual(
            zeilen_lesen(self._widget("eintrag_liste")),
            [
                ("09.11.2026", "45", "Lernen", "Mathematik"),
                ("11.11.2026", "30", "Lernen", "Mathematik"),
            ],
        )
        self.assertEqual(
            zeilen_lesen(self._widget("modul_summen")), [("Mathematik", "75")]
        )
        self.assertEqual(
            self._widget("zielvergleich").cget("text"),
            "Gelernt 1:15 Stunden von 2:00 Stunden, "
            "noch offen 0:45 Stunden.",
        )
        # Eintrag der Vorwoche und Wochenziel unverändert
        self.assertIn(("2026-11-02", 50, "Lernen", self.mathematik),
                      self._zeilen())
        self.assertEqual(len(self._zeilen()), 3)
        self.assertEqual(
            self._widget("ziel_eingabe").get(), "2"
        )
        self.meldung.assert_not_called()

    # TC-I-OBF-48 · AC-07.2: Bestätigung abbrechen, nichts ändert sich
    def test_loeschen_abgebrochen(self):
        self._eintragen("09.11.2026", "45")
        self._eintragen("10.11.2026", "30")
        bestaetigung = bestaetigung_abfangen(self, False)
        fenster_erzeugen(self)

        self._auswaehlen(1)
        self._widget("loeschen_knopf").invoke()

        bestaetigung.assert_called_once()
        self.assertEqual(len(self._zeilen()), 2)
        self.assertEqual(len(self._widget("eintrag_liste").get_children()), 2)
        self.assertEqual(
            zeilen_lesen(self._widget("modul_summen")), [("Mathematik", "75")]
        )

    # TC-I-OBF-49 · REQ-07 (Vorbedingung): ohne Auswahl erscheint ein
    # Hinweis, es wird nichts gefragt und nichts gelöscht
    def test_loeschen_ohne_auswahl(self):
        self._eintragen("09.11.2026", "45")
        bestaetigung = bestaetigung_abfangen(self, True)
        fenster_erzeugen(self)

        self._widget("loeschen_knopf").invoke()

        self.meldung.assert_called_once_with(
            "Bitte wähle zuerst in der Liste den Eintrag aus, "
            "den du löschen möchtest."
        )
        bestaetigung.assert_not_called()
        self.assertEqual(len(self._zeilen()), 1)

    # TC-I-OBF-50 · AC-07.1, AC-05.4: den letzten Eintrag der Woche
    # löschen, danach leere Liste und Summen 0
    def test_letzten_eintrag_loeschen(self):
        self._eintragen("12.11.2026", "120", "Arbeit")
        bestaetigung_abfangen(self, True)
        fenster_erzeugen(self)

        self._auswaehlen(0)
        self._widget("loeschen_knopf").invoke()

        self.assertEqual(zeilen_lesen(self._widget("eintrag_liste")), [])
        self.assertEqual(
            zeilen_lesen(self._widget("kategorie_summen")),
            [("Lernen", "0"), ("Arbeit", "0"), ("Freizeit", "0"),
             ("Sonstiges", "0")],
        )
        self.assertEqual(self._zeilen(), [])


    # TC-I-OBF-52 · REQ-07, Fehlerbehandlung: Eintrag ist beim Löschen
    # nicht mehr gespeichert; Meldung der Anwendungslogik, Liste neu
    def test_eintrag_nicht_mehr_vorhanden(self):
        self._eintragen("09.11.2026", "45")
        bestaetigung_abfangen(self, True)
        fenster_erzeugen(self)
        aktivitaet_id = self._widget("eintrag_liste").get_children()[0]
        self.aktivitaet_service.loeschen(int(aktivitaet_id))
        with self.assertRaises(ValueError) as erwartet:
            self.aktivitaet_service.loeschen(int(aktivitaet_id))

        self._auswaehlen(0)
        self._widget("loeschen_knopf").invoke()

        self.meldung.assert_called_once_with(str(erwartet.exception))
        self.assertEqual(zeilen_lesen(self._widget("eintrag_liste")), [])
        self.assertEqual(
            self._widget("aktivitaet_status").cget("text"), ""
        )


class TestAktivitaetGestaltung(unittest.TestCase):
    """Seit #74: leere Liste, viele Einträge, Tastatur und Stile."""

    def setUp(self):
        self.wurzel = wurzel_erzeugen(self)
        dienste_aufbauen(self)
        self.meldung = meldung_abfangen(self)
        self.ansicht = AktivitaetAnsicht(
            self.wurzel, self.aktivitaet_service, self.modul_service,
            lambda: HEUTE, mock.Mock(),
        )

    def _widget(self, name):
        return widget_finden(self.wurzel, name)

    def _eintraege_der_woche(self):
        return self.wochenuebersicht_service.berechnen(
            date(2026, 11, 9)
        ).eintraege

    # TC-I-OBF-76 · Issue #74 (AK 8, AK 11), E21, AC-05.4, E14: Hinweis
    # bei leerer Woche; viele Einträge vollständig und sortiert; lange
    # Modulnamen nicht abgeschnitten
    def test_leere_liste_und_viele_eintraege(self):
        hinweis = self._widget("eintrag_liste_leer")
        leer = (hinweis.cget("text"), hinweis.winfo_manager())
        name = "Grundlagen der Wirtschaftsinformatik und Statistik"
        self.modul_service.anlegen(name)
        modul_id = self.modul_service.alle_laden()[0].modul_id
        for nummer in range(40):
            self.aktivitaet_service.eintragen(
                f"{13 - nummer % 5:02d}.11.2026", str(nummer + 1),
                "Lernen", modul_id, HEUTE,
            )

        self.ansicht.eintraege_anzeigen(self._eintraege_der_woche())

        self.assertEqual(
            leer,
            ("Für diese Woche sind noch keine Einträge vorhanden.", "place"),
        )
        self.assertEqual(hinweis.winfo_manager(), "")
        zeilen = zeilen_lesen(self._widget("eintrag_liste"))
        self.assertEqual(len(zeilen), 40)
        daten = [zeile[0][3:5] + zeile[0][:2] for zeile in zeilen]
        self.assertEqual(daten, sorted(daten))
        schrift = font.Font(
            root=self.wurzel, name="TkDefaultFont", exists=True
        )
        self.assertGreater(
            int(self._widget("eintrag_liste").column("modul", "minwidth")),
            schrift.measure(name),
        )

    # TC-I-OBF-77 · Issue #74 (AK 5, AK 10): Tab-Reihenfolge der Felder;
    # Speichern ist die Hauptschaltfläche, Löschen deutlich als Löschen
    # gekennzeichnet
    def test_tab_reihenfolge_und_knoepfe(self):
        # Die Reihenfolge berechnet Tk nur für dargestellte Felder.
        fenster_darstellen(self.wurzel)
        reihenfolge = (
            "datum_eingabe", "dauer_eingabe", "kategorie_auswahl",
            "modul_auswahl", "speichern_knopf",
        )
        for vorher, nachher in zip(reihenfolge, reihenfolge[1:]):
            with self.subTest(von=vorher):
                self.assertEqual(
                    self._widget(vorher).tk_focusNext().winfo_name(), nachher
                )
        self.assertEqual(
            self._widget("speichern_knopf").cget("style"), "Primaer.TButton"
        )
        self.assertEqual(
            self._widget("loeschen_knopf").cget("style"), "Gefahr.TButton"
        )
