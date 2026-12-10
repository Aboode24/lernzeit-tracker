"""Oberflächentests zu ModulAnsicht (REQ-01, Issue #25)."""
import unittest
from tkinter import font
from unittest import mock

from src.oberflaeche.modul_ansicht import ModulAnsicht
from tests.oberflaeche_hilfen import (
    dienste_aufbauen,
    eingeben,
    fenster_darstellen,
    meldung_abfangen,
    widget_finden,
    wurzel_erzeugen,
)

NAME_50 = "M" * 50
NAME_51 = "M" * 51


class TestModulAnsicht(unittest.TestCase):

    def setUp(self):
        self.wurzel = wurzel_erzeugen(self)
        dienste_aufbauen(self)
        self.meldung = meldung_abfangen(self)
        self.bei_aenderung = mock.Mock()

    def _ansicht_erzeugen(self):
        return ModulAnsicht(
            self.wurzel, self.modul_service, self.bei_aenderung
        )

    def _widget(self, name):
        return widget_finden(self.wurzel, name)

    def _anlegen(self, name):
        eingeben(self._widget("name_eingabe"), name)
        self._widget("anlegen_knopf").invoke()

    def _listennamen(self):
        liste = self._widget("modul_liste")
        return [liste.set(zeile, "name") for zeile in liste.get_children()]

    def _auswaehlen(self, name):
        liste = self._widget("modul_liste")
        for zeile in liste.get_children():
            if liste.set(zeile, "name") == name:
                liste.selection_set(zeile)
                # <<TreeviewSelect>> wird erst in der Ereignisschleife
                # verarbeitet.
                self.wurzel.update()
                return
        self.fail(f"Modul {name!r} nicht in der Liste")

    def _umbenennen(self, neuer_name):
        eingeben(self._widget("neuer_name_eingabe"), neuer_name)
        self._widget("umbenennen_knopf").invoke()

    # TC-I-OBF-01 · AC-01.1, AC-01.6, AC-01.10 · NAME-G1
    def test_modul_anlegen(self):
        self._ansicht_erzeugen()

        for name, erwartet in (
            ("Mathematik", "Mathematik"),
            ("  Statistik  ", "Statistik"),
            (NAME_50, NAME_50),
        ):
            with self.subTest(name=name):
                self._anlegen(name)
                self.assertEqual(self._listennamen()[-1], erwartet)
                self.assertEqual(self._widget("name_eingabe").get(), "")
                self.assertIn(
                    erwartet, self._widget("modul_status").cget("text")
                )

        self.assertEqual(self.bei_aenderung.call_count, 3)
        self.meldung.assert_not_called()

    # TC-I-OBF-02 · AC-01.2, AC-01.3, AC-01.7 · NAME-U1, U2, U3
    def test_ungueltigen_namen_ablehnen(self):
        self.modul_service.anlegen("Mathematik")
        self._ansicht_erzeugen()

        for name, meldung in (
            ("", "Bitte gib einen Modulnamen ein."),
            ("   ", "Bitte gib einen Modulnamen ein."),
            ("mathematik", "gibt es bereits"),
            (NAME_51, "höchstens 50 Zeichen"),
        ):
            with self.subTest(name=name):
                self.meldung.reset_mock()
                self._anlegen(name)
                self.meldung.assert_called_once()
                self.assertIn(meldung, self.meldung.call_args.args[0])
                self.assertEqual(self._listennamen(), ["Mathematik"])
                # Die Eingabe bleibt zum Korrigieren stehen.
                self.assertEqual(self._widget("name_eingabe").get(), name)
                self.assertEqual(
                    self._widget("modul_status").cget("text"), ""
                )

        self.bei_aenderung.assert_not_called()

    # TC-I-OBF-03 · E22 · Issue #25: vorhandene Module anzeigen
    def test_vorhandene_module_in_reihenfolge_des_anlegens(self):
        for name in ("Statistik", "BWL", "Mathematik"):
            self.modul_service.anlegen(name)

        self._ansicht_erzeugen()

        self.assertEqual(
            self._listennamen(), ["Statistik", "BWL", "Mathematik"]
        )

    # TC-I-OBF-04 · AC-01.4 (Oberflächenteil), AC-01.8, AC-01.12
    def test_modul_umbenennen(self):
        self.modul_service.anlegen("Mathe")
        self.modul_service.anlegen("BWL")
        self._ansicht_erzeugen()

        for alt, neu in (
            ("Mathe", "Mathematik 1"),
            ("Mathematik 1", "MATHEMATIK 1"),
            ("BWL", NAME_50),
        ):
            with self.subTest(alt=alt, neu=neu):
                self._auswaehlen(alt)
                self._umbenennen(neu)
                self.assertIn(neu, self._listennamen())
                self.assertNotIn(alt, self._listennamen())
                self.assertIn(
                    neu, self._widget("modul_status").cget("text")
                )

        # Reihenfolge des Anlegens bleibt (E22)
        self.assertEqual(self._listennamen(), ["MATHEMATIK 1", NAME_50])
        self.assertEqual(self.bei_aenderung.call_count, 3)
        self.meldung.assert_not_called()

    # TC-I-OBF-05 · AC-01.5, AC-01.9, AC-01.11 · NAME-U1, U2, U3
    def test_ungueltiges_umbenennen_ablehnen(self):
        self.modul_service.anlegen("Mathematik")
        self.modul_service.anlegen("BWL")
        self._ansicht_erzeugen()

        for neuer_name, meldung in (
            ("Mathematik", "gibt es bereits"),
            ("", "Bitte gib einen Modulnamen ein."),
            ("   ", "Bitte gib einen Modulnamen ein."),
            (NAME_51, "höchstens 50 Zeichen"),
        ):
            with self.subTest(neuer_name=neuer_name):
                self.meldung.reset_mock()
                self._auswaehlen("BWL")
                self._umbenennen(neuer_name)
                self.meldung.assert_called_once()
                self.assertIn(meldung, self.meldung.call_args.args[0])
                self.assertEqual(
                    self._listennamen(), ["Mathematik", "BWL"]
                )

        self.bei_aenderung.assert_not_called()

    # TC-I-OBF-06 · REQ-01.2 · Umbenennen ohne ausgewähltes Modul
    def test_umbenennen_ohne_auswahl(self):
        self.modul_service.anlegen("Mathematik")
        self._ansicht_erzeugen()

        self._umbenennen("BWL")

        self.meldung.assert_called_once()
        self.assertIn("wähle", self.meldung.call_args.args[0])
        self.assertEqual(self._listennamen(), ["Mathematik"])
        self.bei_aenderung.assert_not_called()

    # TC-I-OBF-07 · UC-05 Schritt 1–2: Auswahl übernimmt den Namen
    def test_auswahl_fuellt_feld_fuer_neuen_namen(self):
        self.modul_service.anlegen("Mathematik")
        self.modul_service.anlegen("BWL")
        self._ansicht_erzeugen()

        self._auswaehlen("BWL")

        self.assertEqual(self._widget("neuer_name_eingabe").get(), "BWL")

    # TC-I-OBF-78 · Issue #74 (AK 8), E22, E14: Anzahl der Module,
    # Hinweis ohne Module; viele Module mit 50 Zeichen vollständig, in
    # der Reihenfolge des Anlegens, das neue Modul sichtbar
    def test_anzahl_hinweis_und_viele_lange_module(self):
        fenster_darstellen(self.wurzel, "720x400")
        self._ansicht_erzeugen()
        self.wurzel.update()
        hinweis = self._widget("modul_liste_leer")
        anfang = (
            self._widget("modul_anzahl").cget("text"),
            hinweis.cget("text"), hinweis.winfo_manager(),
        )
        namen = [f"{NAME_50[:47]} {nummer:02d}" for nummer in range(60)]

        self._anlegen(namen[0])
        eins = self._widget("modul_anzahl").cget("text")
        for name in namen[1:]:
            self._anlegen(name)
        self.wurzel.update()

        self.assertEqual(
            anfang, ("Noch keine Module", "Noch keine Module angelegt.",
                     "place"),
        )
        self.assertEqual(eins, "1 Modul")
        self.assertEqual(
            self._widget("modul_anzahl").cget("text"), "60 Module"
        )
        self.assertEqual(hinweis.winfo_manager(), "")
        self.assertEqual(self._listennamen(), namen)
        liste = self._widget("modul_liste")
        schrift = font.Font(
            root=self.wurzel, name="TkDefaultFont", exists=True
        )
        self.assertGreater(
            int(liste.column("name", "minwidth")), schrift.measure(namen[0])
        )
        self.assertIsNotNone(liste.bbox(liste.get_children()[-1]))
        self.assertEqual(
            self._widget("modul_liste_senkrecht").winfo_manager(), "grid"
        )
        self.assertEqual(
            self._widget("anlegen_knopf").cget("style"), "Primaer.TButton"
        )
