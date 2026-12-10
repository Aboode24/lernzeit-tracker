"""Zentrale Farben, Schriften, Abstände und Stile (Oberfläche).

«utility»-Modul nach ADR-004, seit #74. Alle Ansichten verwenden die
hier benannten ttk-Stile; Farben und Größen stehen nur hier
(Gestaltungskonzept in docs/design/gestaltungskonzept.md). Das Modul
lädt außerdem die eigenen Bilder aus dem Ordner bilder/.
"""
from pathlib import Path
from tkinter import PhotoImage, Tk, Widget, font, ttk

# Farben (Gestaltungskonzept, Abschnitt „Farben“). Text steht nur auf
# Farben mit einem Kontrast von mindestens 4,5 : 1 (WCAG 2.1, AA).
FARBE_NAVIGATION = "#14243C"
FARBE_NAVIGATION_AKTIV = "#24395A"
FARBE_NAVIGATION_UEBER = "#1C3050"
FARBE_NAVIGATION_TEXT = "#C9D5E8"
FARBE_NAVIGATION_HINWEIS = "#8796AD"
FARBE_AKZENT = "#4479ED"
FARBE_AKZENT_TEXT = "#2F62D6"
FARBE_AKZENT_DUNKEL = "#2752B8"
FARBE_AKZENT_GEDRUECKT = "#1F4597"
FARBE_AKZENT_DEAKTIVIERT = "#A9BCE6"
FARBE_HINTERGRUND = "#F3F6FB"
FARBE_KARTE = "#FFFFFF"
FARBE_TEXT = "#17283E"
FARBE_TEXT_SEKUNDAER = "#5B6B82"
FARBE_TEXT_DEAKTIVIERT = "#9AA6B8"
FARBE_RAHMEN = "#DFE6EF"
FARBE_RAHMEN_FELD = "#C5D0DE"
FARBE_UEBER = "#EEF3FB"
FARBE_FELD_DEAKTIVIERT = "#EEF1F5"
FARBE_ZEILE_GETOENT = "#F7F9FC"
FARBE_KOPFZEILE = "#EEF2F8"
FARBE_AUSWAHL = "#DCE7FD"
FARBE_SPUR = "#E6ECF5"
FARBE_ERFOLG = "#0E7C5A"
FARBE_ERFOLG_FLAECHE = "#14A38B"
FARBE_FEHLER = "#C62828"
FARBE_FEHLER_RAHMEN = "#E7B3B3"
FARBE_FEHLER_UEBER = "#FDEDED"
FARBE_WARNUNG_FLAECHE = "#E8913A"
FARBE_NEUTRAL_FLAECHE = "#8A97AB"

# Farbmarken der vier Kategorien (E3); als Tupel, weil auf Modulebene
# nur unveränderliche Konstanten stehen (Coding-Standard, 5a)
KATEGORIE_FARBEN = (
    ("Lernen", FARBE_AKZENT),
    ("Arbeit", FARBE_WARNUNG_FLAECHE),
    ("Freizeit", FARBE_ERFOLG_FLAECHE),
    ("Sonstiges", FARBE_NEUTRAL_FLAECHE),
)

# Schrift: Windows-Systemschrift, sonst die Standardschrift von Tk
SCHRIFTFAMILIE = "Segoe UI"
SCHRIFT_KLEIN = 9
SCHRIFT_NORMAL = 10
SCHRIFT_KARTENTITEL = 11
SCHRIFT_WOCHE = 12
SCHRIFT_TITEL = 13
SCHRIFT_KENNZAHL = 18

# Abstände in Pixeln (Raster von 4 Pixeln)
ABSTAND_KLEIN = 4
ABSTAND = 8
ABSTAND_KARTEN = 12
ABSTAND_GROSS = 16
ZEILENHOEHE = 26

# Innenabstand der Knöpfe und Felder: (waagerecht, senkrecht)
KNOPF_RAND = (10, 6)
NAVIGATION_RAND = (12, 9)
FELD_RAND = (6, 4)
# Pfeile von Auswahlfeldern und Scrollleisten in Pixeln
PFEIL_AUSWAHL = 14
PFEIL_SCROLLLEISTE = 13

