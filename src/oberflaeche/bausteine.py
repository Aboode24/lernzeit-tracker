"""Wiederverwendbare Gestaltungselemente (Schicht Benutzeroberfläche).

Seit #74. Karten, Kennzahlen, Tabellen und der Fortschrittsbalken sehen
in allen drei Bereichen gleich aus und verhalten sich gleich (DRY).
Die Bausteine kennen weder Services noch fachliche Regeln; sie zeigen
nur die übergebenen Texte und Werte an (ADR-004).
"""
from tkinter import Canvas, Frame, PhotoImage, Widget, font, ttk
from typing import List, Optional, Sequence, Tuple

from . import gestaltung

# Spalte einer Tabelle: (Tk-Name, Überschrift, Breite in Pixeln,
# Ausrichtung "w" für links oder "e" für rechts)
Spalte = Tuple[str, str, int, str]
# Zeile einer Tabelle: (Zeilenkennung oder None, angezeigte Werte)
Zeile = Tuple[Optional[str], Tuple[str, ...]]

# Platz neben dem längsten Namen: Innenabstand der Zelle und Luft
SPALTENRAND = 24
# Breite der Spalte für Farbmarken (Kategorien)
SYMBOLBREITE = 34
# Zeilen abwechselnd hell und getönt; erleichtert das Lesen langer
# Listen
STREIFEN = ("hell", "getoent")
# Fortschrittsbalken: Höhe und angeforderte Breite in Pixeln; die
# tatsächliche Breite folgt dem Fenster
BALKEN_HOEHE = 12
BALKEN_BREITE = 240
# Farbstreifen oben an einer Kennzahl
STREIFEN_HOEHE = 4
# Füllung des Balkens bei 100 %
VOLL = 100
# Rahmen um eine Kennzahl in Pixeln
KENNZAHL_RAHMEN = 1
# Lage des Leerhinweises (relativ): mittig, etwas unter der Mitte,
# weil oben die Kopfzeile der Tabelle steht
HINWEIS_LAGE = (0.5, 0.55)


def karte_erzeugen(
    eltern: Widget, titel: Optional[str]
) -> Tuple[ttk.Frame, ttk.Frame]:
    """Erzeugt eine weiße Karte mit Rahmen und optionalem Titel.

    Der Aufrufer platziert die Karte und füllt den Inhaltsbereich.

    Parameter:
        eltern: Widget, in dem die Karte liegt.
        titel: Überschrift der Karte oder None.

    Rückgabe:
        (Karte, Inhaltsbereich).
    """
    karte = ttk.Frame(
        eltern, style="Karte.TFrame",
        padding=(gestaltung.ABSTAND_GROSS, gestaltung.ABSTAND_KARTEN),
    )
    # Zeile 0: Titel links, rechts Platz für kopf_ergaenzen; Zeile 1:
    # Inhalt, der mit der Karte wächst
    karte.columnconfigure(0, weight=1)
    karte.rowconfigure(1, weight=1)
    if titel is not None:
        ttk.Label(karte, text=titel, style="Kartentitel.TLabel").grid(
            row=0, column=0, sticky="w", pady=(0, gestaltung.ABSTAND)
        )
    inhalt = ttk.Frame(karte, style="Inhalt.TFrame")
    inhalt.grid(row=1, column=0, columnspan=2, sticky="nsew")
    return karte, inhalt


def kopf_ergaenzen(karte: ttk.Frame, element: Widget) -> None:
    """Setzt ein Element rechts in die Titelzeile einer Karte.

    So brauchen z. B. ein Löschknopf oder die Anzahl der Module keine
    eigene Zeile; die Liste darunter behält mehr Höhe (#74, AK 9).

    Parameter:
        karte: Karte aus karte_erzeugen.
        element: Widget mit der Karte als Eltern.
    """
    element.grid(
        row=0, column=1, sticky="e", padx=(gestaltung.ABSTAND, 0),
        pady=(0, gestaltung.ABSTAND),
    )


