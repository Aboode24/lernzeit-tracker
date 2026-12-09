"""Oberflächentests zur Wochenübersicht (REQ-05, REQ-04.3, Issue #26).

Die Tests bauen das ganze Hauptfenster mit echten Services und einer
Datenbank im Arbeitsspeicher auf, weil erst das Hauptfenster die
Wochenübersicht berechnen lässt und an die Ansichten verteilt.
"""
import unittest
from datetime import date

from tests.oberflaeche_hilfen import (
    dienste_aufbauen,
    fenster_erzeugen,
    meldung_abfangen,
    widget_finden,
    wurzel_erzeugen,
    zeilen_lesen,
)

# Beispielwoche der Anforderungen: KW 46, 09.11.–15.11.2026
WOCHE_46 = "KW 46: 09.11.2026 – 15.11.2026"
KEIN_ZIEL = "Für diese Woche ist kein Wochenziel festgelegt."
# Späterer Tag als „heute“ für das Eintragen über den Service, damit
# auch Einträge nach dem 13.11.2026 erlaubt sind (E13)
SPAETER = date(2026, 12, 31)


class TestWochenuebersicht(unittest.TestCase):

    def setUp(self):
        self.wurzel = wurzel_erzeugen(self)
        dienste_aufbauen(self)
        self.meldung = meldung_abfangen(self)

    def _widget(self, name):
        return widget_finden(self.wurzel, name)

    def _modul(self, name):
        self.modul_service.anlegen(name)
        return self.modul_service.alle_laden()[-1].modul_id

    def _eintragen(self, datum, dauer, kategorie, modul_id=None):
        self.aktivitaet_service.eintragen(
            datum, dauer, kategorie, modul_id, SPAETER
        )

    def _ziel(self, montag, stunden):
        self.wochenziel_service.festlegen(montag, stunden)

    # TC-I-OBF-25 · AC-06.2, AC-05.4, AC-04.6, E11: Start mit leerer
    # Datenbank zeigt die aktuelle Woche ohne Fehler
    def test_start_mit_leerer_woche(self):
        fenster_erzeugen(self)

        self.assertEqual(self._widget("woche_anzeige").cget("text"), WOCHE_46)
        self.assertEqual(zeilen_lesen(self._widget("eintrag_liste")), [])
        self.assertEqual(zeilen_lesen(self._widget("modul_summen")), [])
        self.assertEqual(
            zeilen_lesen(self._widget("kategorie_summen")),
            [("Lernen", "0"), ("Arbeit", "0"), ("Freizeit", "0"),
             ("Sonstiges", "0")],
        )
        self.assertEqual(self._widget("zielvergleich").cget("text"), KEIN_ZIEL)
        self.meldung.assert_not_called()

    # TC-I-OBF-26 · AC-05.1, AC-05.2, E22: Lernzeit je Modul und Zeit
    # je Kategorie
    def test_summen_je_modul_und_kategorie(self):
        mathematik = self._modul("Mathematik")
        bwl = self._modul("BWL")
        self._eintragen("09.11.2026", "45", "Lernen", mathematik)
        self._eintragen("10.11.2026", "30", "Lernen", mathematik)
        self._eintragen("11.11.2026", "60", "Lernen", bwl)
        self._eintragen("12.11.2026", "120", "Arbeit")
        self._eintragen("13.11.2026", "90", "Freizeit")
        # Modul ohne Lernzeit in dieser Woche erscheint nicht (E22)
        self._modul("Statistik")

        fenster_erzeugen(self)

        self.assertEqual(
            zeilen_lesen(self._widget("modul_summen")),
            [("Mathematik", "75"), ("BWL", "60")],
        )
        self.assertEqual(
            zeilen_lesen(self._widget("kategorie_summen")),
            [("Lernen", "135"), ("Arbeit", "120"), ("Freizeit", "90"),
             ("Sonstiges", "0")],
        )

    # TC-I-OBF-27 · AC-05.8, AC-02.1, E21: Liste der Einträge mit
    # Datum, Dauer, Kategorie und Modul, sortiert nach Datum
    def test_liste_der_eintraege(self):
        mathematik = self._modul("Mathematik")
        self._eintragen("12.11.2026", "30", "Lernen", mathematik)
        self._eintragen("10.11.2026", "60", "Arbeit")
        self._eintragen("12.11.2026", "45", "Freizeit")
        self._eintragen("12.11.2026", "120", "Sonstiges")

        fenster_erzeugen(self)

        self.assertEqual(
            zeilen_lesen(self._widget("eintrag_liste")),
            [
                ("10.11.2026", "60", "Arbeit", ""),
                ("12.11.2026", "30", "Lernen", "Mathematik"),
                ("12.11.2026", "45", "Freizeit", ""),
                ("12.11.2026", "120", "Sonstiges", ""),
            ],
        )

    # TC-I-OBF-28 · AC-05.3, E10: Sonntag und Montag gehören zu
    # verschiedenen Wochen
    def test_wochengrenze_sonntag_montag(self):
        mathematik = self._modul("Mathematik")
        self._eintragen("15.11.2026", "30", "Lernen", mathematik)
        self._eintragen("16.11.2026", "40", "Lernen", mathematik)
        fenster_erzeugen(self)

        self.assertEqual(
            zeilen_lesen(self._widget("modul_summen")), [("Mathematik", "30")]
        )
        self._widget("woche_vor_knopf").invoke()

        self.assertEqual(
            self._widget("woche_anzeige").cget("text"),
            "KW 47: 16.11.2026 – 22.11.2026",
        )
        self.assertEqual(
            zeilen_lesen(self._widget("modul_summen")), [("Mathematik", "40")]
        )
        self.assertEqual(
            zeilen_lesen(self._widget("eintrag_liste")),
            [("16.11.2026", "40", "Lernen", "Mathematik")],
        )

    # TC-I-OBF-29 · AC-04.3, AC-04.5: Ziel noch nicht erreicht; Arbeit
    # zählt nicht zur Lernzeit
    def test_zielvergleich_unter_dem_ziel(self):
        mathematik = self._modul("Mathematik")
        self._eintragen("09.11.2026", "75", "Lernen", mathematik)
        self._ziel(date(2026, 11, 9), "3")
        fenster_erzeugen(self)
        vorher = self._widget("zielvergleich").cget("text")

        self._eintragen("10.11.2026", "120", "Arbeit")
        self._widget("woche_vor_knopf").invoke()
        self._widget("woche_zurueck_knopf").invoke()

        self.assertEqual(
            vorher,
            "Gelernt 1:15 Stunden von 3:00 Stunden, "
            "noch offen 1:45 Stunden.",
        )
        self.assertEqual(self._widget("zielvergleich").cget("text"), vorher)

    # TC-I-OBF-30 · AC-04.22, AC-04.4, E20: genau am Ziel und darüber
    # „Ziel erreicht“, offene Zeit nie negativ (VGL-G2, VGL-G3)
    def test_ziel_erreicht_genau_und_darueber(self):
        mathematik = self._modul("Mathematik")
        self._ziel(date(2026, 11, 9), "3")
        faelle = (
            ("180", "Ziel erreicht: gelernt 3:00 Stunden von 3:00 Stunden, "
                    "noch offen 0:00 Stunden."),
            ("20", "Ziel erreicht: gelernt 3:20 Stunden von 3:00 Stunden, "
                   "noch offen 0:00 Stunden."),
        )
        fenster = fenster_erzeugen(self)
        for dauer, erwartet in faelle:
            with self.subTest(lernzeit_dazu=dauer):
                self._eintragen("09.11.2026", dauer, "Lernen", mathematik)
                fenster.woche_anzeigen(date(2026, 11, 13))

                self.assertEqual(
                    self._widget("zielvergleich").cget("text"), erwartet
                )

    # TC-I-OBF-31 · AC-04.15: Lernzeit aller Module zählt gemeinsam
    def test_zielvergleich_mehrere_module(self):
        mathematik = self._modul("Mathematik")
        bwl = self._modul("BWL")
        self._eintragen("09.11.2026", "45", "Lernen", mathematik)
        self._eintragen("10.11.2026", "30", "Lernen", bwl)
        self._ziel(date(2026, 11, 9), "5")

        fenster_erzeugen(self)

        self.assertEqual(
            self._widget("zielvergleich").cget("text"),
            "Gelernt 1:15 Stunden von 5:00 Stunden, "
            "noch offen 3:45 Stunden.",
        )

    # TC-I-OBF-32 · AC-04.6, E9: Woche ohne Ziel zeigt den Hinweis und
    # trotzdem die Summen; das Ziel der Vorwoche wird nicht übernommen
    def test_woche_ohne_ziel(self):
        self._ziel(date(2026, 11, 9), "20")
        self._eintragen("17.11.2026", "120", "Arbeit")
        fenster_erzeugen(self)

        self._widget("woche_vor_knopf").invoke()

        self.assertEqual(self._widget("zielvergleich").cget("text"), KEIN_ZIEL)
        self.assertIn(
            ("Arbeit", "120"), zeilen_lesen(self._widget("kategorie_summen"))
        )
