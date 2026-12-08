"""Tests zu wochenziele, WochenzielService und WochenzielRepository."""
import unittest
from datetime import date

from src.logik.aktivitaeten import AktivitaetService
from src.logik.module import ModulService
from src.logik.wochenziele import WochenzielService, stunden_pruefen
from src.speicherung.aktivitaet_repository import AktivitaetRepository
from src.speicherung.datenbank import tabellen_anlegen, verbindung_oeffnen
from src.speicherung.modul_repository import ModulRepository
from src.speicherung.wochenziel_repository import WochenzielRepository

# Montage der Wochen aus den Akzeptanzkriterien (Testkonzept 6.2);
# „heute“ ist dort der 02.12.2026, also KW 49 die aktuelle Woche.
KW_47 = date(2026, 11, 16)
KW_48 = date(2026, 11, 23)
KW_49 = date(2026, 11, 30)
KW_50 = date(2026, 12, 7)
HEUTE = date(2026, 12, 2)

# Ein Dienstag, der als montag übergeben wird (MON-U1)
DIENSTAG = date(2026, 12, 1)

# Montage um den Jahreswechsel: KW 53/2026 und KW 1/2027 (E10)
KW_53_2026 = date(2026, 12, 28)
KW_1_2027 = date(2027, 1, 4)

# Abfrage der Einträge, nur für die Prüfung in Tests
# (Coding-Standard, Abschnitt 9)
EINTRAEGE_SQL = (
    "SELECT datum, dauer_minuten, kategorie, modul_id "
    "FROM aktivitaet ORDER BY aktivitaet_id"
)


class TestStundenPruefen(unittest.TestCase):

    # TC-U-ZIE-01 · AC-04.1 · ZIEL-G1
    def test_gueltiges_ziel(self):
        self.assertEqual(stunden_pruefen("20"), 20)

    # TC-U-ZIE-02 · AC-04.18 · ZIEL-G1
    def test_leerzeichen_am_rand_entfernen(self):
        self.assertEqual(stunden_pruefen(" 20 "), 20)

    # TC-U-ZIE-03 · AC-04.16, AC-04.17 · Grenzwerte
    def test_gueltige_grenzwerte(self):
        for eingabe, stunden in (("1", 1), ("2", 2), ("167", 167),
                                 ("168", 168)):
            with self.subTest(eingabe=eingabe):
                self.assertEqual(stunden_pruefen(eingabe), stunden)

    # TC-U-ZIE-04 · AC-04.2 · ZIEL-U3, Grenzwert
    def test_null_stunden(self):
        with self.assertRaisesRegex(ValueError, "zwischen 1 und 168"):
            stunden_pruefen("0")

    # TC-U-ZIE-05 · AC-04.2 · ZIEL-U4, Grenzwert
    def test_169_stunden(self):
        with self.assertRaisesRegex(ValueError, "zwischen 1 und 168"):
            stunden_pruefen("169")

    # TC-U-ZIE-06 · AC-04.2 · ZIEL-U1
    def test_leeres_ziel(self):
        with self.assertRaisesRegex(ValueError, "Bitte gib ein Wochenziel"):
            stunden_pruefen("")

    # TC-U-ZIE-07 · AC-04.2 · ZIEL-U2a bis c
    def test_text_dezimalzahl_minus(self):
        for eingabe in ("abc", "2,5", "-3"):
            with self.subTest(eingabe=eingabe):
                with self.assertRaisesRegex(ValueError, "ganze Zahl"):
                    stunden_pruefen(eingabe)

    # TC-U-ZIE-08 · E19 · ZIEL-U2c, d, f
    def test_vorzeichen_trennzeichen_exponent(self):
        for eingabe in ("+20", "2 0", "2e1"):
            with self.subTest(eingabe=eingabe):
                with self.assertRaisesRegex(ValueError, "ganze Zahl"):
                    stunden_pruefen(eingabe)

    # TC-U-ZIE-09 · E19 · ZIEL-G1 (ergänzt mit #21)
    def test_fuehrende_null_erlaubt(self):
        self.assertEqual(stunden_pruefen("020"), 20)


