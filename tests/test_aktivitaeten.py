"""Tests zu aktivitaeten, AktivitaetService und AktivitaetRepository."""
import unittest
from datetime import date

from src.logik.aktivitaeten import (
    KATEGORIEN,
    AktivitaetService,
    datum_pruefen,
    dauer_pruefen,
)
from src.logik.module import ModulService
from src.speicherung.aktivitaet_repository import AktivitaetRepository
from src.speicherung.datenbank import tabellen_anlegen, verbindung_oeffnen
from src.speicherung.modul_repository import ModulRepository

# Festes Datum statt date.today(), damit die Tests an jedem Tag
# gleich laufen (S-3); entspricht „heute“ in AC-02.5 und AC-02.9.
HEUTE = date(2026, 11, 13)

# Abfrage des gespeicherten Zustands, nur für die Prüfung in Tests
# (Coding-Standard, Abschnitt 9)
ZEILEN_SQL = (
    "SELECT datum, dauer_minuten, kategorie, modul_id "
    "FROM aktivitaet ORDER BY aktivitaet_id"
)


def _dienste_aufbauen(testfall):
    """Baut Datenbank, ModulService und AktivitaetService auf.

    Die Verbindung liegt im Arbeitsspeicher und hat wie später in
    main die Fremdschlüsselprüfung eingeschaltet.
    """
    testfall.verbindung = verbindung_oeffnen(":memory:")
    testfall.addCleanup(testfall.verbindung.close)
    tabellen_anlegen(testfall.verbindung)
    testfall.modul_repository = ModulRepository(testfall.verbindung)
    testfall.modul_service = ModulService(testfall.modul_repository)
    testfall.service = AktivitaetService(
        AktivitaetRepository(testfall.verbindung),
        testfall.modul_repository,
    )


class TestDauerPruefen(unittest.TestCase):

    # TC-U-DAU-01 · AC-03.1 · DAU-G1 (Basis)
    def test_gueltige_dauer(self):
        self.assertEqual(dauer_pruefen("45"), 45)

    # TC-U-DAU-02 · AC-02.11 · DAU-G1
    def test_leerzeichen_am_rand_entfernen(self):
        self.assertEqual(dauer_pruefen(" 45 "), 45)

    # TC-U-DAU-03 · E19 · DAU-G1
    def test_fuehrende_null_erlaubt(self):
        self.assertEqual(dauer_pruefen("045"), 45)

    # TC-U-DAU-04 · AC-02.7, AC-02.3 · Grenzwerte DAU-G1
    def test_gueltige_grenzwerte(self):
        for eingabe, minuten in (
            ("1", 1), ("2", 2), ("1439", 1439), ("1440", 1440)
        ):
            with self.subTest(eingabe=eingabe):
                self.assertEqual(dauer_pruefen(eingabe), minuten)

    # TC-U-DAU-05 · AC-02.2 · DAU-U3, Grenzwert 0
    def test_null_minuten(self):
        with self.assertRaisesRegex(
            ValueError, "zwischen 1 und 1440 Minuten"
        ):
            dauer_pruefen("0")

    # TC-U-DAU-06 · AC-02.4 · DAU-U4, Grenzwert 1441
    def test_1441_minuten(self):
        with self.assertRaisesRegex(
            ValueError, "zwischen 1 und 1440 Minuten"
        ):
            dauer_pruefen("1441")

    # TC-U-DAU-07 · AC-02.2 · DAU-U1
    def test_leere_dauer(self):
        for eingabe in ("", "   "):
            with self.subTest(eingabe=eingabe):
                with self.assertRaisesRegex(
                    ValueError, "Bitte gib eine Dauer"
                ):
                    dauer_pruefen(eingabe)

    # TC-U-DAU-08 · AC-02.2 · DAU-U2a Text
    def test_text(self):
        with self.assertRaisesRegex(ValueError, "ganze Zahl"):
            dauer_pruefen("abc")

    # TC-U-DAU-09 · AC-02.8 · DAU-U2b Dezimalzahl
    def test_dezimalzahl(self):
        for eingabe in ("2,5", "2.5"):
            with self.subTest(eingabe=eingabe):
                with self.assertRaisesRegex(ValueError, "ganze Zahl"):
                    dauer_pruefen(eingabe)

    # TC-U-DAU-10 · AC-02.2 · DAU-U2c Vorzeichen
    def test_vorzeichen(self):
        for eingabe in ("-5", "+45"):
            with self.subTest(eingabe=eingabe):
                with self.assertRaisesRegex(ValueError, "ganze Zahl"):
                    dauer_pruefen(eingabe)

    # TC-U-DAU-11 · E19 · DAU-U2d Trennzeichen
    def test_trennzeichen(self):
        for eingabe in ("1_000", "4 5"):
            with self.subTest(eingabe=eingabe):
                with self.assertRaisesRegex(ValueError, "ganze Zahl"):
                    dauer_pruefen(eingabe)

    # TC-U-DAU-12 · E19 · DAU-U2e andere Ziffernzeichen
    def test_andere_ziffernzeichen(self):
        # Arabisch-indische Ziffern für 45; int() nähme sie an
        with self.assertRaisesRegex(ValueError, "ganze Zahl"):
            dauer_pruefen("٤٥")

    # TC-U-DAU-13 · E19 · DAU-U2f Exponent
    def test_exponent(self):
        with self.assertRaisesRegex(ValueError, "ganze Zahl"):
            dauer_pruefen("1e3")


