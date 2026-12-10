"""Oberflächentests zu Navigation und Hauptfenster (Issue #74)."""
import unittest
from datetime import date
from unittest import mock

from tests.oberflaeche_hilfen import (
    dienste_aufbauen,
    eingeben,
    fenster_darstellen,
    fenster_erzeugen,
    meldung_abfangen,
    widget_finden,
    wurzel_erzeugen,
    zeilen_lesen,
)

KNOEPFE = ("nav_aktivitaet", "nav_wochenuebersicht", "nav_module")
BEREICHE = ("Aktivität eintragen", "Wochenübersicht", "Module")
# Tk-Klassen der Bedienelemente, die erreichbar sein müssen
BEDIENELEMENTE = ("TButton", "TEntry", "TCombobox", "Treeview")
NAME_50 = "Grundlagen der Wirtschaftsinformatik und Statistik"
# Bereich (Index in KNOEPFE), in dem eine Liste liegt
ANSICHT_DER_LISTE = {
    "eintrag_liste": 0, "modul_summen": 1, "kategorie_summen": 1,
    "modul_liste": 2,
}


class TestNavigation(unittest.TestCase):

    def setUp(self):
        self.wurzel = wurzel_erzeugen(self)
        dienste_aufbauen(self)
        self.meldung = meldung_abfangen(self)

    def _widget(self, name):
        return widget_finden(self.wurzel, name)

    def _bereich(self):
        return self._widget("bereiche").index("current")

    def _aktive_knoepfe(self):
        return [
            name for name in KNOEPFE
            if self._widget(name).cget("style") == "NavigationAktiv.TButton"
        ]

    # TC-I-OBF-65 · Issue #74 (AK 2), NFR-01: Navigation mit Logo und
    # drei Bereichen; Start im Bereich „Aktivität eintragen“, die
    # Wochenübersicht ist schon gefüllt
    def test_aufbau_und_start(self):
        fenster_erzeugen(self)

        self.assertTrue(str(self._widget("logo").cget("image")))
        self.assertEqual(
            self._widget("logo_titel").cget("text"), "Lernzeit-Tracker"
        )
        for name, text in zip(KNOEPFE, BEREICHE):
            with self.subTest(knopf=name):
                knopf = self._widget(name)
                self.assertEqual(knopf.cget("text"), text)
                self.assertEqual(knopf.cget("underline"), 0)
                self.assertTrue(str(knopf.cget("image")))
        self.assertEqual(self._bereich(), 0)
        self.assertEqual(self._aktive_knoepfe(), ["nav_aktivitaet"])
        self.assertEqual(
            self._widget("woche_anzeige").cget("text"),
            "KW 46: 09.11.2026 – 15.11.2026",
        )
        self.assertEqual(
            self._widget("kennzahl_gelernt").cget("text"), "0:00 h"
        )

    # TC-I-OBF-66 · Issue #74 (AK 2): ein Klick wechselt den Bereich,
    # genau der aktive Bereich ist hervorgehoben
    def test_klick_wechselt_bereich(self):
        fenster_erzeugen(self)

        for index in (1, 2, 0):
            with self.subTest(bereich=BEREICHE[index]):
                self._widget(KNOEPFE[index]).invoke()
                self.wurzel.update()

                self.assertEqual(self._bereich(), index)
                self.assertEqual(self._aktive_knoepfe(), [KNOEPFE[index]])

    # TC-I-OBF-67 · Issue #74 (AK 10): Alt+A, Alt+W, Alt+M, Strg+Tab und
    # Strg+Umschalt+Tab wechseln den Bereich; die Navigation folgt
    def test_tastenkuerzel(self):
        fenster_erzeugen(self)
        fenster_darstellen(self.wurzel)
        feld = self._widget("dauer_eingabe")
        feld.focus_force()
        self.wurzel.update()
        faelle = (
            ("<Alt-Key-w>", 1), ("<Alt-Key-m>", 2), ("<Alt-Key-a>", 0),
            ("<Control-Key-Tab>", 1), ("<Control-Shift-Key-Tab>", 0),
        )
        for taste, index in faelle:
            with self.subTest(taste=taste):
                self.wurzel.focus_get().event_generate(taste)
                self.wurzel.update()

                self.assertEqual(self._bereich(), index)
                self.assertEqual(self._aktive_knoepfe(), [KNOEPFE[index]])

    # TC-I-OBF-68 · Issue #74 (AK 10): Eingabetaste speichert in den
    # Feldern für Modulname, Dauer und Wochenziel wie bisher; vorher
    # wird wie bei der Bedienung der Bereich gewechselt
    def test_eingabetaste_in_den_feldern(self):
        fenster_erzeugen(self)
        fenster_darstellen(self.wurzel)
        schritte = (
            ("nav_module", "name_eingabe", "Mathematik"),
            ("nav_aktivitaet", "dauer_eingabe", "45"),
            ("nav_wochenuebersicht", "ziel_eingabe", "3"),
        )

        for knopf, feld, text in schritte:
            self._widget(knopf).invoke()
            if feld == "dauer_eingabe":
                self._widget("kategorie_auswahl").set("Arbeit")
            eingeben(self._widget(feld), text)
            # Tasten gehen an das Feld mit dem Fokus, wie nach einem
            # Klick in das Feld
            self._widget(feld).focus_force()
            self.wurzel.update()
            self._widget(feld).event_generate("<Return>")
            self.wurzel.update()

        self.assertEqual(
            tuple(self._widget("modul_auswahl").cget("values")),
            ("Mathematik",),
        )
        self.assertEqual(
            zeilen_lesen(self._widget("eintrag_liste")),
            [("13.11.2026", "45", "Arbeit", "")],
        )
        self.assertEqual(self._widget("kennzahl_ziel").cget("text"), "3:00 h")
        self.meldung.assert_not_called()

    # TC-I-OBF-69 · Issue #74 (AK 9): Start- und Mindestgröße; die
    # Reiterleiste ist durch die Navigation ersetzt
    def test_fenstergroesse(self):
        fenster_erzeugen(self)
        # Tk übernimmt die Größe erst, wenn es untätig ist
        self.wurzel.update_idletasks()

        self.assertEqual(self.wurzel.minsize(), (720, 560))
        self.assertTrue(self.wurzel.geometry().startswith("980x680"))
        self.assertEqual(
            self._widget("bereiche").cget("style"), "Seiten.TNotebook"
        )

    # TC-I-OBF-70 · Issue #74 (AK 9, AK 8): in der Mindestgröße sind in
    # allen drei Bereichen alle Bedienelemente ganz sichtbar, auch mit
    # langen Modulnamen, vielen Modulen und vielen Einträgen
    def test_erreichbar_in_mindestgroesse(self):
        self._viele_daten_anlegen()
        fenster_erzeugen(self)
        fenster_darstellen(self.wurzel, "720x560")

        for index, knopf in enumerate(KNOEPFE):
            self._widget(knopf).invoke()
            self.wurzel.update()
            seite = self.wurzel.nametowidget(self._widget("bereiche").select())
            elemente = self._bedienelemente(seite)
            elemente += self._bedienelemente(self._widget("navigation"))
            elemente += [
                self._widget("woche_zurueck_knopf"),
                self._widget("woche_vor_knopf"),
            ]
            self.assertGreater(len(elemente), 5)
            for element in elemente:
                with self.subTest(bereich=BEREICHE[index],
                                  element=element.winfo_name()):
                    self.assertTrue(element.winfo_ismapped())
                    self.assertTrue(self._ganz_sichtbar(element))
        # KW und Datumsbereich werden nicht abgeschnitten (E11).
        anzeige = self._widget("woche_anzeige")
        self.assertLessEqual(anzeige.winfo_reqwidth(), anzeige.winfo_width())

    # TC-I-OBF-71 · Issue #74 (AK 7): das Hauptfenster setzt das eigene
    # Anwendungsicon
    def test_anwendungsicon(self):
        with mock.patch.object(self.wurzel, "iconphoto") as iconphoto:
            fenster_erzeugen(self)

        iconphoto.assert_called_once()
        self.assertIs(iconphoto.call_args.args[0], True)

    # TC-I-OBF-79 · Issue #74 (AK 9, AK 8, AK 3): in der Mindestgröße
    # zeigen die Listen noch Zeilen, alle vier Kategorien und keine
    # Beschriftung ist abgeschnitten, auch die aktive Navigation
    def test_inhalte_in_mindestgroesse_lesbar(self):
        self._viele_daten_anlegen()
        fenster_erzeugen(self)
        fenster_darstellen(self.wurzel, "720x560")
        mindestzeilen = (
            ("eintrag_liste", 3), ("modul_summen", 3),
            ("kategorie_summen", 4), ("modul_liste", 3),
        )

        for knopf in KNOEPFE:
            self._widget(knopf).invoke()
            self.wurzel.update()
            seite = self.wurzel.nametowidget(self._widget("bereiche").select())
            beschriftungen = self._beschriftungen(seite)
            beschriftungen += self._beschriftungen(self._widget("navigation"))
            beschriftungen += self._bedienelemente(self._widget("navigation"))
            for element in beschriftungen:
                with self.subTest(bereich=knopf, element=element.winfo_name(),
                                  text=element.cget("text")):
                    self.assertLessEqual(
                        element.winfo_reqwidth(), element.winfo_width()
                    )
        for name, anzahl in mindestzeilen:
            with self.subTest(liste=name):
                self.assertGreaterEqual(self._sichtbare_zeilen(name), anzahl)
        self.assertEqual(
            self._widget("kategorie_summen_waagerecht").winfo_manager(), ""
        )

    def _beschriftungen(self, eltern):
        """Sichtbare TLabel mit Text unter eltern."""
        gefunden = []
        for kind in eltern.winfo_children():
            if (kind.winfo_class() == "TLabel" and kind.winfo_ismapped()
                    and str(kind.cget("text"))):
                gefunden.append(kind)
            gefunden += self._beschriftungen(kind)
        return gefunden

    def _sichtbare_zeilen(self, name):
        """Zeilen der Liste, die Tk ganz anzeigt (oben begonnen).

        yview liefert den sichtbaren Anteil; eine Zeile, die nur um
        ein Pixel nicht passt, zählt Tk nicht mit und zeichnet sie
        nicht.
        """
        self._widget(KNOEPFE[ANSICHT_DER_LISTE[name]]).invoke()
        self.wurzel.update()
        liste = self._widget(name)
        anfang, ende = liste.yview()
        self.assertEqual(anfang, 0.0)
        return round(ende * len(liste.get_children()))

    def _viele_daten_anlegen(self):
        for nummer in range(25):
            self.modul_service.anlegen(f"{NAME_50[:44]} {nummer:5d}")
        self.modul_service.anlegen(NAME_50)
        module = self.modul_service.alle_laden()
        for nummer, modul in enumerate(module):
            self.aktivitaet_service.eintragen(
                f"{9 + nummer % 5:02d}.11.2026", str(10 + nummer), "Lernen",
                modul.modul_id, date(2026, 11, 13),
            )
        # 585 Minuten bei 9 Stunden Ziel: „Ziel erreicht: …“ ist der
        # längste Satz des Zielvergleichs, der ungünstigste Fall für
        # die Höhe der Fortschrittskarte
        self.wochenziel_service.festlegen(date(2026, 11, 9), "9")

    def _bedienelemente(self, eltern):
        gefunden = []
        for kind in eltern.winfo_children():
            if kind.winfo_class() in BEDIENELEMENTE:
                gefunden.append(kind)
            gefunden += self._bedienelemente(kind)
        return gefunden

    def _ganz_sichtbar(self, element):
        """Prüft, ob element ganz in jedem seiner Eltern liegt."""
        x, y = element.winfo_rootx(), element.winfo_rooty()
        breite, hoehe = element.winfo_width(), element.winfo_height()
        eltern = element.nametowidget(element.winfo_parent())
        while True:
            ex, ey = eltern.winfo_rootx(), eltern.winfo_rooty()
            if (x < ex or y < ey
                    or x + breite > ex + eltern.winfo_width()
                    or y + hoehe > ey + eltern.winfo_height()):
                return False
            if eltern is self.wurzel:
                return breite > 1 and hoehe > 1
            eltern = eltern.nametowidget(eltern.winfo_parent())
