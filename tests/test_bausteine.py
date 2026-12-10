"""Tests zu bausteine (wiederverwendbare Gestaltungselemente, #74)."""
import unittest
from tkinter import font, ttk

from src.oberflaeche import gestaltung
from src.oberflaeche.bausteine import (
    Fortschrittsbalken,
    Tabelle,
    karte_erzeugen,
    kennzahl_erzeugen,
    kopf_ergaenzen,
    umbrechen,
)
from tests.oberflaeche_hilfen import (
    fenster_darstellen,
    widget_finden,
    wurzel_erzeugen,
    zeilen_lesen,
)

# Spalten wie in „Lernzeit je Modul“: Name, Überschrift, Breite,
# Ausrichtung
SPALTEN = (("name", "Modul", 120, "w"), ("minuten", "Minuten", 80, "e"))
LEER = "Diese Woche noch keine Lernzeit."
NAME_50 = "Grundlagen der Wirtschaftsinformatik und Statistik"


class TestTabelle(unittest.TestCase):

    def setUp(self):
        self.wurzel = wurzel_erzeugen(self)
        gestaltung.stile_einrichten(self.wurzel)

    def _tabelle(self, zeilen=5, eltern=None):
        return Tabelle(
            eltern or self.wurzel, "summen", SPALTEN, zeilen, LEER,
            namensspalte="name",
        )

    def _hinweis(self):
        return widget_finden(self.wurzel, "summen_leer")

    # TC-I-OBF-59 · Issue #74, AC-05.4: leere Liste zeigt einen
    # verständlichen Hinweis, sonst nicht
    def test_hinweis_bei_leerer_liste(self):
        tabelle = self._tabelle()

        leer_vorher = self._hinweis().winfo_manager()
        tabelle.zeilen_setzen([(None, ("Mathematik", "45"))])
        mit_zeile = self._hinweis().winfo_manager()
        tabelle.zeilen_setzen([])

        self.assertEqual(self._hinweis().cget("text"), LEER)
        self.assertEqual(leer_vorher, "place")
        self.assertEqual(mit_zeile, "")
        self.assertEqual(self._hinweis().winfo_manager(), "place")

    # TC-I-OBF-60 · Issue #74 (AK 5): Werte und Zeilenkennung bleiben
    # unverändert; Zeilen abwechselnd hinterlegt
    def test_werte_und_streifen(self):
        tabelle = self._tabelle()

        tabelle.zeilen_setzen([
            ("7", ("Mathematik", "45")), ("9", ("BWL", "30")),
            ("12", ("Statistik", "0")),
        ])

        liste = tabelle.liste()
        self.assertEqual(liste.winfo_name(), "summen")
        self.assertEqual(liste.get_children(), ("7", "9", "12"))
        self.assertEqual(
            zeilen_lesen(liste),
            [("Mathematik", "45"), ("BWL", "30"), ("Statistik", "0")],
        )
        self.assertEqual(
            [liste.item(zeile, "tags")[0] for zeile in liste.get_children()],
            ["hell", "getoent", "hell"],
        )

    # TC-I-OBF-61 · Issue #74 (AK 8), E14 · NAME-G1 (50 Zeichen): die
    # Namensspalte schneidet lange Namen nicht ab
    def test_lange_namen_nicht_abgeschnitten(self):
        tabelle = self._tabelle()
        liste = tabelle.liste()
        schrift = font.Font(
            root=self.wurzel, name="TkDefaultFont", exists=True
        )

        tabelle.zeilen_setzen([(None, (NAME_50, "45"))])
        lang = int(liste.column("name", "minwidth"))
        tabelle.zeilen_setzen([(None, ("BWL", "30"))])
        kurz = int(liste.column("name", "minwidth"))

        self.assertEqual(len(NAME_50), 50)
        self.assertGreater(lang, schrift.measure(NAME_50))
        self.assertGreaterEqual(int(liste.column("name", "width")), kurz)
        self.assertEqual(kurz, 120)

    # TC-I-OBF-62 · Issue #74 (AK 8, AK 9): Scrollleisten erscheinen
    # nur, wenn die Liste mehr Zeilen oder breitere Namen hat
    def test_scrollleisten_nur_bei_bedarf(self):
        rahmen = ttk.Frame(self.wurzel, width=260, height=200)
        rahmen.pack_propagate(False)
        rahmen.pack()
        tabelle = self._tabelle(zeilen=4, eltern=rahmen)
        senkrecht = widget_finden(self.wurzel, "summen_senkrecht")
        waagerecht = widget_finden(self.wurzel, "summen_waagerecht")
        fenster_darstellen(self.wurzel, "400x300")

        tabelle.zeilen_setzen([(None, ("BWL", "30"))])
        self.wurzel.update()
        wenig = (senkrecht.winfo_manager(), waagerecht.winfo_manager())
        tabelle.zeilen_setzen(
            [(None, (f"Modul {nummer}", "10")) for nummer in range(30)]
            + [(None, (NAME_50, "45"))]
        )
        self.wurzel.update()
        viel = (senkrecht.winfo_manager(), waagerecht.winfo_manager())

        self.assertEqual(wenig, ("", ""))
        self.assertEqual(viel, ("grid", "grid"))
        # Die letzte Zeile ist über die Scrollleiste erreichbar.
        tabelle.liste().see(tabelle.liste().get_children()[-1])
        self.wurzel.update()
        self.assertIsNotNone(
            tabelle.liste().bbox(tabelle.liste().get_children()[-1])
        )