class TestDatumPruefen(unittest.TestCase):

    # TC-U-DAT-01 · AC-02.9 · DAT-G2, Grenzwert heute
    def test_heute(self):
        self.assertEqual(
            datum_pruefen("13.11.2026", HEUTE), date(2026, 11, 13)
        )

    # TC-U-DAT-02 · AC-02.1 · DAT-G1, Grenzwert gestern
    def test_gestern(self):
        self.assertEqual(
            datum_pruefen("12.11.2026", HEUTE), date(2026, 11, 12)
        )

    # TC-U-DAT-03 · AC-02.5 · DAT-U4, Grenzwert morgen
    def test_morgen(self):
        with self.assertRaisesRegex(ValueError, "Zukunft"):
            datum_pruefen("14.11.2026", HEUTE)

    # TC-U-DAT-04 · E19 · DAT-G1
    def test_leerzeichen_am_rand_entfernen(self):
        self.assertEqual(
            datum_pruefen(" 12.11.2026 ", HEUTE), date(2026, 11, 12)
        )

    # TC-U-DAT-05 · AC-02.10 · DAT-U1
    def test_leeres_datum(self):
        with self.assertRaisesRegex(
            ValueError, r"Bitte gib ein Datum.*TT\.MM\.JJJJ"
        ):
            datum_pruefen("", HEUTE)

    # TC-U-DAT-06 · AC-02.10 · DAT-U2
    def test_falsches_format_aus_ac(self):
        for eingabe in ("2026-11-12", "1.2.2026"):
            with self.subTest(eingabe=eingabe):
                with self.assertRaisesRegex(
                    ValueError, r"Format TT\.MM\.JJJJ"
                ):
                    datum_pruefen(eingabe, HEUTE)

    # TC-U-DAT-07 · E18 · DAT-U2
    def test_weitere_falsche_formate(self):
        for eingabe in ("12.11.26", "12/11/2026", "heute"):
            with self.subTest(eingabe=eingabe):
                with self.assertRaisesRegex(
                    ValueError, r"Format TT\.MM\.JJJJ"
                ):
                    datum_pruefen(eingabe, HEUTE)

    # TC-U-DAT-08 · AC-02.10 · DAT-U3
    def test_tag_gibt_es_nicht(self):
        with self.assertRaisesRegex(
            ValueError, r"gibt es nicht.*TT\.MM\.JJJJ"
        ):
            datum_pruefen("31.02.2026", HEUTE)

    # TC-U-DAT-09 · E18 · DAT-U3, Grenzwerte Kalender
    def test_weitere_ungueltige_tage(self):
        for eingabe in (
            "29.02.2026", "31.09.2026", "00.11.2026", "12.13.2026"
        ):
            with self.subTest(eingabe=eingabe):
                with self.assertRaisesRegex(
                    ValueError, "gibt es nicht"
                ):
                    datum_pruefen(eingabe, HEUTE)

    # TC-U-DAT-10 · E18 · DAT-G1, Grenzwerte Kalender
    def test_gueltige_kalendertage(self):
        for eingabe, erwartet in (
            ("28.02.2026", date(2026, 2, 28)),
            ("29.02.2024", date(2024, 2, 29)),
            ("30.09.2026", date(2026, 9, 30)),
        ):
            with self.subTest(eingabe=eingabe):
                self.assertEqual(
                    datum_pruefen(eingabe, HEUTE), erwartet
                )