class TestWochenzielVerwalten(unittest.TestCase):
    """Integrationstests nach Testkonzept 6.2 mit SQLite im Speicher."""

    def setUp(self):
        self.verbindung = verbindung_oeffnen(":memory:")
        self.addCleanup(self.verbindung.close)
        tabellen_anlegen(self.verbindung)
        self.repository = WochenzielRepository(self.verbindung)
        self.service = WochenzielService(self.repository)

    def _ziele_festlegen(self, ziele):
        for montag, stunden in ziele:
            self.service.festlegen(montag, stunden)

    def _ziel(self, montag):
        return self.repository.laden(montag)

    # TC-I-ZIE-01 · AC-04.1 · WO-G2, ZV-G1
    def test_ziel_erstmals_festlegen(self):
        self.service.festlegen(KW_49, "20")

        self.assertEqual(self._ziel(KW_49), 1200)

    # TC-I-ZIE-02 · AC-04.7 · WO-G2, ZV-G2
    def test_aktuelle_woche_aendern(self):
        self._ziele_festlegen(((KW_48, "20"), (KW_49, "25")))

        self.service.festlegen(KW_49, "30")

        self.assertEqual(self._ziel(KW_49), 1800)
        self.assertEqual(self._ziel(KW_48), 1200)

    # TC-I-ZIE-03 · AC-04.8 · WO-G3, ZV-G1
    def test_kuenftige_woche_festlegen(self):
        self._ziele_festlegen(((KW_49, "25"),))

        self.service.festlegen(KW_50, "30")

        self.assertEqual(self._ziel(KW_50), 1800)
        self.assertEqual(self._ziel(KW_49), 1500)

    # TC-I-ZIE-04 · AC-04.10 · WO-G1, ZV-G2
    def test_vergangene_woche_aendern(self):
        self._ziele_festlegen(((KW_48, "20"), (KW_49, "25")))

        self.service.festlegen(KW_48, "15")

        self.assertEqual(self._ziel(KW_48), 900)
        self.assertEqual(self._ziel(KW_49), 1500)

    # TC-I-ZIE-05 · AC-04.11 (Logik, Datenbank) · WO-G2
    def test_aktuelle_woche_loeschen_eintraege_bleiben(self):
        self._ziele_festlegen(
            ((KW_48, "20"), (KW_49, "25"), (KW_50, "30"))
        )
        modul_repository = ModulRepository(self.verbindung)
        modul_service = ModulService(modul_repository)
        modul_service.anlegen("Mathematik")
        aktivitaet_service = AktivitaetService(
            AktivitaetRepository(self.verbindung), modul_repository
        )
        aktivitaet_service.eintragen("01.12.2026", "45", "Lernen", 1, HEUTE)
        aktivitaet_service.eintragen(
            "02.12.2026", "120", "Arbeit", None, HEUTE
        )

        self.service.loeschen(KW_49)

        self.assertIsNone(self._ziel(KW_49))
        self.assertEqual(self._ziel(KW_48), 1200)
        self.assertEqual(self._ziel(KW_50), 1800)
        self.assertEqual(
            self.verbindung.execute(EINTRAEGE_SQL).fetchall(),
            [("2026-12-01", 45, "Lernen", 1),
             ("2026-12-02", 120, "Arbeit", None)]
        )
        self.assertEqual(
            [modul.name for modul in modul_service.alle_laden()],
            ["Mathematik"]
        )

    # TC-I-ZIE-06 · AC-04.12 · WO-G1, ZV-G2
    def test_vergangene_woche_loeschen(self):
        self._ziele_festlegen(((KW_48, "20"), (KW_49, "25")))

        self.service.loeschen(KW_48)

        self.assertIsNone(self._ziel(KW_48))
        self.assertEqual(self._ziel(KW_49), 1500)

    # TC-I-ZIE-07 · AC-04.13 · WO-G3, ZV-G2
    def test_kuenftige_woche_aendern(self):
        self._ziele_festlegen(((KW_49, "25"), (KW_50, "30")))

        self.service.festlegen(KW_50, "35")

        self.assertEqual(self._ziel(KW_50), 2100)
        self.assertEqual(self._ziel(KW_49), 1500)

    # TC-I-ZIE-08 · AC-04.14 · WO-G3, ZV-G2
    def test_kuenftige_woche_loeschen(self):
        self._ziele_festlegen(((KW_49, "25"), (KW_50, "30")))

        self.service.loeschen(KW_50)

        self.assertIsNone(self._ziel(KW_50))
        self.assertEqual(self._ziel(KW_49), 1500)

    # TC-I-ZIE-09 · AC-04.19 · WO-G1, ZV-G1
    def test_vergangene_woche_ohne_ziel_festlegen(self):
        self._ziele_festlegen(((KW_48, "20"),))

        self.service.festlegen(KW_47, "10")

        self.assertEqual(self._ziel(KW_47), 600)
        self.assertEqual(self._ziel(KW_48), 1200)

    # TC-I-ZIE-10 · AC-04.20 · WO-G1, E16
    def test_nach_loeschen_neu_festlegen(self):
        self._ziele_festlegen(((KW_48, "20"), (KW_49, "25")))
        self.service.loeschen(KW_48)

        self.service.festlegen(KW_48, "18")

        self.assertEqual(self._ziel(KW_48), 1080)
        self.assertEqual(self._ziel(KW_49), 1500)

    # TC-I-ZIE-11 · AC-04.2 · ZIEL-U1 bis U4 (Werte aus AC-04.2)
    def test_ungueltige_eingabe_aendert_ziel_nicht(self):
        self._ziele_festlegen(((KW_49, "20"),))
        for eingabe in ("0", "-3", "169", "2,5", "abc", ""):
            with self.subTest(eingabe=eingabe):
                with self.assertRaises(ValueError):
                    self.service.festlegen(KW_49, eingabe)
                self.assertEqual(self._ziel(KW_49), 1200)

    # TC-I-ZIE-12 · Schnittstellenentwurf (loeschen ohne Ziel)
    def test_loeschen_ohne_ziel(self):
        self._ziele_festlegen(((KW_48, "20"),))

        self.service.loeschen(KW_49)

        self.assertIsNone(self._ziel(KW_49))
        self.assertEqual(self._ziel(KW_48), 1200)

    # TC-I-ZIE-13 · Schnittstellenentwurf · MON-U1
    def test_dienstag_als_montag(self):
        self._ziele_festlegen(((KW_49, "25"),))

        with self.assertRaisesRegex(ValueError, "kein Montag"):
            self.service.festlegen(DIENSTAG, "30")
        with self.assertRaisesRegex(ValueError, "kein Montag"):
            self.service.loeschen(DIENSTAG)
        self.assertEqual(self._ziel(KW_49), 1500)

    # TC-I-ZIE-14 · Klarstellung aus #24, REQ-07, E9 (ergänzt mit #21)
    def test_aktivitaet_loeschen_aendert_ziele_nicht(self):
        self._ziele_festlegen(((KW_48, "20"), (KW_50, "30")))
        modul_repository = ModulRepository(self.verbindung)
        ModulService(modul_repository).anlegen("Mathematik")
        aktivitaet_service = AktivitaetService(
            AktivitaetRepository(self.verbindung), modul_repository
        )
        aktivitaet_service.eintragen("01.12.2026", "45", "Lernen", 1, HEUTE)
        # Die ID wird per SQL gelesen (Test aus #21, vor den
        # Lesemethoden aus #22 geschrieben).
        aktivitaet_id = self.verbindung.execute(
            "SELECT aktivitaet_id FROM aktivitaet"
        ).fetchone()[0]

        aktivitaet_service.loeschen(aktivitaet_id)

        self.assertEqual(
            self.verbindung.execute(EINTRAEGE_SQL).fetchall(), []
        )
        self.assertEqual(self._ziel(KW_48), 1200)
        self.assertEqual(self._ziel(KW_50), 1800)

    # TC-I-ZIE-15 · E9, E10 · Jahreswechsel (ergänzt mit #21)
    def test_wochen_ueber_den_jahreswechsel(self):
        self._ziele_festlegen(((KW_53_2026, "10"), (KW_1_2027, "12")))

        self.service.festlegen(KW_53_2026, "15")
        self.service.loeschen(KW_1_2027)

        self.assertEqual(self._ziel(KW_53_2026), 900)
        self.assertIsNone(self._ziel(KW_1_2027))
