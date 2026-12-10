"""Oberflächentests zur Wochenübersicht (REQ-05, REQ-04.3, Issue #26).

Die Tests bauen das ganze Hauptfenster mit echten Services und einer
Datenbank im Arbeitsspeicher auf, weil erst das Hauptfenster die
Wochenübersicht berechnen lässt und an die Ansichten verteilt.
"""
import unittest
from datetime import date
from tkinter import font

from tests.oberflaeche_hilfen import (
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


# Seit #74: Kennzahlen, Prozentwert und Balken des Dashboards
KENNZAHLEN = (
    "kennzahl_gelernt", "kennzahl_ziel", "kennzahl_offen",
    "fortschritt_prozent",
)
NAME_50 = "Grundlagen der Wirtschaftsinformatik und Statistik"


class TestDashboard(unittest.TestCase):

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

    def _werte(self):
        return tuple(self._widget(name).cget("text") for name in KENNZAHLEN)

    def _anteil(self):
        """Gefüllter Anteil des Balkens, None ohne Füllung."""
        leinwand = self._widget("ziel_fortschritt")
        fuellung = leinwand.bbox("fuellung")
        if fuellung is None:
            return None
        spur = leinwand.bbox("spur")
        return round((fuellung[2] - fuellung[0]) / (spur[2] - spur[0]), 2)

    # TC-I-OBF-72 · Issue #74 (AK 3, AK 4), AC-04.6: ohne Ziel keine
    # Prozentangabe und kein gefüllter Balken; mit Ziel und ohne
    # Lernzeit 0 %
    def test_ohne_ziel_und_null_prozent(self):
        mathematik = self._modul("Mathematik")
        self._eintragen("10.11.2026", "45", "Lernen", mathematik)
        self.wochenziel_service.festlegen(date(2026, 11, 16), "3")
        fenster_erzeugen(self)

        ohne_ziel = (self._werte(), self._anteil())
        hinweis = self._widget("kennzahl_ziel_hinweis").cget("text")
        self._widget("woche_vor_knopf").invoke()

        self.assertEqual(ohne_ziel, (("0:45 h", "–", "–", "–"), None))
        self.assertEqual(hinweis, "Kein Wochenziel festgelegt")
        self.assertEqual(self._werte(), ("0:00 h", "3:00 h", "3:00 h", "0 %"))
        self.assertIsNone(self._anteil())

    # TC-I-OBF-73 · Issue #74 (AK 4), AC-04.3, AC-04.4, AC-04.22, E20:
    # teilweise (95 von 180 Minuten = 53 %), genau erreicht und
    # überschritten; „Ziel erreicht“ bleibt ausdrücklich sichtbar
    def test_teilweise_genau_und_ueberschritten(self):
        mathematik = self._modul("Mathematik")
        self.wochenziel_service.festlegen(date(2026, 11, 9), "3")
        fenster = fenster_erzeugen(self)
        faelle = (
            ("95", ("1:35 h", "3:00 h", "1:25 h", "53 %"), 0.53, False),
            ("85", ("3:00 h", "3:00 h", "0:00 h", "✓ 100 %"), 1.0, True),
            ("20", ("3:20 h", "3:00 h", "0:00 h", "✓ 111 %"), 1.0, True),
        )
        for dauer, werte, anteil, erreicht in faelle:
            with self.subTest(dazu=dauer):
                self._eintragen("10.11.2026", dauer, "Lernen", mathematik)
                fenster.woche_anzeigen(date(2026, 11, 10))

                self.assertEqual(self._werte(), werte)
                self.assertEqual(self._anteil(), anteil)
                offen = self._widget("kennzahl_offen_hinweis").cget("text")
                vergleich = self._widget("zielvergleich").cget("text")
                self.assertEqual("Ziel erreicht" in offen, erreicht)
                self.assertEqual(
                    vergleich.startswith("Ziel erreicht:"), erreicht
                )

    # TC-I-OBF-74 · Issue #74 (AK 4, AK 11), AC-05.5, AC-07.1,
    # AC-04.13, AC-04.11: Dashboard nach Speichern, Löschen (wieder
    # unter dem Ziel), Ziel ändern und Ziel löschen über die Oberfläche
    def test_aktualisierung_ueber_die_oberflaeche(self):
        mathematik = self._modul("Mathematik")
        self._eintragen("10.11.2026", "95", "Lernen", mathematik)
        self.wochenziel_service.festlegen(date(2026, 11, 9), "3")
        bestaetigung_abfangen(self, True)
        fenster_erzeugen(self)

        eingeben(self._widget("dauer_eingabe"), "85")
        self._widget("modul_auswahl").set("Mathematik")
        self._widget("speichern_knopf").invoke()
        nach_speichern = self._werte()
        liste = self._widget("eintrag_liste")
        zeile = [kennung for kennung in liste.get_children()
                 if liste.set(kennung, "dauer") == "85"][0]
        liste.selection_set(zeile)
        self._widget("loeschen_knopf").invoke()
        nach_loeschen = (self._werte(), self._anteil())
        eingeben(self._widget("ziel_eingabe"), "2")
        self._widget("ziel_speichern_knopf").invoke()
        nach_aendern = self._werte()
        self._widget("ziel_loeschen_knopf").invoke()

        self.assertEqual(
            nach_speichern, ("3:00 h", "3:00 h", "0:00 h", "✓ 100 %")
        )
        self.assertEqual(
            nach_loeschen, (("1:35 h", "3:00 h", "1:25 h", "53 %"), 0.53)
        )
        self.assertEqual(nach_aendern, ("1:35 h", "2:00 h", "0:25 h", "79 %"))
        self.assertEqual(self._werte(), ("1:35 h", "–", "–", "–"))
        self.assertIsNone(self._anteil())
        self.assertEqual(self._widget("zielvergleich").cget("text"), KEIN_ZIEL)
        self.meldung.assert_not_called()

    # TC-I-OBF-75 · Issue #74 (AK 8), AC-05.2, AC-05.4, E22, E14: alle
    # vier Kategorien mit Farbmarke; viele Module und Namen mit 50
    # Zeichen vollständig und in der Reihenfolge des Anlegens
    def test_kategorien_und_viele_lange_module(self):
        namen = [f"Modul {nummer:02d}" for nummer in range(1, 31)]
        namen.append(NAME_50)
        for nummer, name in enumerate(namen):
            modul_id = self._modul(name)
            self._eintragen(
                f"{9 + nummer % 5:02d}.11.2026", str(nummer + 1), "Lernen",
                modul_id,
            )
        fenster_erzeugen(self)

        summen = self._widget("modul_summen")
        self.assertEqual(
            zeilen_lesen(summen),
            [(name, str(nummer + 1)) for nummer, name in enumerate(namen)],
        )
        schrift = font.Font(
            root=self.wurzel, name="TkDefaultFont", exists=True
        )
        self.assertGreater(
            int(summen.column("name", "minwidth")), schrift.measure(NAME_50)
        )
        kategorien = self._widget("kategorie_summen")
        self.assertEqual(
            [name for name, _ in zeilen_lesen(kategorien)],
            ["Lernen", "Arbeit", "Freizeit", "Sonstiges"],
        )
        for zeile in kategorien.get_children():
            self.assertTrue(str(kategorien.item(zeile, "image")))
        self.assertEqual(self._widget("modul_summen_leer").winfo_manager(), "")
        self._widget("woche_vor_knopf").invoke()
        self.assertEqual(
            self._widget("modul_summen_leer").winfo_manager(), "place"
        )

    def _spur_und_fuellung(self):
        """Breite der Leinwand, Länge von Spur und Füllung in Pixeln."""
        leinwand = self._widget("ziel_fortschritt")
        self.wurzel.update()
        laengen = []
        for markierung in ("spur", "fuellung"):
            rahmen = leinwand.bbox(markierung)
            # bbox ist an jeder Seite 1 Pixel größer als das Element
            laengen.append(None if rahmen is None
                           else rahmen[2] - rahmen[0] - 2)
        return leinwand.winfo_width(), laengen[0], laengen[1]

    # TC-I-OBF-82 · Issue #74 (AK 4), E20: der Balken nutzt die ganze
    # Breite, auch wenn die Übersicht aktualisiert wird, während ein
    # anderer Bereich sichtbar ist, und nach Größen- und Zieländerung;
    # bei erreichtem Ziel ist er ganz gefüllt (Befund aus den Bildern)
    def test_balken_fuellt_die_ganze_breite(self):
        self._modul("Mathematik")
        fenster_erzeugen(self)
        fenster_darstellen(self.wurzel, "980x680")
        self._widget("nav_wochenuebersicht").invoke()
        eingeben(self._widget("ziel_eingabe"), "3")
        self._widget("ziel_speichern_knopf").invoke()
        nach_ziel = self._spur_und_fuellung()
        self._widget("nav_aktivitaet").invoke()
        eingeben(self._widget("dauer_eingabe"), "180")
        self._widget("modul_auswahl").set("Mathematik")
        self._widget("speichern_knopf").invoke()
        self._widget("nav_wochenuebersicht").invoke()
        nach_speichern = self._spur_und_fuellung()
        self.wurzel.geometry("1100x700")
        nach_groesse = self._spur_und_fuellung()
        eingeben(self._widget("ziel_eingabe"), "6")
        self._widget("ziel_speichern_knopf").invoke()
        halb = self._spur_und_fuellung()

        breite, spur, fuellung = nach_ziel
        self.assertGreater(breite, 300)
        self.assertEqual((spur, fuellung), (breite, None))
        for name, (breite, spur, fuellung) in (
            ("nach dem Speichern", nach_speichern),
            ("nach der Größenänderung", nach_groesse),
        ):
            with self.subTest(name):
                self.assertEqual((spur, fuellung), (breite, breite))
        breite, spur, fuellung = halb
        self.assertEqual(spur, breite)
        self.assertAlmostEqual(fuellung / breite, 0.5, delta=0.01)
        self.assertEqual(self._werte()[3], "50 %")