def kennzahl_erzeugen(
    eltern: Widget, titel: str, name: str, farbe: str
) -> Tuple[ttk.Frame, ttk.Label, ttk.Label]:
    """Erzeugt eine Karte für eine Kennzahl des Dashboards (#74).

    Parameter:
        eltern: Widget, in dem die Karte liegt.
        titel: Beschriftung, z. B. "Gelernt".
        name: Tk-Name des Werts; die Erklärung heißt name + "_hinweis".
        farbe: Farbe des Streifens oben, #RRGGBB.

    Rückgabe:
        (Karte, Wert, Erklärung); Wert und Erklärung setzt der
        Aufrufer mit configure(text=...).
    """
    karte = ttk.Frame(
        eltern, style="Karte.TFrame", padding=KENNZAHL_RAHMEN
    )
    # Farbstreifen als einfacher Tk-Rahmen: eine Farbe ohne eigenen
    # ttk-Stil je Kennzahl
    Frame(karte, background=farbe, height=STREIFEN_HOEHE).pack(fill="x")
    # Oben und unten gleich wenig Rand: die Kennzahlen bleiben flach
    # und lassen den Listen darunter Platz (TC-I-OBF-79)
    innen = ttk.Frame(
        karte, style="Inhalt.TFrame",
        padding=(gestaltung.ABSTAND_GROSS, gestaltung.ABSTAND),
    )
    innen.pack(fill="both", expand=True)
    ttk.Label(innen, text=titel, style="Kennzahltitel.TLabel").pack(
        anchor="w"
    )
    wert = ttk.Label(innen, name=name, style="Kennzahl.TLabel")
    wert.pack(anchor="w")
    hinweis = ttk.Label(
        innen, name=f"{name}_hinweis", style="KarteHinweis.TLabel"
    )
    hinweis.pack(anchor="w")
    return karte, wert, hinweis


def umbrechen(beschriftung: ttk.Label) -> None:
    """Bricht den Text einer Beschriftung an ihrer Breite um.

    Lange Sätze werden in einem schmalen Fenster nicht abgeschnitten,
    sondern auf eine zweite Zeile gesetzt (Issue #74, AK 9).

    Parameter:
        beschriftung: Label, das mit fill="x" oder sticky="ew" liegt.
    """
    beschriftung.bind(
        "<Configure>",
        lambda ereignis: beschriftung.configure(wraplength=ereignis.width),
        add="+",
    )


