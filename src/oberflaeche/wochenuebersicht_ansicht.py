"""Bereich mit Zielvergleich und Summen (Schicht Benutzeroberfläche).

Die Ansicht zeigt eine fertig berechnete Wochenuebersicht an: den
Zielvergleich, die Lernzeit je Modul und die Zeit je Kategorie
(REQ-04.3, REQ-05.2). Sie rechnet selbst nichts aus; Summen und
offene Zeit kommen aus dem WochenuebersichtService (ADR-004).
Seit #74 als Dashboard mit Kennzahlen und Fortschrittsbalken; der
Prozentwert ist nur ein Anzeigewert aus formatierung.
"""
from tkinter import Frame, PhotoImage, Widget, ttk
from typing import List, Tuple

from ..datenobjekte import Wochenuebersicht
from . import gestaltung
from .bausteine import (
    Fortschrittsbalken,
    Tabelle,
    karte_erzeugen,
    kennzahl_erzeugen,
    umbrechen,
)
from .formatierung import (
    KEIN_WERT,
    fortschritt_prozent_berechnen,
    kennzahl_text_erzeugen,
    stunden_text_erzeugen,
)
from .gestaltung import ABSTAND, ABSTAND_KARTEN, ABSTAND_KLEIN

# Sichtbare Zeilen der beiden Summenlisten, wenn genug Platz ist; so
# viele, wie es Kategorien gibt (E3)
ZEILEN_SUMMEN = 4
# Spalte der Summenlisten im Raster: Module links, Kategorien rechts
LINKS = 0
RECHTS = 1

# Spalten der Summenlisten: Tk-Name, Überschrift, Breite, Ausrichtung.
# Die Kategorien sind kurz (E3); ihre Liste ist schmal und lässt den
# Modulen den übrigen Platz.
BREITE_MODUL = 120
BREITE_KATEGORIE = 96
BREITE_MINUTEN = 72
SPALTEN_MODULE = (
    ("name", "Modul", BREITE_MODUL, "w"),
    ("minuten", "Minuten", BREITE_MINUTEN, "e"),
)
SPALTEN_KATEGORIEN = (
    ("name", "Kategorie", BREITE_KATEGORIE, "w"),
    ("minuten", "Minuten", BREITE_MINUTEN, "e"),
)
LEER_MODULE = "Diese Woche noch keine Lernzeit."

# Farbmarke einer Kategorie: Bildgröße und Rand in Pixeln
MARKE_GROESSE = 14
MARKE_RAND = 3

# Kennzahlen: Tk-Name, Titel, Farbe des Streifens
KENNZAHLEN = (
    ("kennzahl_gelernt", "Gelernt", gestaltung.FARBE_AKZENT),
    ("kennzahl_ziel", "Wochenziel", gestaltung.FARBE_NEUTRAL_FLAECHE),
    ("kennzahl_offen", "Noch offen", gestaltung.FARBE_WARNUNG_FLAECHE),
)
HINWEIS_GELERNT = "Kategorie Lernen"
HINWEIS_KEIN_ZIEL = "Kein Wochenziel festgelegt"
HINWEIS_ZIEL = "Ziel dieser Woche"
HINWEIS_OFFEN = "bis zum Wochenziel"
HINWEIS_ERREICHT = "✓ Ziel erreicht"
ZEICHEN_ERREICHT = "✓"