class TestKategorien(unittest.TestCase):

    # TC-U-KAT-01 · AC-02.6 (Logikebene) · KAT-G1, E3
    def test_vier_feste_kategorien(self):
        self.assertEqual(
            KATEGORIEN, ("Lernen", "Arbeit", "Freizeit", "Sonstiges")
        )


class TestAktivitaetEintragen(unittest.TestCase):
    """Integrationstests nach Testkonzept 6.2 mit Basis aus Abschnitt 5.

    Basis: Lernen, Modul „Mathematik“ (ID 1), Datum = heute, 45 Min.
    """

    def setUp(self):
        _dienste_aufbauen(self)

    def _mathematik_anlegen(self):
        self.modul_service.anlegen("Mathematik")

    def _zeilen(self):
        return self.verbindung.execute(ZEILEN_SQL).fetchall()

    # TC-I-AKT-01 · AC-03.1, AC-02.12 (Rückgabe, L-2) · MOD-G1, Basis
    def test_lernaktivitaet_mit_modul(self):
        self._mathematik_anlegen()

        rueckgabe = self.service.eintragen(
            "13.11.2026", "45", "Lernen", 1, HEUTE
        )

        self.assertEqual(rueckgabe, date(2026, 11, 13))
        self.assertEqual(
            self._zeilen(), [("2026-11-13", 45, "Lernen", 1)]
        )
        # Der Eintrag gehört zum Modul „Mathematik“
        self.assertEqual(
            self.verbindung.execute(
                "SELECT m.name FROM aktivitaet a "
                "JOIN modul m ON a.modul_id = m.modul_id"
            ).fetchall(),
            [("Mathematik",)]
        )

    # TC-I-AKT-02 · AC-02.1 · MOD-G2, DAT-G1
    def test_arbeit_ohne_modul(self):
        self._mathematik_anlegen()

        rueckgabe = self.service.eintragen(
            "12.11.2026", "120", "Arbeit", None, HEUTE
        )

        self.assertEqual(rueckgabe, date(2026, 11, 12))
        self.assertEqual(
            self._zeilen(), [("2026-11-12", 120, "Arbeit", None)]
        )

    # TC-I-AKT-03/04 · AC-03.4 · MOD-G2
    def test_freizeit_und_sonstiges_ohne_modul(self):
        self._mathematik_anlegen()
        for kategorie in ("Freizeit", "Sonstiges"):
            with self.subTest(kategorie=kategorie):
                self.service.eintragen(
                    "13.11.2026", "45", kategorie, None, HEUTE
                )
                self.assertEqual(
                    self._zeilen()[-1],
                    ("2026-11-13", 45, kategorie, None)
                )

    # TC-I-AKT-05 · AC-03.2 · MOD-U1
    def test_lernen_ohne_modul_module_vorhanden(self):
        self._mathematik_anlegen()

        with self.assertRaisesRegex(ValueError, "wähle ein Modul"):
            self.service.eintragen(
                "13.11.2026", "45", "Lernen", None, HEUTE
            )
        self.assertEqual(self._zeilen(), [])

    # TC-I-AKT-06 · AC-03.3 · MOD-U2
    def test_lernen_ohne_modul_keine_module(self):
        with self.assertRaisesRegex(ValueError, "zuerst ein Modul an"):
            self.service.eintragen(
                "13.11.2026", "45", "Lernen", None, HEUTE
            )
        self.assertEqual(self._zeilen(), [])

    # TC-I-AKT-07 · Datenmodell T-4 · MOD-U4
    def test_lernen_mit_unbekanntem_modul(self):
        self._mathematik_anlegen()

        with self.assertRaisesRegex(ValueError, "nicht gefunden"):
            self.service.eintragen(
                "13.11.2026", "45", "Lernen", 99, HEUTE
            )
        self.assertEqual(self._zeilen(), [])

    # TC-I-AKT-08/09/10 · AC-03.4 · MOD-U3
    def test_andere_kategorie_mit_modul(self):
        self._mathematik_anlegen()
        for kategorie in ("Arbeit", "Freizeit", "Sonstiges"):
            with self.subTest(kategorie=kategorie):
                with self.assertRaisesRegex(
                    ValueError, "Nur Lernaktivitäten"
                ):
                    self.service.eintragen(
                        "13.11.2026", "45", kategorie, 1, HEUTE
                    )
                self.assertEqual(self._zeilen(), [])

    # TC-I-AKT-11/12/13 · AC-02.6 · KAT-U1, KAT-U2, KAT-U3
    def test_unbekannte_kategorie(self):
        self._mathematik_anlegen()
        for kategorie in ("Sport", "lernen", ""):
            with self.subTest(kategorie=kategorie):
                with self.assertRaisesRegex(ValueError, "Kategorie"):
                    self.service.eintragen(
                        "13.11.2026", "45", kategorie, None, HEUTE
                    )
                self.assertEqual(self._zeilen(), [])

    # TC-I-AKT-14 · AC-02.5, AC-02.2, AC-02.4, AC-02.10
    # DAT-U1 bis U4, DAU-U1 bis U4; je ein Vertreter mit der Eingabe
    # aus TC-U-DAT-03, 05, 06, 08 und TC-U-DAU-05 bis 08
    def test_ungueltiges_datum_oder_dauer_speichert_nichts(self):
        self._mathematik_anlegen()
        for datum_eingabe, dauer_eingabe, meldung in (
            ("14.11.2026", "45", "Zukunft"),
            ("", "45", "Bitte gib ein Datum"),
            ("2026-11-12", "45", "muss im Format"),
            ("31.02.2026", "45", "gibt es nicht"),
            ("13.11.2026", "0", "zwischen 1 und 1440"),
            ("13.11.2026", "1441", "zwischen 1 und 1440"),
            ("13.11.2026", "", "Bitte gib eine Dauer"),
            ("13.11.2026", "abc", "ganze Zahl"),
        ):
            with self.subTest(datum=datum_eingabe, dauer=dauer_eingabe):
                with self.assertRaisesRegex(ValueError, meldung):
                    self.service.eintragen(
                        datum_eingabe, dauer_eingabe, "Lernen", 1, HEUTE
                    )
                self.assertEqual(self._zeilen(), [])

    # TC-I-AKT-15 · AC-02.3, AC-02.7 · Grenzwerte DAU-G1
    def test_grenzwerte_der_dauer_werden_gespeichert(self):
        self._mathematik_anlegen()
        for dauer_eingabe, minuten in (("1440", 1440), ("1", 1)):
            with self.subTest(dauer=dauer_eingabe):
                self.service.eintragen(
                    "13.11.2026", dauer_eingabe, "Lernen", 1, HEUTE
                )
                self.assertEqual(
                    self._zeilen()[-1],
                    ("2026-11-13", minuten, "Lernen", 1)
                )

    # TC-I-AKT-16 · AC-01.4 (Rest, Datenbankebene)
    def test_umbenennen_erhaelt_lernzeit(self):
        self.modul_service.anlegen("Mathe")
        self.service.eintragen("12.11.2026", "45", "Lernen", 1, HEUTE)
        self.service.eintragen("13.11.2026", "30", "Lernen", 1, HEUTE)

        self.modul_service.umbenennen(1, "Mathematik 1")

        # Die Einträge verweisen über modul_id auf das Modul und
        # zeigen deshalb den neuen Namen; die Summe bleibt 75.
        self.assertEqual(
            self.verbindung.execute(
                "SELECT m.name, SUM(a.dauer_minuten) FROM aktivitaet a "
                "JOIN modul m ON a.modul_id = m.modul_id "
                "GROUP BY m.name"
            ).fetchall(),
            [("Mathematik 1", 75)]
        )