# Ordner mit den eigenen Bildern; über den Pfad dieser Datei und nicht
# über das Arbeitsverzeichnis, damit der Start von überall gelingt
BILDORDNER = Path(__file__).resolve().parent / "bilder"
ICON_GROESSEN = (16, 32, 48, 256)


def schriftfamilie_waehlen(wurzel: Tk) -> str:
    """Liefert Segoe UI, falls vorhanden, sonst die Standardschrift.

    Parameter:
        wurzel: Hauptfenster der Anwendung.

    Rückgabe:
        Name der Schriftfamilie für alle Bereiche.
    """
    if SCHRIFTFAMILIE in font.families(wurzel):
        return SCHRIFTFAMILIE
    return font.Font(
        root=wurzel, name="TkDefaultFont", exists=True
    ).actual("family")


def stile_einrichten(wurzel: Tk) -> None:
    """Richtet Design, Schriften und alle benannten Stile ein (#74).

    Verwendet das mitgelieferte ttk-Design „clam“, weil das
    Windows-Design „vista“ eigene Farben für Knöpfe und Felder
    ignoriert (Gestaltungskonzept, Abschnitt „Technik“).

    Parameter:
        wurzel: Hauptfenster der Anwendung.
    """
    familie = schriftfamilie_waehlen(wurzel)
    for name in ("TkDefaultFont", "TkTextFont", "TkMenuFont"):
        font.Font(root=wurzel, name=name, exists=True).configure(
            family=familie, size=SCHRIFT_NORMAL
        )
    font.Font(root=wurzel, name="TkHeadingFont", exists=True).configure(
        family=familie, size=SCHRIFT_KLEIN, weight="bold"
    )
    stil = ttk.Style(wurzel)
    stil.theme_use("clam")
    _grundstile(stil, familie)
    _knopfstile(stil, familie)
    _eingabestile(stil, wurzel)
    _tabellenstile(stil)
    _navigationsstile(stil, familie)


def kategorie_farbe(kategorie: str) -> str:
    """Liefert die Farbmarke einer Kategorie (E3).

    Parameter:
        kategorie: Lernen, Arbeit, Freizeit oder Sonstiges.

    Rückgabe:
        Farbe als #RRGGBB; für eine unbekannte Kategorie Grau.
    """
    for name, farbe in KATEGORIE_FARBEN:
        if name == kategorie:
            return farbe
    return FARBE_NEUTRAL_FLAECHE


def bild_laden(eltern: Widget, name: str) -> PhotoImage:
    """Lädt ein eigenes Bild aus dem Ordner bilder/.

    Der Aufrufer muss das Bild in einem Attribut aufbewahren; sonst
    entfernt Python es, und Tk zeigt eine leere Fläche.

    Parameter:
        eltern: Widget, zu dessen Fenster das Bild gehört.
        name: Dateiname ohne „.png“, z. B. "navigation_module".

    Rückgabe:
        Das geladene Bild.

    Ausnahmen:
        tkinter.TclError: Die Bilddatei fehlt oder ist beschädigt.
    """
    return PhotoImage(master=eltern, file=str(BILDORDNER / f"{name}.png"))


def anwendungsicon_setzen(wurzel: Tk) -> None:
    """Setzt das eigene Anwendungsicon für Fenster und Taskleiste.

    Tk übernimmt die Bilddaten beim Aufruf; die Bilder müssen danach
    nicht aufbewahrt werden. True: auch für spätere Fenster.

    Parameter:
        wurzel: Hauptfenster der Anwendung.

    Ausnahmen:
        tkinter.TclError: Eine Bilddatei des Icons fehlt.
    """
    bilder = [
        bild_laden(wurzel, f"anwendungsicon_{groesse}")
        for groesse in ICON_GROESSEN
    ]
    wurzel.iconphoto(True, *bilder)


