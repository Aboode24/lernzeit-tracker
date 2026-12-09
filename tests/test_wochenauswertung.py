"""Tests zu WochenuebersichtService und den Lesemethoden (REQ-05).

Integrationstests nach Testkonzept 6.2 („Wochenübersicht“) mit
SQLite im Arbeitsspeicher. Die Einträge werden wie in der App über
den AktivitaetService gespeichert. Den Zielvergleich prüfen seit #52
die Unit-Tests TC-U-VGL-01 bis 03 (Testkonzept 6.1) und die
Integrationstests TC-I-UEB-05 bis 09 (REQ-04.3).
"""
import unittest
from datetime import date

from src.datenobjekte import Aktivitaet
from src.logik.aktivitaeten import AktivitaetService
from src.logik.module import ModulService
from src.logik.wochenauswertung import (
    WochenuebersichtService,
    fehlende_minuten_berechnen,
)
from src.logik.wochenziele import WochenzielService
from src.speicherung.aktivitaet_repository import AktivitaetRepository
from src.speicherung.datenbank import tabellen_anlegen, verbindung_oeffnen
from src.speicherung.modul_repository import ModulRepository
from src.speicherung.wochenziel_repository import WochenzielRepository

# Beispielwoche KW 46 aus REQ-05 und die folgende KW 47
KW_46 = date(2026, 11, 9)
KW_47 = date(2026, 11, 16)

# KW 48 und KW 49 aus REQ-04 (AC-04.6, AC-04.15)
KW_48 = date(2026, 11, 23)
KW_49 = date(2026, 11, 30)

# Montage um den Jahreswechsel: KW 53/2026 und KW 1/2027 (E10)
KW_53_2026 = date(2026, 12, 28)
KW_1_2027 = date(2027, 1, 4)

# „heute“ für das Eintragen; alle Tage der Tests liegen davor (E13)
HEUTE = date(2026, 11, 20)

# „heute“ für Einträge in KW 49, wie in AC-04.1 der 02.12.2026
HEUTE_KW_49 = date(2026, 12, 2)

# Modul-IDs in der Reihenfolge des Anlegens in setUp
MATHEMATIK = 1
BWL = 2

# Alle vier Kategorien ohne Zeit, in der Reihenfolge von KATEGORIEN
ALLE_KATEGORIEN_NULL = (
    ("Lernen", 0), ("Arbeit", 0), ("Freizeit", 0), ("Sonstiges", 0)
)


class TestFehlendeMinutenBerechnen(unittest.TestCase):
    """Unit-Tests zu fehlende_minuten_berechnen (Issue #52)."""

    # TC-U-VGL-01 · AC-04.3 · VGL-1: unter dem Ziel
    def test_unter_dem_ziel(self):
        self.assertEqual(fehlende_minuten_berechnen(75, 180), 105)

    # TC-U-VGL-02 · AC-04.22, E20 · Grenzwerte Ziel − 1, Ziel, Ziel + 1
    def test_grenzwerte_um_das_ziel(self):
        for lernzeit, erwartet in ((179, 1), (180, 0), (181, 0)):
            with self.subTest(lernzeit=lernzeit):
                self.assertEqual(
                    fehlende_minuten_berechnen(lernzeit, 180), erwartet
                )

    # TC-U-VGL-03 · AC-04.4 · VGL-3: über dem Ziel, nie negativ
    def test_ueber_dem_ziel_nie_negativ(self):
        self.assertEqual(fehlende_minuten_berechnen(200, 180), 0)


