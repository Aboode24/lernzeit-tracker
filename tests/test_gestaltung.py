"""Tests zu gestaltung (zentrale Farben, Schriften und Stile, #74)."""
import os
import tempfile
import unittest
from tkinter import font, ttk
from unittest import mock

from src.logik.aktivitaeten import KATEGORIEN
from src.oberflaeche import gestaltung
from tests.oberflaeche_hilfen import wurzel_erzeugen

# Mindestkontrast für normalen Text nach WCAG 2.1, Stufe AA
MINDESTKONTRAST = 4.5


def _leuchtdichte(farbe):
    """Relative Leuchtdichte einer Farbe #RRGGBB nach WCAG 2.1."""
    anteile = []
    for stelle in (1, 3, 5):
        wert = int(farbe[stelle:stelle + 2], 16) / 255
        if wert <= 0.03928:
            anteile.append(wert / 12.92)
        else:
            anteile.append(((wert + 0.055) / 1.055) ** 2.4)
    rot, gruen, blau = anteile
    return 0.2126 * rot + 0.7152 * gruen + 0.0722 * blau


def _kontrast(vordergrund, hintergrund):
    hell, dunkel = sorted(
        (_leuchtdichte(vordergrund), _leuchtdichte(hintergrund)),
        reverse=True,
    )
    return (hell + 0.05) / (dunkel + 0.05)


class TestStile(unittest.TestCase):

    def setUp(self):
        self.wurzel = wurzel_erzeugen(self)

    # TC-I-OBF-54 · Issue #74 (AK 5, AK 6): ein Design `clam`, eine
    # Schrift, zentrale Stile für Knöpfe, Tabellen und Navigation
    def test_stile_einrichten(self):
        gestaltung.stile_einrichten(self.wurzel)

        stil = ttk.Style(self.wurzel)
        self.assertEqual(stil.theme_use(), "clam")
        standard = font.Font(
            root=self.wurzel, name="TkDefaultFont", exists=True
        )
        self.assertEqual(
            standard.actual("family"),
            gestaltung.schriftfamilie_waehlen(self.wurzel),
        )
        self.assertEqual(standard.cget("size"), gestaltung.SCHRIFT_NORMAL)
        self.assertEqual(
            stil.lookup("Primaer.TButton", "background"),
            gestaltung.FARBE_AKZENT_TEXT,
        )
        self.assertEqual(
            stil.lookup("Gefahr.TButton", "foreground"),
            gestaltung.FARBE_FEHLER,
        )
        self.assertEqual(
            stil.lookup("Karte.TFrame", "background"),
            gestaltung.FARBE_KARTE,
        )
        self.assertEqual(
            str(stil.lookup("Treeview", "rowheight")),
            str(gestaltung.ZEILENHOEHE),
        )
        # Die Reiterleiste ist ausgeblendet; die Navigation ersetzt sie.
        # Tk meldet ein leeres Layout als einzelnes Element „null“.
        self.assertEqual(
            [element for element, _ in stil.layout("Seiten.TNotebook.Tab")],
            ["null"],
        )

    # TC-I-OBF-55 · Issue #74 (AK 6): Textfarben erreichen auf ihrem
    # Hintergrund mindestens 4,5 : 1 (WCAG 2.1, AA)
    def test_kontrast_der_textfarben(self):
        # (Textfarbe, Hintergrund) als Namen der Konstanten
        paare = (
            ("FARBE_TEXT", "FARBE_KARTE"),
            ("FARBE_TEXT", "FARBE_HINTERGRUND"),
            ("FARBE_TEXT_SEKUNDAER", "FARBE_KARTE"),
            ("FARBE_TEXT_SEKUNDAER", "FARBE_HINTERGRUND"),
            ("FARBE_KARTE", "FARBE_AKZENT_TEXT"),
            ("FARBE_AKZENT_TEXT", "FARBE_KARTE"),
            ("FARBE_ERFOLG", "FARBE_KARTE"),
            ("FARBE_ERFOLG", "FARBE_HINTERGRUND"),
            ("FARBE_FEHLER", "FARBE_KARTE"),
            ("FARBE_NAVIGATION_TEXT", "FARBE_NAVIGATION"),
            ("FARBE_NAVIGATION_HINWEIS", "FARBE_NAVIGATION"),
            ("FARBE_KARTE", "FARBE_NAVIGATION_AKTIV"),
            ("FARBE_TEXT", "FARBE_AUSWAHL"),
        )
        for text, grund in paare:
            with self.subTest(text=text, grund=grund):
                self.assertGreaterEqual(
                    _kontrast(
                        getattr(gestaltung, text), getattr(gestaltung, grund)
                    ),
                    MINDESTKONTRAST,
                )


class TestKategorieFarbe(unittest.TestCase):

    # TC-I-OBF-56 · Issue #74, E3: jede der vier Kategorien hat eine
    # eigene Farbmarke
    def test_vier_verschiedene_farben(self):
        farben = [gestaltung.kategorie_farbe(name) for name in KATEGORIEN]

        self.assertEqual(len(set(farben)), 4)
        for farbe in farben:
            self.assertRegex(farbe, r"^#[0-9A-F]{6}$")


class TestErsatzwerte(unittest.TestCase):

    def setUp(self):
        self.wurzel = wurzel_erzeugen(self)

    # TC-I-OBF-81 · Issue #74 (AK 6): ohne Segoe UI (z. B. auf einem
    # anderen System) nutzt die App die Standardschrift von Tk; eine
    # unbekannte Kategorie bekommt die neutrale graue Marke
    def test_ersatzschrift_und_unbekannte_kategorie(self):
        standard = font.Font(
            root=self.wurzel, name="TkDefaultFont", exists=True
        ).actual("family")
        with mock.patch.object(gestaltung.font, "families", return_value=()):
            familie = gestaltung.schriftfamilie_waehlen(self.wurzel)

        self.assertEqual(familie, standard)
        self.assertEqual(
            gestaltung.kategorie_farbe("Unbekannt"),
            gestaltung.FARBE_NEUTRAL_FLAECHE,
        )


class TestBilder(unittest.TestCase):

    def setUp(self):
        self.wurzel = wurzel_erzeugen(self)

    # TC-I-OBF-57 · Issue #74 (AK 7): Bilder werden unabhängig vom
    # Arbeitsverzeichnis gefunden
    def test_bilder_unabhaengig_vom_arbeitsverzeichnis(self):
        ordner = tempfile.TemporaryDirectory()
        self.addCleanup(ordner.cleanup)
        bisher = os.getcwd()
        self.addCleanup(os.chdir, bisher)
        os.chdir(ordner.name)

        for name, groesse in (
            ("anwendungsicon_16", 16), ("anwendungsicon_256", 256),
            ("navigation_aktivitaet", 20),
            ("navigation_wochenuebersicht", 20), ("navigation_module", 20),
        ):
            with self.subTest(name=name):
                bild = gestaltung.bild_laden(self.wurzel, name)
                self.assertEqual((bild.width(), bild.height()),
                                 (groesse, groesse))

    # TC-I-OBF-58 · Issue #74 (AK 7): eigenes Anwendungsicon in vier
    # Größen für Fenster und Taskleiste
    def test_anwendungsicon_setzen(self):
        with mock.patch.object(self.wurzel, "iconphoto") as iconphoto:
            gestaltung.anwendungsicon_setzen(self.wurzel)

        iconphoto.assert_called_once()
        standard, *bilder = iconphoto.call_args.args
        self.assertIs(standard, True)
        self.assertEqual(
            sorted(bild.width() for bild in bilder), [16, 32, 48, 256]
        )