def _grundstile(stil: ttk.Style, familie: str) -> None:
    """Hintergründe, Karten und Beschriftungen."""
    stil.configure(
        ".", background=FARBE_HINTERGRUND, foreground=FARBE_TEXT,
        bordercolor=FARBE_RAHMEN_FELD, focuscolor=FARBE_AKZENT,
        troughcolor=FARBE_HINTERGRUND, selectbackground=FARBE_AUSWAHL,
        selectforeground=FARBE_TEXT,
    )
    stil.configure("TFrame", background=FARBE_HINTERGRUND)
    stil.configure(
        "Karte.TFrame", background=FARBE_KARTE, relief="solid",
        borderwidth=1, bordercolor=FARBE_RAHMEN,
        lightcolor=FARBE_RAHMEN, darkcolor=FARBE_RAHMEN,
    )
    stil.configure("Inhalt.TFrame", background=FARBE_KARTE)
    stil.configure("Leiste.TFrame", background=FARBE_KARTE)
    beschriftungen = (
        ("TLabel", FARBE_HINTERGRUND, FARBE_TEXT, SCHRIFT_NORMAL, ""),
        ("Karte.TLabel", FARBE_KARTE, FARBE_TEXT, SCHRIFT_NORMAL, ""),
        ("Feld.TLabel", FARBE_KARTE, FARBE_TEXT_SEKUNDAER, SCHRIFT_KLEIN,
         "bold"),
        ("Hinweis.TLabel", FARBE_HINTERGRUND, FARBE_TEXT_SEKUNDAER,
         SCHRIFT_KLEIN, ""),
        ("KarteHinweis.TLabel", FARBE_KARTE, FARBE_TEXT_SEKUNDAER,
         SCHRIFT_KLEIN, ""),
        ("Kartentitel.TLabel", FARBE_KARTE, FARBE_TEXT,
         SCHRIFT_KARTENTITEL, "bold"),
        ("Kennzahltitel.TLabel", FARBE_KARTE, FARBE_TEXT_SEKUNDAER,
         SCHRIFT_KLEIN, "bold"),
        ("Kennzahl.TLabel", FARBE_KARTE, FARBE_TEXT, SCHRIFT_KENNZAHL,
         "bold"),
        ("Zielvergleich.TLabel", FARBE_KARTE, FARBE_TEXT, SCHRIFT_NORMAL,
         "bold"),
        ("Prozent.TLabel", FARBE_KARTE, FARBE_AKZENT_TEXT,
         SCHRIFT_KARTENTITEL, "bold"),
        ("ProzentErreicht.TLabel", FARBE_KARTE, FARBE_ERFOLG,
         SCHRIFT_KARTENTITEL, "bold"),
        ("Erfolg.TLabel", FARBE_HINTERGRUND, FARBE_ERFOLG, SCHRIFT_NORMAL,
         "bold"),
        ("KarteErfolg.TLabel", FARBE_KARTE, FARBE_ERFOLG, SCHRIFT_KLEIN,
         "bold"),
        ("Woche.TLabel", FARBE_KARTE, FARBE_TEXT, SCHRIFT_WOCHE, "bold"),
        ("Leer.TLabel", FARBE_KARTE, FARBE_TEXT_SEKUNDAER, SCHRIFT_NORMAL,
         ""),
    )
    for name, grund, farbe, groesse, gewicht in beschriftungen:
        stil.configure(
            name, background=grund, foreground=farbe,
            font=(familie, groesse, gewicht),
        )