class WochenuebersichtAnsicht:
    """Zeigt Zielvergleich und Summen einer Woche (REQ-04, REQ-05)."""

    def __init__(self, eltern: Widget) -> None:
        self._rahmen = ttk.Frame(eltern)
        self._rahmen.pack(fill="both", expand=True)
        self._kennzahlen_aufbauen()
        self._fortschritt_aufbauen()
        listen = ttk.Frame(self._rahmen)
        listen.pack(fill="both", expand=True, pady=(ABSTAND_KARTEN, 0))
        # Nur die Modulliste wächst; die Kategorien behalten ihre Breite
        listen.columnconfigure(0, weight=1)
        listen.rowconfigure(0, weight=1)
        self._modul_summen = self._liste_aufbauen(
            listen, "Lernzeit je Modul", "modul_summen", SPALTEN_MODULE, LINKS
        )
        self._kategorie_summen = self._liste_aufbauen(
            listen, "Zeit je Kategorie", "kategorie_summen",
            SPALTEN_KATEGORIEN, RECHTS,
        )
        # Bilder aufbewahren, sonst zeigt Tk leere Flächen
        self._marken: List[PhotoImage] = []

    def zielbereich(self) -> ttk.Frame:
        """Bereich für die Zielverwaltung in der Fortschrittskarte.

        Das Hauptfenster übergibt ihn der WochenzielAnsicht; so stehen
        Fortschritt und Ziel in einer Karte (Issue #74).
        """
        return self._zielbereich

    def anzeigen(self, uebersicht: Wochenuebersicht) -> None:
        """Zeigt Zielvergleich und Summen der Woche (AC-05.1 bis 05.4).

        Summen stehen in Minuten wie in AC-05.1 und AC-07.1, der
        Zielvergleich und die Kennzahlen in Stunden und Minuten wie in
        AC-04.3.

        Parameter:
            uebersicht: Von WochenuebersichtService.berechnen.
        """
        self._kennzahlen_anzeigen(uebersicht)
        self._zielvergleich.configure(
            text=self._zielvergleich_text(uebersicht)
        )
        self._modul_summen.zeilen_setzen(
            self._zeilen(uebersicht.lernzeit_je_modul)
        )
        self._marken = [
            self._marke_erzeugen(gestaltung.kategorie_farbe(name))
            for name, _ in uebersicht.zeit_je_kategorie
        ]
        self._kategorie_summen.zeilen_setzen(
            self._zeilen(uebersicht.zeit_je_kategorie), self._marken
        )

    def _kennzahlen_aufbauen(self) -> None:
        """Drei Karten nebeneinander: Gelernt, Ziel, Noch offen."""
        leiste = ttk.Frame(self._rahmen)
        leiste.pack(fill="x")
        self._werte = []
        self._hinweise = []
        for spalte, (name, titel, farbe) in enumerate(KENNZAHLEN):
            leiste.columnconfigure(spalte, weight=1, uniform="kennzahl")
            karte, wert, hinweis = kennzahl_erzeugen(
                leiste, titel, name, farbe
            )
            karte.grid(
                row=0, column=spalte, sticky="nsew",
                padx=(0 if spalte == 0 else ABSTAND_KARTEN // 2,
                      0 if spalte == len(KENNZAHLEN) - 1
                      else ABSTAND_KARTEN // 2),
            )
            self._werte.append(wert)
            self._hinweise.append(hinweis)

    def _fortschritt_aufbauen(self) -> None:
        """Karte mit Zielvergleich, Prozentwert, Balken und Ziel.

        Der Zielvergleich steht als Satz oben, rechts daneben der
        Prozentwert; darunter der Balken und die Zielverwaltung. So
        bleibt in der Mindestgröße Platz für die Listen (#74, AK 9).
        """
        karte, inhalt = karte_erzeugen(self._rahmen, None)
        karte.pack(fill="x", pady=(ABSTAND_KARTEN, 0))
        kopf = ttk.Frame(inhalt, style="Inhalt.TFrame")
        kopf.pack(fill="x", pady=(0, ABSTAND))
        self._prozent = ttk.Label(
            kopf, name="fortschritt_prozent", style="Prozent.TLabel"
        )
        self._prozent.pack(side="right", anchor="n", padx=(ABSTAND, 0))
        self._zielvergleich = ttk.Label(
            kopf, name="zielvergleich", style="Zielvergleich.TLabel"
        )
        self._zielvergleich.pack(side="left", fill="x", expand=True)
        umbrechen(self._zielvergleich)
        self._balken = Fortschrittsbalken(inhalt, "ziel_fortschritt")
        # Trennlinie vor der Zielverwaltung
        Frame(
            inhalt, height=1, background=gestaltung.FARBE_RAHMEN
        ).pack(fill="x", pady=(ABSTAND, ABSTAND_KLEIN))
        self._zielbereich = ttk.Frame(inhalt, style="Inhalt.TFrame")
        self._zielbereich.pack(fill="x")

    def _liste_aufbauen(
        self,
        eltern: ttk.Frame,
        titel: str,
        name: str,
        spalten: Tuple[Tuple[str, str, int, str], ...],
        position: int,
    ) -> Tabelle:
        """Karte mit einer Summenliste; links Module, rechts Kategorien.

        Die Kategorien (RECHTS) haben eine Farbmarke und keinen
        Leerhinweis, weil immer alle vier erscheinen (AC-05.4).
        """
        mit_symbol = position == RECHTS
        karte, inhalt = karte_erzeugen(eltern, titel)
        # Kleiner Abstand zwischen den beiden Listen
        halb = ABSTAND_KARTEN // 2
        karte.grid(
            row=0, column=position, sticky="nsew",
            padx=(0, halb) if position == LINKS else (halb, 0),
        )
        return Tabelle(
            inhalt, name, spalten, ZEILEN_SUMMEN,
            "" if mit_symbol else LEER_MODULE, namensspalte="name",
            mit_symbol=mit_symbol, auswahl="none",
        )

    def _kennzahlen_anzeigen(self, uebersicht: Wochenuebersicht) -> None:
        """Setzt Kennzahlen, Prozentwert und Balken (#74, AC-04.6)."""
        ziel = uebersicht.ziel_minuten
        werte = (
            uebersicht.lernzeit_minuten, ziel, uebersicht.fehlende_minuten
        )
        for label, minuten in zip(self._werte, werte):
            label.configure(text=kennzahl_text_erzeugen(minuten))
        gelernt, ziel_hinweis, offen = self._hinweise
        gelernt.configure(text=HINWEIS_GELERNT)
        if ziel is None:
            # Ohne Ziel kein Vergleich und keine Prozentangabe (AC-04.6)
            ziel_hinweis.configure(text=HINWEIS_KEIN_ZIEL)
            offen.configure(text="")
            self._prozent.configure(text=KEIN_WERT, style="Prozent.TLabel")
            self._balken.anzeigen(None, False)
            return
        erreicht = bool(uebersicht.ziel_erreicht)
        prozent = fortschritt_prozent_berechnen(
            uebersicht.lernzeit_minuten, ziel
        )
        ziel_hinweis.configure(text=HINWEIS_ZIEL)
        offen.configure(text=HINWEIS_ERREICHT if erreicht else HINWEIS_OFFEN)
        if erreicht:
            self._prozent.configure(
                text=f"{ZEICHEN_ERREICHT} {prozent} %",
                style="ProzentErreicht.TLabel",
            )
        else:
            self._prozent.configure(
                text=f"{prozent} %", style="Prozent.TLabel"
            )
        self._balken.anzeigen(prozent, erreicht)

    def _marke_erzeugen(self, farbe: str) -> PhotoImage:
        """Kleines farbiges Quadrat als Marke einer Kategorie."""
        marke = PhotoImage(
            master=self._rahmen, width=MARKE_GROESSE, height=MARKE_GROESSE
        )
        ende = MARKE_GROESSE - MARKE_RAND
        marke.put(farbe, to=(MARKE_RAND, MARKE_RAND, ende, ende))
        return marke

    @staticmethod
    def _zeilen(
        paare: Tuple[Tuple[str, int], ...]
    ) -> List[Tuple[None, Tuple[str, str]]]:
        """(Name, Minuten) als Tabellenzeilen, Minuten als Text."""
        return [(None, (name, str(minuten))) for name, minuten in paare]

    @staticmethod
    def _zielvergleich_text(uebersicht: Wochenuebersicht) -> str:
        """Text des Zielvergleichs (AC-04.3, -04.4, -04.6, E20)."""
        if uebersicht.ziel_minuten is None:
            return "Für diese Woche ist kein Wochenziel festgelegt."
        gelernt = stunden_text_erzeugen(uebersicht.lernzeit_minuten)
        ziel = stunden_text_erzeugen(uebersicht.ziel_minuten)
        offen = stunden_text_erzeugen(uebersicht.fehlende_minuten)
        vergleich = (
            f"{gelernt} Stunden von {ziel} Stunden, "
            f"noch offen {offen} Stunden."
        )
        if uebersicht.ziel_erreicht:
            return f"Ziel erreicht: gelernt {vergleich}"
        return f"Gelernt {vergleich}"