class TestWochenuebersichtBerechnen(unittest.TestCase):
    """Integrationstests zu REQ-05.2, REQ-05.3 (#22) und REQ-04.3 (#52)."""

    def setUp(self):
        self.verbindung = verbindung_oeffnen(":memory:")
        self.addCleanup(self.verbindung.close)
        tabellen_anlegen(self.verbindung)
        modul_repository = ModulRepository(self.verbindung)
        aktivitaet_repository = AktivitaetRepository(self.verbindung)
        wochenziel_repository = WochenzielRepository(self.verbindung)
        self.modul_service = ModulService(modul_repository)
        self.modul_service.anlegen("Mathematik")
        self.modul_service.anlegen("BWL")
        self.aktivitaet_service = AktivitaetService(
            aktivitaet_repository, modul_repository
        )
        # Ziele werden wie in der App über den WochenzielService
        # festgelegt (Eingabe in Stunden, gespeichert in Minuten).
        self.ziel_service = WochenzielService(wochenziel_repository)
        self.service = WochenuebersichtService(
            aktivitaet_repository, wochenziel_repository
        )

    def _eintragen(self, datum, minuten, kategorie="Lernen",
                   modul_id=MATHEMATIK, heute=HEUTE):
        # Andere Kategorien als Lernen haben kein Modul (E4).
        if kategorie != "Lernen":
            modul_id = None
        self.aktivitaet_service.eintragen(
            datum, str(minuten), kategorie, modul_id, heute
        )

    # TC-I-UEB-01 · AC-05.1
    def test_lernzeit_je_modul(self):
        self._eintragen("10.11.2026", 45)
        self._eintragen("11.11.2026", 30)
        self._eintragen("12.11.2026", 60, modul_id=BWL)

        uebersicht = self.service.berechnen(KW_46)

        self.assertEqual(
            uebersicht.lernzeit_je_modul,
            (("Mathematik", 75), ("BWL", 60))
        )
        self.assertEqual(uebersicht.lernzeit_minuten, 135)

    # TC-I-UEB-02 · AC-05.2
    def test_zeit_je_kategorie(self):
        self._eintragen("10.11.2026", 45)
        self._eintragen("11.11.2026", 30)
        self._eintragen("12.11.2026", 60, modul_id=BWL)
        self._eintragen("12.11.2026", 120, kategorie="Arbeit")
        self._eintragen("14.11.2026", 90, kategorie="Freizeit")

        uebersicht = self.service.berechnen(KW_46)

        self.assertEqual(
            uebersicht.zeit_je_kategorie,
            (("Lernen", 135), ("Arbeit", 120), ("Freizeit", 90),
             ("Sonstiges", 0))
        )
        # Arbeit und Freizeit zählen nicht als Lernzeit.
        self.assertEqual(uebersicht.lernzeit_minuten, 135)
        self.assertEqual(
            uebersicht.lernzeit_je_modul,
            (("Mathematik", 75), ("BWL", 60))
        )

    # TC-I-UEB-03 · AC-05.3 · Wochengrenze Sonntag/Montag (E10)
    def test_sonntag_und_montag_in_verschiedenen_wochen(self):
        self._eintragen("15.11.2026", 30)
        self._eintragen("16.11.2026", 40)

        erste_woche = self.service.berechnen(KW_46)
        zweite_woche = self.service.berechnen(KW_47)

        self.assertEqual(erste_woche.lernzeit_minuten, 30)
        self.assertEqual(
            erste_woche.lernzeit_je_modul, (("Mathematik", 30),)
        )
        self.assertEqual(
            [eintrag.datum for eintrag in erste_woche.eintraege],
            [date(2026, 11, 15)]
        )
        self.assertEqual(zweite_woche.lernzeit_minuten, 40)
        self.assertEqual(
            zweite_woche.lernzeit_je_modul, (("Mathematik", 40),)
        )
        self.assertEqual(
            [eintrag.datum for eintrag in zweite_woche.eintraege],
            [date(2026, 11, 16)]
        )

    # TC-I-UEB-04 · AC-05.4 · leere Woche, auch wenn die Nachbarwochen
    # direkt an den Wochengrenzen Einträge haben
    def test_woche_ohne_eintraege(self):
        for fall in ("ohne Einträge", "Nachbarwochen mit Einträgen"):
            with self.subTest(fall):
                if fall == "Nachbarwochen mit Einträgen":
                    self._eintragen("08.11.2026", 30)
                    self._eintragen("16.11.2026", 40, kategorie="Arbeit")

                uebersicht = self.service.berechnen(KW_46)

                self.assertEqual(uebersicht.lernzeit_je_modul, ())
                self.assertEqual(
                    uebersicht.zeit_je_kategorie, ALLE_KATEGORIEN_NULL
                )
                self.assertEqual(uebersicht.lernzeit_minuten, 0)
                self.assertEqual(uebersicht.eintraege, ())

    # TC-I-UEB-05 · AC-04.3 · VGL-1: Ziel 3 h, 75 Minuten Lernen
    def test_ziel_nicht_erreicht(self):
        self.ziel_service.festlegen(KW_46, "3")
        self._eintragen("10.11.2026", 75)

        uebersicht = self.service.berechnen(KW_46)

        self.assertEqual(uebersicht.lernzeit_minuten, 75)
        self.assertEqual(uebersicht.ziel_minuten, 180)
        self.assertEqual(uebersicht.fehlende_minuten, 105)
        self.assertIs(uebersicht.ziel_erreicht, False)

    # TC-I-UEB-06 · AC-04.22, AC-04.4; E20 · Grenzwerte Ziel − 1,
    # Ziel, Ziel + 1 und deutlich über dem Ziel (VGL-1 bis VGL-3)
    def test_grenzwerte_um_das_ziel(self):
        self.ziel_service.festlegen(KW_46, "3")
        # Die Lernzeit wächst schrittweise: 179, 180, 181, 200 Minuten.
        faelle = ((179, 179, 1, False), (1, 180, 0, True),
                  (1, 181, 0, True), (19, 200, 0, True))
        for minuten, lernzeit, fehlend, erreicht in faelle:
            with self.subTest(lernzeit=lernzeit):
                self._eintragen("11.11.2026", minuten)

                uebersicht = self.service.berechnen(KW_46)

                self.assertEqual(uebersicht.lernzeit_minuten, lernzeit)
                self.assertEqual(uebersicht.fehlende_minuten, fehlend)
                self.assertIs(uebersicht.ziel_erreicht, erreicht)

    # TC-I-UEB-07 · AC-04.5 · nur „Lernen“ zählt für den Vergleich
    def test_arbeit_zaehlt_nicht_zum_ziel(self):
        self.ziel_service.festlegen(KW_46, "3")
        self._eintragen("10.11.2026", 75)
        vorher = self.service.berechnen(KW_46)

        self._eintragen("12.11.2026", 120, kategorie="Arbeit")
        nachher = self.service.berechnen(KW_46)

        for uebersicht in (vorher, nachher):
            self.assertEqual(uebersicht.lernzeit_minuten, 75)
            self.assertEqual(uebersicht.ziel_minuten, 180)
            self.assertEqual(uebersicht.fehlende_minuten, 105)
            self.assertIs(uebersicht.ziel_erreicht, False)
        self.assertEqual(dict(nachher.zeit_je_kategorie)["Arbeit"], 120)

    # TC-I-UEB-08 · AC-04.6 · VGL-4: KW 49 ohne Ziel; das Ziel von
    # KW 48 wird nicht übernommen (E9)
    def test_woche_ohne_ziel(self):
        self.ziel_service.festlegen(KW_48, "20")
        self._eintragen("01.12.2026", 45, heute=HEUTE_KW_49)
        self._eintragen("02.12.2026", 120, kategorie="Arbeit",
                        heute=HEUTE_KW_49)

        kw_49 = self.service.berechnen(KW_49)
        kw_48 = self.service.berechnen(KW_48)

        self.assertIsNone(kw_49.ziel_minuten)
        self.assertIsNone(kw_49.fehlende_minuten)
        self.assertIsNone(kw_49.ziel_erreicht)
        # Die Summen werden trotzdem berechnet.
        self.assertEqual(kw_49.lernzeit_je_modul, (("Mathematik", 45),))
        self.assertEqual(
            kw_49.zeit_je_kategorie,
            (("Lernen", 45), ("Arbeit", 120), ("Freizeit", 0),
             ("Sonstiges", 0))
        )
        self.assertEqual(kw_49.lernzeit_minuten, 45)
        self.assertEqual(len(kw_49.eintraege), 2)
        # KW 48 behält ihr eigenes Ziel.
        self.assertEqual(kw_48.ziel_minuten, 1200)
        self.assertEqual(kw_48.fehlende_minuten, 1200)

    # TC-I-UEB-09 · AC-04.15 · Lernzeit aller Module zählt zum Ziel
    def test_lernzeit_aller_module_zaehlt(self):
        self._eintragen("30.11.2026", 45, heute=HEUTE_KW_49)
        self._eintragen("01.12.2026", 30, modul_id=BWL,
                        heute=HEUTE_KW_49)
        self.ziel_service.festlegen(KW_49, "5")

        uebersicht = self.service.berechnen(KW_49)

        self.assertEqual(
            uebersicht.lernzeit_je_modul, (("Mathematik", 45), ("BWL", 30))
        )
        self.assertEqual(uebersicht.lernzeit_minuten, 75)
        self.assertEqual(uebersicht.ziel_minuten, 300)
        self.assertEqual(uebersicht.fehlende_minuten, 225)
        self.assertIs(uebersicht.ziel_erreicht, False)

    # TC-I-UEB-10 · E22 · nur Module mit Lernzeit in dieser Woche
    def test_modul_ohne_lernzeit_fehlt(self):
        self.modul_service.anlegen("Statistik")
        self._eintragen("10.11.2026", 45)
        # BWL hat nur in der Vorwoche Lernzeit, Statistik gar keine.
        self._eintragen("06.11.2026", 60, modul_id=BWL)

        uebersicht = self.service.berechnen(KW_46)

        self.assertEqual(
            uebersicht.lernzeit_je_modul, (("Mathematik", 45),)
        )

    # TC-I-UEB-11 · AC-05.6 · KW 53 über den Jahreswechsel (E10)
    def test_kalenderwoche_und_datumsbereich(self):
        uebersicht = self.service.berechnen(KW_53_2026)

        self.assertEqual(uebersicht.montag, KW_53_2026)
        self.assertEqual(uebersicht.sonntag, date(2027, 1, 3))
        self.assertEqual(
            (uebersicht.kw_jahr, uebersicht.kw_nummer), (2026, 53)
        )

    # TC-I-UEB-12 · AC-05.8 · E21
    def test_eintraege_nach_datum_und_reihenfolge(self):
        self._eintragen("12.11.2026", 30)
        self._eintragen("10.11.2026", 60, kategorie="Arbeit")
        self._eintragen("12.11.2026", 45, kategorie="Freizeit")

        uebersicht = self.service.berechnen(KW_46)

        self.assertEqual(
            uebersicht.eintraege,
            (Aktivitaet(aktivitaet_id=2, datum=date(2026, 11, 10),
                        dauer_minuten=60, kategorie="Arbeit",
                        modul_id=None, modulname=None),
             Aktivitaet(aktivitaet_id=1, datum=date(2026, 11, 12),
                        dauer_minuten=30, kategorie="Lernen",
                        modul_id=MATHEMATIK, modulname="Mathematik"),
             Aktivitaet(aktivitaet_id=3, datum=date(2026, 11, 12),
                        dauer_minuten=45, kategorie="Freizeit",
                        modul_id=None, modulname=None))
        )

    # TC-I-UEB-13 · MON-U1 · Dienstag und Sonntag statt Montag
    def test_kein_montag(self):
        for tag in (date(2026, 11, 10), date(2026, 11, 15)):
            with self.subTest(tag=tag):
                with self.assertRaises(ValueError):
                    self.service.berechnen(tag)

    # TC-I-UEB-14 (ergänzt mit #22) · AC-05.5 (Logik) · ein neuer
    # Eintrag zählt bei der nächsten Berechnung ohne Neustart mit
    def test_neuer_eintrag_ohne_neustart(self):
        self._eintragen("16.11.2026", 45)
        self._eintragen("17.11.2026", 30)
        vorher = self.service.berechnen(KW_47)

        self._eintragen("20.11.2026", 20)
        nachher = self.service.berechnen(KW_47)

        self.assertEqual(vorher.lernzeit_je_modul, (("Mathematik", 75),))
        self.assertEqual(
            nachher.lernzeit_je_modul, (("Mathematik", 95),)
        )

    # TC-I-UEB-15 (ergänzt mit #22) · E10 · Einträge um den
    # Jahreswechsel zählen zur Woche ihres Montags
    def test_eintraege_ueber_den_jahreswechsel(self):
        heute = date(2027, 1, 8)
        self._eintragen("27.12.2026", 5, heute=heute)
        self._eintragen("31.12.2026", 10, heute=heute)
        self._eintragen("03.01.2027", 25, heute=heute)
        self._eintragen("04.01.2027", 50, heute=heute)

        kw_53 = self.service.berechnen(KW_53_2026)
        kw_1 = self.service.berechnen(KW_1_2027)

        self.assertEqual(kw_53.lernzeit_minuten, 35)
        self.assertEqual(
            [eintrag.datum for eintrag in kw_53.eintraege],
            [date(2026, 12, 31), date(2027, 1, 3)]
        )
        self.assertEqual(kw_1.lernzeit_minuten, 50)
        self.assertEqual((kw_1.kw_jahr, kw_1.kw_nummer), (2027, 1))

    # TC-I-UEB-16 (ergänzt mit #22) · AC-07.1 (Logik) · nach dem
    # Löschen zählt die nächste Berechnung den Eintrag nicht mehr
    def test_neu_berechnen_nach_loeschen(self):
        self._eintragen("12.11.2026", 45)
        self._eintragen("13.11.2026", 30)
        vorher = self.service.berechnen(KW_46)
        # Die ID kommt aus der Übersicht selbst, nicht per SQL.
        geloeschte_id = next(eintrag.aktivitaet_id
                             for eintrag in vorher.eintraege
                             if eintrag.dauer_minuten == 30)

        self.aktivitaet_service.loeschen(geloeschte_id)
        nachher = self.service.berechnen(KW_46)

        self.assertEqual(vorher.lernzeit_je_modul, (("Mathematik", 75),))
        self.assertEqual(dict(vorher.zeit_je_kategorie)["Lernen"], 75)
        self.assertEqual(len(vorher.eintraege), 2)
        self.assertEqual(
            nachher.lernzeit_je_modul, (("Mathematik", 45),)
        )
        self.assertEqual(dict(nachher.zeit_je_kategorie)["Lernen"], 45)
        self.assertEqual(
            [(eintrag.datum, eintrag.dauer_minuten)
             for eintrag in nachher.eintraege],
            [(date(2026, 11, 12), 45)]
        )
        self.assertNotIn(
            geloeschte_id,
            [eintrag.aktivitaet_id for eintrag in nachher.eintraege]
        )

    # TC-I-UEB-17 (ergänzt mit #22) · AC-01.4 (Logik) · nach dem
    # Umbenennen zeigt die nächste Berechnung den neuen Modulnamen
    def test_aktueller_modulname_nach_umbenennen(self):
        self._eintragen("12.11.2026", 45)
        vorher = self.service.berechnen(KW_46)

        self.modul_service.umbenennen(MATHEMATIK, "Mathematik 1")
        nachher = self.service.berechnen(KW_46)

        self.assertEqual(vorher.lernzeit_je_modul, (("Mathematik", 45),))
        self.assertEqual(
            [eintrag.modulname for eintrag in vorher.eintraege],
            ["Mathematik"]
        )
        self.assertEqual(
            nachher.lernzeit_je_modul, (("Mathematik 1", 45),)
        )
        self.assertEqual(nachher.lernzeit_minuten, 45)
        self.assertEqual(dict(nachher.zeit_je_kategorie)["Lernen"], 45)
        # Derselbe Eintrag bleibt erhalten, nur der Name ist neu.
        self.assertEqual(
            nachher.eintraege,
            (Aktivitaet(aktivitaet_id=vorher.eintraege[0].aktivitaet_id,
                        datum=date(2026, 11, 12), dauer_minuten=45,
                        kategorie="Lernen", modul_id=MATHEMATIK,
                        modulname="Mathematik 1"),)
        )