def _knopfstile(stil: ttk.Style, familie: str) -> None:
    """Haupt-, normale und Lösch-Schaltflächen mit ihren Zuständen."""
    stil.configure(
        "TButton", background=FARBE_KARTE, foreground=FARBE_TEXT,
        bordercolor=FARBE_RAHMEN_FELD, lightcolor=FARBE_KARTE,
        darkcolor=FARBE_KARTE, padding=KNOPF_RAND, relief="solid",
    )
    stil.map(
        "TButton",
        background=[("disabled", FARBE_FELD_DEAKTIVIERT),
                    ("pressed", FARBE_RAHMEN), ("active", FARBE_UEBER)],
        foreground=[("disabled", FARBE_TEXT_DEAKTIVIERT)],
        bordercolor=[("focus", FARBE_AKZENT)],
    )
    stil.configure(
        "Primaer.TButton", background=FARBE_AKZENT_TEXT,
        foreground=FARBE_KARTE, bordercolor=FARBE_AKZENT_TEXT,
        lightcolor=FARBE_AKZENT_TEXT, darkcolor=FARBE_AKZENT_TEXT,
        focuscolor=FARBE_KARTE, font=(familie, SCHRIFT_NORMAL, "bold"),
    )
    stil.map(
        "Primaer.TButton",
        background=[("disabled", FARBE_AKZENT_DEAKTIVIERT),
                    ("pressed", FARBE_AKZENT_GEDRUECKT),
                    ("active", FARBE_AKZENT_DUNKEL)],
        lightcolor=[("pressed", FARBE_AKZENT_GEDRUECKT),
                    ("active", FARBE_AKZENT_DUNKEL)],
        darkcolor=[("pressed", FARBE_AKZENT_GEDRUECKT),
                   ("active", FARBE_AKZENT_DUNKEL)],
        bordercolor=[("focus", FARBE_NAVIGATION)],
    )
    stil.configure(
        "Gefahr.TButton", foreground=FARBE_FEHLER,
        bordercolor=FARBE_FEHLER_RAHMEN,
    )
    stil.map(
        "Gefahr.TButton",
        background=[("disabled", FARBE_FELD_DEAKTIVIERT),
                    ("pressed", FARBE_FEHLER_RAHMEN),
                    ("active", FARBE_FEHLER_UEBER)],
        foreground=[("disabled", FARBE_TEXT_DEAKTIVIERT)],
        bordercolor=[("focus", FARBE_FEHLER)],
    )


def _eingabestile(stil: ttk.Style, wurzel: Tk) -> None:
    """Eingabefelder und Auswahllisten mit Fokus und Sperre."""
    for name in ("TEntry", "TCombobox"):
        stil.configure(
            name, fieldbackground=FARBE_KARTE, foreground=FARBE_TEXT,
            bordercolor=FARBE_RAHMEN_FELD, lightcolor=FARBE_KARTE,
            darkcolor=FARBE_KARTE, padding=FELD_RAND, arrowsize=PFEIL_AUSWAHL,
        )
        stil.map(
            name,
            bordercolor=[("focus", FARBE_AKZENT)],
            lightcolor=[("focus", FARBE_AKZENT)],
            fieldbackground=[("disabled", FARBE_FELD_DEAKTIVIERT),
                             ("readonly", FARBE_KARTE)],
            foreground=[("disabled", FARBE_TEXT_DEAKTIVIERT)],
        )
    stil.map(
        "TCombobox", background=[("active", FARBE_UEBER)],
        selectbackground=[("readonly", FARBE_KARTE)],
        selectforeground=[("readonly", FARBE_TEXT)],
    )
    # Aufklappliste der Auswahlfelder: gleiche Schrift und Auswahlfarbe
    wurzel.option_add("*TCombobox*Listbox.background", FARBE_KARTE)
    wurzel.option_add("*TCombobox*Listbox.selectBackground", FARBE_AUSWAHL)
    wurzel.option_add("*TCombobox*Listbox.selectForeground", FARBE_TEXT)
    stil.configure(
        "TScrollbar", background=FARBE_RAHMEN_FELD,
        troughcolor=FARBE_HINTERGRUND, bordercolor=FARBE_HINTERGRUND,
        lightcolor=FARBE_RAHMEN_FELD, darkcolor=FARBE_RAHMEN_FELD,
        arrowcolor=FARBE_TEXT_SEKUNDAER, arrowsize=PFEIL_SCROLLLEISTE,
    )
    stil.map("TScrollbar", background=[("active", FARBE_TEXT_DEAKTIVIERT)])


