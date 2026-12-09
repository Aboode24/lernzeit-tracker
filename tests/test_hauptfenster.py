"""Oberflächentests zu Hauptfenster (Issues #25 und #26)."""
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest import mock

from tests.oberflaeche_hilfen import (
    bestaetigung_abfangen,
    dienste_aufbauen,
    eingeben,
    fenster_erzeugen,
    meldung_abfangen,
    widget_finden,
    wurzel_erzeugen,
    zeilen_lesen,
)


class TestHauptfenster(unittest.TestCase):

    def setUp(self):
        self.wurzel = wurzel_erzeugen(self)
        dienste_aufbauen(self)
        self.meldung = meldung_abfangen(self)

    def _widget(self, name):
        return widget_finden(self.wurzel, name)

    def _woche(self):
        return self._widget("woche_anzeige").cget("text")

    def _speichern(self, datum, dauer, kategorie, modul=""):
        eingeben(self._widget("datum_eingabe"), datum)
        eingeben(self._widget("dauer_eingabe"), dauer)
        self._widget("kategorie_auswahl").set(kategorie)
        self._widget("modul_auswahl").set(modul)
        self._widget("speichern_knopf").invoke()

    def _modul_anlegen(self, name):
        eingeben(self._widget("name_eingabe"), name)
        self._widget("anlegen_knopf").invoke()

    # TC-I-OBF-19 · Issue #25, #26: Fenster mit Wochenleiste und drei
    # Bereichen
    # *Seit #26:* drei statt zwei Bereiche; Wochenleiste ergänzt
    def test_fenster_aufbau(self):
        fenster_erzeugen(self)

        self.assertEqual(self.wurzel.title(), "Lernzeit-Tracker")
        breite, hoehe = self.wurzel.minsize()
        self.assertGreater(breite, 0)
        self.assertGreater(hoehe, 0)
        bereiche = self._widget("bereiche")
        self.assertEqual(
            [bereiche.tab(tab, "text") for tab in bereiche.tabs()],
            ["Aktivität eintragen", "Wochenübersicht", "Module"],
        )
        # Start im Bereich zum Eintragen (NFR-01: wenige Schritte)
        self.assertEqual(bereiche.index("current"), 0)
        self.assertEqual(
            self._widget("woche_zurueck_knopf").cget("text"),
            "◀ Vorherige Woche",
        )
        self.assertEqual(
            self._widget("woche_vor_knopf").cget("text"), "Nächste Woche ▶"
        )

    # TC-I-OBF-20 · AC-01.1: neues Modul ist bei einer Lernaktivität
    # auswählbar
    def test_neues_modul_in_modulauswahl(self):
        fenster_erzeugen(self)

        self._modul_anlegen("Mathematik")

        self.assertEqual(
            tuple(self._widget("modul_auswahl").cget("values")),
            ("Mathematik",),
        )

    # TC-I-OBF-21 · Issue #25: starten öffnet die Ereignisschleife
    def test_starten(self):
        fenster = fenster_erzeugen(self)

        with mock.patch.object(self.wurzel, "mainloop") as schleife:
            fenster.starten()

        schleife.assert_called_once_with()

    # TC-I-OBF-33 · AC-05.6, AC-05.7, E10, E11: Wochenwechsel über den
    # Jahreswechsel (KW 53 nach ISO 8601)
    def test_wochenwechsel_ueber_jahreswechsel(self):
        fenster_erzeugen(self, heute=date(2026, 12, 31))
        start = self._woche()

        self._widget("woche_vor_knopf").invoke()
        nach_vor = self._woche()
        self._widget("woche_zurueck_knopf").invoke()
        self._widget("woche_zurueck_knopf").invoke()

        self.assertEqual(start, "KW 53: 28.12.2026 – 03.01.2027")
        self.assertEqual(nach_vor, "KW 1: 04.01.2027 – 10.01.2027")
        self.assertEqual(self._woche(), "KW 52: 21.12.2026 – 27.12.2026")

    # TC-I-OBF-34 · AC-02.12, E23, L-2: nach dem Speichern zeigt die
    # Übersicht die Woche des Eintrags
    def test_nach_speichern_woche_des_eintrags(self):
        fenster_erzeugen(self, heute=date(2026, 11, 20))
        self._widget("woche_zurueck_knopf").invoke()
        self.assertEqual(self._woche(), "KW 46: 09.11.2026 – 15.11.2026")

        self._speichern("20.11.2026", "120", "Arbeit")

        self.assertEqual(self._woche(), "KW 47: 16.11.2026 – 22.11.2026")
        self.assertEqual(
            zeilen_lesen(self._widget("eintrag_liste")),
            [("20.11.2026", "120", "Arbeit", "")],
        )

    # TC-I-OBF-35 · AC-05.5: Übersicht zeigt einen neuen Eintrag ohne
    # Neustart
    def test_neuer_eintrag_ohne_neustart(self):
        self.wochenziel_service.festlegen(date(2026, 11, 9), "2")
        fenster_erzeugen(self)
        self._modul_anlegen("Mathematik")
        self._speichern("09.11.2026", "45", "Lernen", "Mathematik")
        self._speichern("10.11.2026", "30", "Lernen", "Mathematik")
        vorher = zeilen_lesen(self._widget("modul_summen"))

        self._speichern("13.11.2026", "20", "Lernen", "Mathematik")

        self.assertEqual(vorher, [("Mathematik", "75")])
        self.assertEqual(
            zeilen_lesen(self._widget("modul_summen")), [("Mathematik", "95")]
        )
        self.assertEqual(len(self._widget("eintrag_liste").get_children()), 3)
        # Auch der Zielvergleich ist neu berechnet (REQ-04.3).
        self.assertEqual(
            self._widget("zielvergleich").cget("text"),
            "Gelernt 1:35 Stunden von 2:00 Stunden, "
            "noch offen 0:25 Stunden.",
        )

    # TC-I-OBF-36 · UC-01, L-2: nach einem Fehler bleibt die angezeigte
    # Woche unverändert
    def test_fehler_beim_speichern_behaelt_woche(self):
        fenster_erzeugen(self)
        self._widget("woche_vor_knopf").invoke()
        vorher = self._woche()

        self._speichern("13.11.2026", "0", "Arbeit")

        self.meldung.assert_called_once()
        self.assertEqual(self._woche(), vorher)

    # TC-I-OBF-37 · AC-01.4: nach dem Umbenennen zeigen Liste und
    # Übersicht den neuen Namen, die Summe bleibt 75 Minuten
    def test_umbenennen_aktualisiert_uebersicht(self):
        fenster_erzeugen(self)
        self._modul_anlegen("Mathe")
        self._speichern("09.11.2026", "45", "Lernen", "Mathe")
        self._speichern("10.11.2026", "30", "Lernen", "Mathe")

        liste = self._widget("modul_liste")
        liste.selection_set(liste.get_children()[0])
        # <<TreeviewSelect>> wird erst in der Ereignisschleife
        # verarbeitet.
        self.wurzel.update()
        eingeben(self._widget("neuer_name_eingabe"), "Mathematik 1")
        self._widget("umbenennen_knopf").invoke()

        self.assertEqual(
            zeilen_lesen(self._widget("modul_summen")),
            [("Mathematik 1", "75")],
        )
        eintraege = zeilen_lesen(self._widget("eintrag_liste"))
        self.assertEqual(
            [modul for _, _, _, modul in eintraege],
            ["Mathematik 1", "Mathematik 1"],
        )


