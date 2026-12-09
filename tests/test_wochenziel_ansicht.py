"""Oberflächentests zum Wochenziel (REQ-04.1, REQ-04.2, Issue #26).

Wie bei der Wochenübersicht arbeiten die Tests mit dem ganzen
Hauptfenster, echten Services und einer Datenbank im Arbeitsspeicher.
Heute ist der 13.11.2026; angezeigt wird zuerst KW 46.
"""
import unittest
from datetime import date

from src.logik.wochenziele import stunden_pruefen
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

KW_45 = date(2026, 11, 2)
KW_46 = date(2026, 11, 9)
KW_47 = date(2026, 11, 16)
KEIN_ZIEL = "Für diese Woche ist kein Wochenziel festgelegt."
OHNE_ZIEL = "Noch kein Wochenziel festgelegt."
ZIEL_SQL = "SELECT montag, ziel_minuten FROM wochenziel ORDER BY montag"


class TestWochenziel(unittest.TestCase):

    def setUp(self):
        self.wurzel = wurzel_erzeugen(self)
        dienste_aufbauen(self)
        self.meldung = meldung_abfangen(self)

    def _widget(self, name):
        return widget_finden(self.wurzel, name)

    def _ziel_speichern(self, eingabe):
        eingeben(self._widget("ziel_eingabe"), eingabe)
        self._widget("ziel_speichern_knopf").invoke()

    def _ziel_anzeige(self):
        return self._widget("ziel_anzeige").cget("text")

    def _ziele(self):
        return self.verbindung.execute(ZIEL_SQL).fetchall()

    def _vor(self):
        self._widget("woche_vor_knopf").invoke()

    def _zurueck(self):
        self._widget("woche_zurueck_knopf").invoke()

    # TC-I-OBF-39 · AC-04.1, AC-04.16 bis AC-04.18 · ZIEL-G1 bis G4:
    # Ziel erstmals festlegen, Grenzwerte 1 und 168, Leerzeichen
    def test_ziel_festlegen_und_grenzwerte(self):
        fenster_erzeugen(self)
        self.assertEqual(self._ziel_anzeige(), OHNE_ZIEL)
        faelle = (
            ("20", "20", "Wochenziel dieser Woche: 20 Stunden", 1200),
            ("1", "1", "Wochenziel dieser Woche: 1 Stunde", 60),
            ("168", "168", "Wochenziel dieser Woche: 168 Stunden", 10080),
            (" 20 ", "20", "Wochenziel dieser Woche: 20 Stunden", 1200),
        )
        for eingabe, feld, anzeige, minuten in faelle:
            with self.subTest(eingabe=eingabe):
                self._ziel_speichern(eingabe)

                self.assertEqual(self._widget("ziel_eingabe").get(), feld)
                self.assertEqual(self._ziel_anzeige(), anzeige)
                self.assertEqual(self._ziele(), [("2026-11-09", minuten)])
        self.meldung.assert_not_called()

    # TC-I-OBF-40 · AC-04.2 · ZIEL-U1 bis U5: ungültiges Ziel wird
    # abgelehnt, das bisherige Ziel bleibt
    def test_ungueltiges_ziel_ablehnen(self):
        self.wochenziel_service.festlegen(KW_46, "20")
        fenster_erzeugen(self)
        for eingabe in ("0", "-3", "169", "2,5", "2.5", "abc", ""):
            with self.subTest(eingabe=eingabe):
                self.meldung.reset_mock()
                with self.assertRaises(ValueError) as erwartet:
                    stunden_pruefen(eingabe)

                self._ziel_speichern(eingabe)

                self.meldung.assert_called_once_with(str(erwartet.exception))
                self.assertEqual(self._ziele(), [("2026-11-09", 1200)])
                self.assertEqual(
                    self._ziel_anzeige(), "Wochenziel dieser Woche: 20 Stunden"
                )

    # TC-I-OBF-41 · AC-04.7, AC-04.8, AC-04.10, AC-04.13, AC-04.19,
    # E9, E11: Ziel ändern und in vergangener, aktueller und künftiger
    # Woche festlegen; andere Wochen bleiben unverändert
    def test_ziel_je_woche_getrennt(self):
        self.wochenziel_service.festlegen(KW_46, "25")
        fenster_erzeugen(self)

        self._vor()
        self._ziel_speichern("30")
        self._zurueck()
        anzeige_kw46 = self._ziel_anzeige()
        self._ziel_speichern("35")
        self._zurueck()
        self._ziel_speichern("10")

        self.assertEqual(anzeige_kw46, "Wochenziel dieser Woche: 25 Stunden")
        self.assertEqual(
            self._ziele(),
            [("2026-11-02", 600), ("2026-11-09", 2100),
             ("2026-11-16", 1800)],
        )
        self._vor()
        self._vor()
        self.assertEqual(self._widget("ziel_eingabe").get(), "30")

    # TC-I-OBF-42 · AC-04.6, E9: Woche ohne Ziel hat ein leeres Feld,
    # Löschen ist nicht möglich
    def test_woche_ohne_ziel(self):
        self.wochenziel_service.festlegen(KW_46, "20")
        fenster_erzeugen(self)

        self._vor()

        self.assertEqual(self._widget("ziel_eingabe").get(), "")
        self.assertEqual(self._ziel_anzeige(), OHNE_ZIEL)
        self.assertEqual(
            str(self._widget("ziel_loeschen_knopf").cget("state")), "disabled"
        )
        self._zurueck()
        self.assertEqual(
            str(self._widget("ziel_loeschen_knopf").cget("state")), "normal"
        )

    # TC-I-OBF-43 · AC-04.11, AC-04.12, AC-04.14, E17: Ziel nach
    # bestätigter Sicherheitsabfrage löschen; Einträge und andere Ziele
    # bleiben
    def test_ziel_loeschen_bestaetigt(self):
        self.modul_service.anlegen("Mathematik")
        modul_id = self.modul_service.alle_laden()[0].modul_id
        self.aktivitaet_service.eintragen(
            "10.11.2026", "45", "Lernen", modul_id, date(2026, 11, 13)
        )
        self.aktivitaet_service.eintragen(
            "11.11.2026", "120", "Arbeit", None, date(2026, 11, 13)
        )
        for montag, stunden in ((KW_45, "20"), (KW_46, "25"), (KW_47, "30")):
            self.wochenziel_service.festlegen(montag, stunden)
        bestaetigung = bestaetigung_abfangen(self, True)
        fenster_erzeugen(self)

        self._widget("ziel_loeschen_knopf").invoke()

        bestaetigung.assert_called_once()
        self.assertIn("Wochenziel", bestaetigung.call_args.args[0])
        self.assertEqual(self._widget("zielvergleich").cget("text"), KEIN_ZIEL)
        self.assertEqual(self._ziel_anzeige(), OHNE_ZIEL)
        self.assertEqual(
            self._ziele(), [("2026-11-02", 1200), ("2026-11-16", 1800)]
        )
        self.assertEqual(
            zeilen_lesen(self._widget("modul_summen")), [("Mathematik", "45")]
        )
        self.assertEqual(len(self._widget("eintrag_liste").get_children()), 2)

    # TC-I-OBF-44 · AC-04.21, E17: Sicherheitsabfrage abbrechen, das
    # Ziel bleibt
    def test_ziel_loeschen_abgebrochen(self):
        self.wochenziel_service.festlegen(KW_46, "25")
        bestaetigung = bestaetigung_abfangen(self, False)
        fenster_erzeugen(self)

        self._widget("ziel_loeschen_knopf").invoke()

        bestaetigung.assert_called_once()
        self.assertEqual(self._ziele(), [("2026-11-09", 1500)])
        self.assertEqual(
            self._ziel_anzeige(), "Wochenziel dieser Woche: 25 Stunden"
        )

    # TC-I-OBF-45 · AC-04.20, E16: nach dem Löschen kann wieder ein
    # Ziel festgelegt werden
    def test_ziel_nach_loeschen_neu_festlegen(self):
        self.wochenziel_service.festlegen(KW_46, "20")
        bestaetigung_abfangen(self, True)
        fenster_erzeugen(self)
        self._widget("ziel_loeschen_knopf").invoke()

        self._ziel_speichern("18")

        self.assertEqual(self._ziele(), [("2026-11-09", 1080)])
        self.assertEqual(
            self._widget("zielvergleich").cget("text"),
            "Gelernt 0:00 Stunden von 18:00 Stunden, "
            "noch offen 18:00 Stunden.",
        )