class TestAktivitaetLoeschen(unittest.TestCase):
    """Integrationstests zum Löschen nach Testkonzept 6.2 (REQ-07).

    Ausgangslage wie AC-07.1: Mathematik mit 45 und 30 Minuten.
    """

    def setUp(self):
        _dienste_aufbauen(self)
        self.modul_service.anlegen("Mathematik")
        self.service.eintragen("12.11.2026", "45", "Lernen", 1, HEUTE)
        self.service.eintragen("13.11.2026", "30", "Lernen", 1, HEUTE)

    def _zeilen(self):
        return self.verbindung.execute(ZEILEN_SQL).fetchall()

    def _id_mit_dauer(self, minuten):
        # Eine Methode zum Laden der Einträge mit ID folgt mit #22;
        # bis dahin wird die ID per SQL gelesen (Coding-Standard 9).
        return self.verbindung.execute(
            "SELECT aktivitaet_id FROM aktivitaet "
            "WHERE dauer_minuten = ?", (minuten,)
        ).fetchone()[0]

    def _lernzeit_je_modul(self):
        return self.verbindung.execute(
            "SELECT m.name, SUM(a.dauer_minuten) FROM aktivitaet a "
            "JOIN modul m ON a.modul_id = m.modul_id "
            "GROUP BY m.name"
        ).fetchall()

    # TC-I-AKT-17 · AC-07.1 (Logik, Datenbank) · LOE-G1, MOD-G1
    def test_eintrag_mit_30_minuten_loeschen(self):
        self.service.loeschen(self._id_mit_dauer(30))

        self.assertEqual(
            self._zeilen(), [("2026-11-12", 45, "Lernen", 1)]
        )
        self.assertEqual(self._lernzeit_je_modul(), [("Mathematik", 45)])
        # Das Modul des gelöschten Eintrags bleibt erhalten.
        self.assertEqual(
            [modul.name for modul in self.modul_service.alle_laden()],
            ["Mathematik"]
        )

    # TC-I-AKT-18 · Schnittstellenentwurf · LOE-U1
    def test_unbekannte_id(self):
        with self.assertRaisesRegex(ValueError, "nicht gefunden"):
            self.service.loeschen(99)
        self.assertEqual(self._lernzeit_je_modul(), [("Mathematik", 75)])

    # TC-I-AKT-18 · Schnittstellenentwurf · LOE-U1 (schon gelöscht)
    def test_denselben_eintrag_zweimal_loeschen(self):
        aktivitaet_id = self._id_mit_dauer(30)
        self.service.loeschen(aktivitaet_id)

        with self.assertRaisesRegex(ValueError, "nicht gefunden"):
            self.service.loeschen(aktivitaet_id)
        self.assertEqual(
            self._zeilen(), [("2026-11-12", 45, "Lernen", 1)]
        )

    # TC-I-AKT-19 · REQ-07, E4 · LOE-G1, MOD-G2 (ergänzt mit #24)
    def test_eintrag_ohne_modul_loeschen(self):
        self.service.eintragen("13.11.2026", "120", "Arbeit", None, HEUTE)

        self.service.loeschen(self._id_mit_dauer(120))

        self.assertEqual(
            self._zeilen(),
            [("2026-11-12", 45, "Lernen", 1),
             ("2026-11-13", 30, "Lernen", 1)]
        )
        self.assertEqual(self._lernzeit_je_modul(), [("Mathematik", 75)])