class Tabelle:
    """Liste mit Kopfzeile, Scrollleisten und Leerhinweis (#74).

    Die Tabelle legt sich mit pack in eltern. Scrollleisten erscheinen
    nur, wenn Zeilen oder Spalten nicht ganz sichtbar sind. Die
    Namensspalte ist mindestens so breit wie der längste Name (E14),
    damit lange Modulnamen nicht abgeschnitten werden.

    Parameter:
        eltern: Widget, in dem die Tabelle liegt.
        name: Tk-Name der Liste; Scrollleisten und Leerhinweis heißen
            name + "_senkrecht", "_waagerecht" und "_leer".
        spalten: (Tk-Name, Überschrift, Breite, Ausrichtung) je Spalte.
        zeilen: Sichtbare Zeilen, wenn genug Platz ist.
        leer_text: Hinweis, solange die Tabelle keine Zeilen hat.
        namensspalte: Tk-Name der Spalte, die mit dem Fenster wächst.
        mit_symbol: True für eine schmale Bildspalte vorne (Farbmarke).
        auswahl: "browse" (eine Zeile wählbar) oder "none".
    """

    def __init__(
        self,
        eltern: Widget,
        name: str,
        spalten: Sequence[Spalte],
        zeilen: int,
        leer_text: str,
        namensspalte: str,
        mit_symbol: bool = False,
        auswahl: str = "browse",
    ) -> None:
        self._namensspalte = namensspalte
        self._spaltennamen = [spalte[0] for spalte in spalten]
        self._grundbreite = 0
        self._schrift = font.Font(
            root=eltern, name="TkDefaultFont", exists=True
        )
        rahmen = ttk.Frame(eltern, style="Inhalt.TFrame")
        rahmen.pack(fill="both", expand=True)
        rahmen.columnconfigure(0, weight=1)
        rahmen.rowconfigure(0, weight=1)
        self._liste = ttk.Treeview(
            rahmen, name=name, columns=self._spaltennamen,
            show="tree headings" if mit_symbol else "headings",
            height=zeilen, selectmode=auswahl,
        )
        self._liste.grid(row=0, column=0, sticky="nsew")
        self._spalten_einrichten(spalten, mit_symbol)
        self._senkrecht = self._scrollleiste_erzeugen(
            rahmen, f"{name}_senkrecht", "vertical"
        )
        self._waagerecht = self._scrollleiste_erzeugen(
            rahmen, f"{name}_waagerecht", "horizontal"
        )
        # Erst nach der Liste erzeugt, damit der Hinweis über ihr liegt
        self._hinweis = ttk.Label(
            rahmen, name=f"{name}_leer", text=leer_text,
            style="Leer.TLabel",
        )
        self._hinweis_zeigen(True)

    def liste(self) -> ttk.Treeview:
        """Liefert die Liste, z. B. für Auswahl und Ereignisse."""
        return self._liste

    def zeilen_setzen(
        self, zeilen: Sequence[Zeile], symbole: Sequence[PhotoImage] = ()
    ) -> None:
        """Ersetzt alle Zeilen der Tabelle.

        Parameter:
            zeilen: (Zeilenkennung oder None, Werte) in der Reihenfolge
                der Anzeige; die Reihenfolge kommt aus der Logik.
            symbole: Optional je Zeile ein Bild für die erste Spalte.
        """
        self._liste.delete(*self._liste.get_children())
        for nummer, (kennung, werte) in enumerate(zeilen):
            optionen = {
                "values": werte, "tags": (STREIFEN[nummer % 2],),
            }
            if kennung is not None:
                optionen["iid"] = kennung
            if symbole:
                optionen["image"] = symbole[nummer]
            self._liste.insert("", "end", **optionen)
        self._namensspalte_anpassen(zeilen)
        self._hinweis_zeigen(not zeilen)

    def _spalten_einrichten(
        self, spalten: Sequence[Spalte], mit_symbol: bool
    ) -> None:
        for name, ueberschrift, breite, ausrichtung in spalten:
            self._liste.heading(name, text=ueberschrift, anchor=ausrichtung)
            # Nur die Namensspalte wächst mit dem Fenster.
            self._liste.column(
                name, width=breite, minwidth=breite, anchor=ausrichtung,
                stretch=name == self._namensspalte,
            )
            if name == self._namensspalte:
                self._grundbreite = breite
        if mit_symbol:
            self._liste.column(
                "#0", width=SYMBOLBREITE, minwidth=SYMBOLBREITE,
                stretch=False, anchor="center",
            )
        self._liste.tag_configure(
            STREIFEN[1], background=gestaltung.FARBE_ZEILE_GETOENT
        )

    def _scrollleiste_erzeugen(
        self, rahmen: ttk.Frame, name: str, richtung: str
    ) -> ttk.Scrollbar:
        """Erzeugt eine Scrollleiste, die nur bei Bedarf erscheint."""
        senkrecht = richtung == "vertical"
        leiste = ttk.Scrollbar(
            rahmen, name=name, orient=richtung,
            command=self._liste.yview if senkrecht else self._liste.xview,
        )
        if senkrecht:
            leiste.grid(row=0, column=1, sticky="ns")
            self._liste.configure(
                yscrollcommand=lambda anfang, ende: self._scrollen(
                    leiste, anfang, ende
                )
            )
        else:
            leiste.grid(row=1, column=0, sticky="ew")
            self._liste.configure(
                xscrollcommand=lambda anfang, ende: self._scrollen(
                    leiste, anfang, ende
                )
            )
        # Erst sichtbar, wenn Tk meldet, dass nicht alles hineinpasst
        leiste.grid_remove()
        return leiste

    @staticmethod
    def _scrollen(leiste: ttk.Scrollbar, anfang: str, ende: str) -> None:
        """Zeigt die Scrollleiste nur, wenn nicht alles sichtbar ist."""
        if float(anfang) <= 0.0 and float(ende) >= 1.0:
            leiste.grid_remove()
        else:
            leiste.grid()
        leiste.set(anfang, ende)

    def _namensspalte_anpassen(self, zeilen: Sequence[Zeile]) -> None:
        """Macht die Namensspalte so breit wie den längsten Namen."""
        index = self._spaltennamen.index(self._namensspalte)
        breiten: List[int] = [self._grundbreite]
        breiten += [
            self._schrift.measure(werte[index]) + SPALTENRAND
            for _, werte in zeilen
        ]
        breite = max(breiten)
        self._liste.column(self._namensspalte, minwidth=breite)
        if int(self._liste.column(self._namensspalte, "width")) < breite:
            self._liste.column(self._namensspalte, width=breite)

    def _hinweis_zeigen(self, sichtbar: bool) -> None:
        if sichtbar:
            waagerecht, senkrecht = HINWEIS_LAGE
            self._hinweis.place(
                relx=waagerecht, rely=senkrecht, anchor="center"
            )
        else:
            self._hinweis.place_forget()