class TestNeustart(unittest.TestCase):
    """Daten bleiben nach dem Schließen und Neustarten erhalten."""

    def setUp(self):
        ordner = tempfile.TemporaryDirectory()
        self.addCleanup(ordner.cleanup)
        self.datei = str(Path(ordner.name) / "lernzeit.db")
        self.meldung = meldung_abfangen(self)
        bestaetigung_abfangen(self, True)

    def _starten(self, heute=date(2026, 11, 13)):
        self.wurzel = wurzel_erzeugen(self)
        dienste_aufbauen(self, self.datei)
        fenster_erzeugen(self, heute=heute)

    def _widget(self, name):
        return widget_finden(self.wurzel, name)

    def _speichern(self, datum, dauer, kategorie, modul=""):
        eingeben(self._widget("datum_eingabe"), datum)
        eingeben(self._widget("dauer_eingabe"), dauer)
        self._widget("kategorie_auswahl").set(kategorie)
        self._widget("modul_auswahl").set(modul)
        self._widget("speichern_knopf").invoke()

    def _ziel_speichern(self, stunden):
        eingeben(self._widget("ziel_eingabe"), stunden)
        self._widget("ziel_speichern_knopf").invoke()

    def _beenden(self):
        # Wie main nach dem Schließen: Verbindung zu. Das alte Fenster
        # schließt erst die Aufräumfunktion von wurzel_erzeugen.
        self.verbindung.close()

    # TC-I-OBF-38 · AC-06.1, AC-06.3, AC-06.4: Module, Einträge und
    # Ziele nach einem Neustart unverändert, Gelöschtes bleibt gelöscht
    def test_daten_nach_neustart(self):
        self._starten()
        for name in ("Mathematik", "BWL"):
            eingeben(self._widget("name_eingabe"), name)
            self._widget("anlegen_knopf").invoke()
        self._speichern("09.11.2026", "45", "Lernen", "Mathematik")
        self._speichern("10.11.2026", "60", "Lernen", "BWL")
        self._speichern("11.11.2026", "120", "Arbeit")
        self._speichern("12.11.2026", "15", "Freizeit")
        self._ziel_speichern("20")
        self._widget("woche_vor_knopf").invoke()
        self._ziel_speichern("30")
        self._widget("woche_vor_knopf").invoke()
        self._ziel_speichern("25")
        self._widget("ziel_loeschen_knopf").invoke()
        self._widget("woche_zurueck_knopf").invoke()
        self._widget("woche_zurueck_knopf").invoke()
        liste = self._widget("eintrag_liste")
        liste.selection_set(liste.get_children()[3])
        self._widget("loeschen_knopf").invoke()
        self._beenden()

        self._starten()

        self.assertEqual(
            tuple(self._widget("modul_auswahl").cget("values")),
            ("Mathematik", "BWL"),
        )
        self.assertEqual(
            zeilen_lesen(self._widget("eintrag_liste")),
            [
                ("09.11.2026", "45", "Lernen", "Mathematik"),
                ("10.11.2026", "60", "Lernen", "BWL"),
                ("11.11.2026", "120", "Arbeit", ""),
            ],
        )
        self.assertEqual(self._widget("ziel_eingabe").get(), "20")
        self._widget("woche_vor_knopf").invoke()
        self.assertEqual(self._widget("ziel_eingabe").get(), "30")
        self._widget("woche_vor_knopf").invoke()
        self.assertEqual(self._widget("ziel_eingabe").get(), "")
        self.meldung.assert_not_called()

    # TC-I-OBF-53 · AC-04.9, E9, E11: Ziel für eine künftige Woche
    # festlegen; beim späteren Start in dieser Woche wird es angezeigt,
    # das Ziel der Vorwoche bleibt. Nach der Implementierung ergänzt.
    def test_ziel_kuenftiger_woche_beim_spaeteren_start(self):
        self._starten(heute=date(2026, 12, 2))
        self._ziel_speichern("25")
        self._widget("woche_vor_knopf").invoke()
        self._ziel_speichern("30")
        self._beenden()

        self._starten(heute=date(2026, 12, 7))

        self.assertEqual(
            self._widget("woche_anzeige").cget("text"),
            "KW 50: 07.12.2026 – 13.12.2026",
        )
        self.assertEqual(self._widget("ziel_eingabe").get(), "30")
        self.assertEqual(
            self._widget("ziel_anzeige").cget("text"),
            "Wochenziel dieser Woche: 30 Stunden",
        )
        self.assertEqual(
            self._widget("zielvergleich").cget("text"),
            "Gelernt 0:00 Stunden von 30:00 Stunden, "
            "noch offen 30:00 Stunden.",
        )
        self._widget("woche_zurueck_knopf").invoke()
        self.assertEqual(
            self._widget("woche_anzeige").cget("text"),
            "KW 49: 30.11.2026 – 06.12.2026",
        )
        self.assertEqual(self._widget("ziel_eingabe").get(), "25")
        ziele = self.verbindung.execute(
            "SELECT montag, ziel_minuten FROM wochenziel ORDER BY montag"
        ).fetchall()
        self.assertEqual(
            [tuple(zeile) for zeile in ziele],
            [("2026-11-30", 1500), ("2026-12-07", 1800)],
        )
        self.meldung.assert_not_called()