class TestFortschrittsbalken(unittest.TestCase):

    def setUp(self):
        self.wurzel = wurzel_erzeugen(self)
        self.balken = Fortschrittsbalken(self.wurzel, "fortschritt")
        self.leinwand = widget_finden(self.wurzel, "fortschritt")

    def _anteil(self):
        """Gefüllter Anteil der Spur, None ohne Füllung."""
        fuellung = self.leinwand.bbox("fuellung")
        if fuellung is None:
            return None
        spur = self.leinwand.bbox("spur")
        return (fuellung[2] - fuellung[0]) / (spur[2] - spur[0])

    def _farbe(self, markierung):
        elemente = self.leinwand.find_withtag(markierung)
        self.assertTrue(elemente, f"kein Element {markierung!r}")
        return self.leinwand.itemcget(elemente[0], "fill")

    # TC-I-OBF-63 · Issue #74 (AK 4), E20, VGL-G1 bis G3: Balken ohne
    # Ziel leer, bei 0 % leer, teilweise, voll; nie über 100 %
    def test_fuellung_in_allen_zustaenden(self):
        faelle = (
            (None, False, None),
            (0, False, None),
            (53, False, 0.53),
            (100, True, 1.0),
            (111, True, 1.0),
        )
        for prozent, erreicht, anteil in faelle:
            with self.subTest(prozent=prozent):
                self.balken.anzeigen(prozent, erreicht)

                if anteil is None:
                    self.assertIsNone(self._anteil())
                else:
                    self.assertIsNotNone(self._anteil(), "Balken leer")
                    self.assertAlmostEqual(self._anteil(), anteil, delta=0.02)
                    self.assertEqual(
                        self._farbe("fuellung"),
                        gestaltung.FARBE_ERFOLG_FLAECHE if erreicht
                        else gestaltung.FARBE_AKZENT,
                    )
                self.assertEqual(self._farbe("spur"), gestaltung.FARBE_SPUR)


class TestKarteUndKennzahl(unittest.TestCase):

    def setUp(self):
        self.wurzel = wurzel_erzeugen(self)

    # TC-I-OBF-64 · Issue #74 (AK 1, AK 3): Karte mit Titel; Kennzahl
    # mit Wert und Erklärung
    def test_karte_und_kennzahl(self):
        karte, inhalt = karte_erzeugen(self.wurzel, "Zeit je Kategorie")
        _, wert, hinweis = kennzahl_erzeugen(
            inhalt, "Gelernt", "kennzahl_test", gestaltung.FARBE_AKZENT
        )
        wert.configure(text="1:35 h")
        hinweis.configure(text="Lernzeit dieser Woche")

        titel = [
            kind.cget("text") for kind in karte.winfo_children()
            if isinstance(kind, ttk.Label)
        ]
        self.assertEqual(titel, ["Zeit je Kategorie"])
        self.assertEqual(inhalt.winfo_parent(), str(karte))
        self.assertEqual(
            widget_finden(self.wurzel, "kennzahl_test").cget("text"),
            "1:35 h",
        )
        self.assertEqual(
            widget_finden(self.wurzel, "kennzahl_test_hinweis").cget("text"),
            "Lernzeit dieser Woche",
        )

    # TC-I-OBF-80 · Issue #74 (AK 5, AK 9): ein Element rechts in der
    # Titelzeile einer Karte (z. B. Löschknopf, Anzahl der Module);
    # lange Sätze brechen an der Breite um statt abgeschnitten zu werden
    def test_kopfzeile_und_umbruch(self):
        fenster_darstellen(self.wurzel, "300x200")
        karte, inhalt = karte_erzeugen(self.wurzel, "Vorhandene Module")
        karte.pack(fill="both", expand=True)
        anzahl = ttk.Label(karte, text="26 Module")
        kopf_ergaenzen(karte, anzahl)
        satz = ttk.Label(inhalt, text=NAME_50 + " " + NAME_50)
        satz.pack(fill="x")
        umbrechen(satz)
        self.wurzel.update()

        titel = [kind for kind in karte.winfo_children()
                 if isinstance(kind, ttk.Label) and kind is not anzahl][0]
        self.assertEqual(anzahl.winfo_rooty(), titel.winfo_rooty())
        self.assertGreater(anzahl.winfo_rootx(), titel.winfo_rootx())
        self.assertLess(
            anzahl.winfo_rooty() + anzahl.winfo_height(),
            inhalt.winfo_rooty() + 1,
        )
        self.assertLessEqual(satz.winfo_reqwidth(), satz.winfo_width())
        self.assertEqual(int(satz.cget("wraplength")), satz.winfo_width())