class Fortschrittsbalken:
    """Balken für den Fortschritt zum Wochenziel (#74, E20).

    Der Balken legt sich mit pack in eltern und füllt die Breite. Er
    zeigt nur den übergebenen Prozentwert an; ohne Ziel bleibt er leer.
    Die Füllung reicht höchstens bis 100 %.
    """

    def __init__(self, eltern: Widget, name: str) -> None:
        self._prozent: Optional[int] = None
        self._erreicht = False
        self._leinwand = Canvas(
            eltern, name=name, height=BALKEN_HOEHE, width=BALKEN_BREITE,
            background=gestaltung.FARBE_KARTE, highlightthickness=0,
            borderwidth=0,
        )
        self._leinwand.pack(fill="x")
        self._leinwand.bind("<Configure>", self._zeichnen)

    def anzeigen(self, prozent: Optional[int], erreicht: bool) -> None:
        """Zeigt den Fortschritt an.

        Parameter:
            prozent: Fortschritt in Prozent oder None ohne Ziel; Werte
                über 100 füllen den Balken ganz.
            erreicht: True, wenn das Ziel erreicht ist (E20); dann
                ist die Füllung grün statt blau.
        """
        self._prozent = prozent
        self._erreicht = erreicht
        self._zeichnen()

    def _zeichnen(self, _ereignis: object = None) -> None:
        """Zeichnet Spur und Füllung neu, passend zur Breite."""
        leinwand = self._leinwand
        leinwand.delete("all")
        # Die vergebene Breite gilt auch, wenn die Seite gerade
        # ausgeblendet ist; beim Einblenden kommt kein <Configure>,
        # wenn sich die Größe nicht ändert (Befund #74).
        breite = leinwand.winfo_width()
        if breite <= 1:
            # Noch nie angeordnet: die angeforderte Breite
            breite = int(leinwand.cget("width"))
        self._streifen(breite, gestaltung.FARBE_SPUR, "spur")
        # None (kein Ziel) und 0 % zeigen keine Füllung.
        if not self._prozent:
            return
        anteil = min(self._prozent, VOLL) / VOLL
        farbe = (
            gestaltung.FARBE_ERFOLG_FLAECHE if self._erreicht
            else gestaltung.FARBE_AKZENT
        )
        # Mindestens so breit wie hoch, damit 1 % noch zu sehen ist
        self._streifen(max(breite * anteil, BALKEN_HOEHE), farbe, "fuellung")

    def _streifen(self, breite: float, farbe: str, markierung: str) -> None:
        """Zeichnet einen Streifen mit runden Enden ab dem linken Rand."""
        hoehe = BALKEN_HOEHE
        optionen = {"fill": farbe, "outline": "", "tags": markierung}
        self._leinwand.create_oval(0, 0, hoehe, hoehe, **optionen)
        self._leinwand.create_oval(breite - hoehe, 0, breite, hoehe,
                                   **optionen)
        self._leinwand.create_rectangle(
            hoehe / 2, 0, breite - hoehe / 2, hoehe, **optionen
        )