def _tabellenstile(stil: ttk.Style) -> None:
    """Tabellen: Kopfzeile, Zeilenhöhe und Auswahl."""
    stil.configure(
        "Treeview", background=FARBE_KARTE, fieldbackground=FARBE_KARTE,
        foreground=FARBE_TEXT, rowheight=ZEILENHOEHE, borderwidth=0,
        bordercolor=FARBE_RAHMEN, lightcolor=FARBE_RAHMEN,
        darkcolor=FARBE_RAHMEN, font="TkDefaultFont",
    )
    stil.map(
        "Treeview",
        background=[("selected", FARBE_AUSWAHL)],
        foreground=[("selected", FARBE_TEXT)],
    )
    stil.configure(
        "Treeview.Heading", background=FARBE_KOPFZEILE,
        foreground=FARBE_TEXT_SEKUNDAER, bordercolor=FARBE_RAHMEN,
        lightcolor=FARBE_KOPFZEILE, darkcolor=FARBE_KOPFZEILE,
        relief="flat", padding=(ABSTAND, ABSTAND_KLEIN),
        font="TkHeadingFont",
    )
    stil.map("Treeview.Heading", background=[("active", FARBE_RAHMEN)])


def _navigationsstile(stil: ttk.Style, familie: str) -> None:
    """Linke Navigationsleiste und ausgeblendete Reiterleiste."""
    stil.configure("Navigation.TFrame", background=FARBE_NAVIGATION)
    stil.configure("Markierung.TFrame", background=FARBE_NAVIGATION)
    stil.configure("MarkierungAktiv.TFrame", background=FARBE_AKZENT)
    for name, grund, farbe, groesse, gewicht in (
        ("Logotitel.TLabel", FARBE_NAVIGATION, FARBE_KARTE, SCHRIFT_TITEL,
         "bold"),
        ("Logountertitel.TLabel", FARBE_NAVIGATION,
         FARBE_NAVIGATION_HINWEIS, SCHRIFT_KLEIN, ""),
        ("Navigationshinweis.TLabel", FARBE_NAVIGATION,
         FARBE_NAVIGATION_HINWEIS, SCHRIFT_KLEIN, ""),
    ):
        stil.configure(
            name, background=grund, foreground=farbe,
            font=(familie, groesse, gewicht),
        )
    # Aktiv: hellere Fläche, weiße Schrift und Markierung links. Nicht
    # fett: fette Schrift ist breiter und würde in der schmalen Leiste
    # abgeschnitten (TC-I-OBF-79).
    for name, grund, farbe in (
        ("Navigation.TButton", FARBE_NAVIGATION, FARBE_NAVIGATION_TEXT),
        ("NavigationAktiv.TButton", FARBE_NAVIGATION_AKTIV, FARBE_KARTE),
    ):
        stil.configure(
            name, background=grund, foreground=farbe, anchor="w",
            bordercolor=grund, lightcolor=grund, darkcolor=grund,
            focuscolor=FARBE_NAVIGATION_TEXT, padding=NAVIGATION_RAND,
            font=(familie, SCHRIFT_NORMAL),
        )
    stil.map(
        "Navigation.TButton",
        background=[("pressed", FARBE_NAVIGATION_AKTIV),
                    ("active", FARBE_NAVIGATION_UEBER)],
        lightcolor=[("active", FARBE_NAVIGATION_UEBER)],
        darkcolor=[("active", FARBE_NAVIGATION_UEBER)],
        bordercolor=[("active", FARBE_NAVIGATION_UEBER)],
    )
    stil.map(
        "NavigationAktiv.TButton",
        background=[("active", FARBE_NAVIGATION_AKTIV)],
    )
    # Die Navigation ersetzt die Reiterleiste; die Reiter bleiben für
    # Alt+A, Alt+W, Alt+M und Strg+Tab erhalten (Gestaltungskonzept).
    stil.layout("Seiten.TNotebook.Tab", [])
    stil.configure(
        "Seiten.TNotebook", background=FARBE_HINTERGRUND, borderwidth=0,
        tabmargins=0, padding=0,
    )
