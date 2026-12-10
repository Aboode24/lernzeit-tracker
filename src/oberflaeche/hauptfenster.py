"""Hauptfenster der Anwendung (Schicht Benutzeroberfläche).

Das Hauptfenster erzeugt und besitzt die vier Ansichten und seit #74
die Navigation (Komposition, ADR-004), merkt sich die angezeigte Woche
und verbindet die Ansichten: Nach jeder Änderung lässt es die
Wochenübersicht neu berechnen und gibt sie an alle Ansichten weiter
(woche_anzeigen). Die Services erhält es von main und gibt sie an die
Ansichten weiter.
"""
from datetime import date
from tkinter import Frame, Tk, ttk
from typing import Callable

from ..logik.aktivitaeten import AktivitaetService
from ..logik.kalenderwoche import woche_wechseln, wochenbeginn_bestimmen
from ..logik.module import ModulService
from ..logik.wochenauswertung import WochenuebersichtService
from ..logik.wochenziele import WochenzielService
from . import gestaltung
from .aktivitaet_ansicht import AktivitaetAnsicht
from .dialoge import FENSTERTITEL
from .formatierung import woche_text_erzeugen
from .modul_ansicht import ModulAnsicht
from .navigation import Navigation
from .wochenuebersicht_ansicht import WochenuebersichtAnsicht
from .wochenziel_ansicht import WochenzielAnsicht

# Fenstergröße in Pixeln: Start und kleinste Größe, bei der alle
# Bedienelemente vollständig sichtbar bleiben (#26, #74)
STARTGROESSE = "980x680"
MINDESTBREITE = 720
MINDESTHOEHE = 560

# Wochenwechsel: eine Woche zurück oder vor (UC-03)
VORHERIGE_WOCHE = -1
NAECHSTE_WOCHE = 1

# Bereiche in der Reihenfolge der Navigation: Text des Reiters mit
# unterstrichenem Anfangsbuchstaben (Alt+A, Alt+W, Alt+M), Tk-Name des
# Knopfs und Bildname des Symbols (#74)
BEREICHE = (
    ("Aktivität eintragen", "nav_aktivitaet", "navigation_aktivitaet"),
    ("Wochenübersicht", "nav_wochenuebersicht",
     "navigation_wochenuebersicht"),
    ("Module", "nav_module", "navigation_module"),
)


class Hauptfenster:
    """Fenster mit Woche, Ansichten und Wochenwechsel (REQ-01–07)."""

    def __init__(
        self,
        wurzel: Tk,
        modul_service: ModulService,
        aktivitaet_service: AktivitaetService,
        wochenziel_service: WochenzielService,
        wochenuebersicht_service: WochenuebersichtService,
        heute_liefern: Callable[[], date],
    ) -> None:
        self._wurzel = wurzel
        self._wochenuebersicht_service = wochenuebersicht_service
        wurzel.title(FENSTERTITEL)
        wurzel.geometry(STARTGROESSE)
        wurzel.minsize(MINDESTBREITE, MINDESTHOEHE)
        wurzel.configure(background=gestaltung.FARBE_HINTERGRUND)
        gestaltung.stile_einrichten(wurzel)
        gestaltung.anwendungsicon_setzen(wurzel)
        # Rechts: Wochenleiste über den Bereichen. Erst nach der
        # Navigation mit pack platziert, damit die Navigation links
        # die ganze Höhe erhält.
        rechts = ttk.Frame(wurzel)
        self._wochenleiste_aufbauen(rechts)
        bereiche = ttk.Notebook(
            rechts, name="bereiche", style="Seiten.TNotebook"
        )
        bereiche.pack(fill="both", expand=True)
        seiten = []
        for text, _, _ in BEREICHE:
            seite = ttk.Frame(bereiche, padding=gestaltung.ABSTAND_KARTEN)
            # underline: Alt+A, Alt+W und Alt+M wechseln den Bereich;
            # Strg+Tab wechselt ebenfalls (enable_traversal).
            bereiche.add(seite, text=text, underline=0)
            seiten.append(seite)
        bereiche.enable_traversal()
        aktivitaet_seite, uebersicht_seite, modul_seite = seiten
        self._aktivitaet_ansicht = AktivitaetAnsicht(
            aktivitaet_seite, aktivitaet_service, modul_service,
            heute_liefern, self.woche_anzeigen,
        )
        self._uebersicht_ansicht = WochenuebersichtAnsicht(uebersicht_seite)
        # Das Wochenziel steht in der Karte „Fortschritt zum Wochenziel“
        self._wochenziel_ansicht = WochenzielAnsicht(
            self._uebersicht_ansicht.zielbereich(), wochenziel_service,
            self.woche_anzeigen,
        )
        self._modul_ansicht = ModulAnsicht(
            modul_seite, modul_service, self.module_geaendert
        )
        # Aufbewahren: die Navigation hält ihre Bilder (Ressourcen)
        self._navigation = Navigation(
            wurzel, bereiche,
            [(knopf, bild) for _, knopf, bild in BEREICHE],
        )
        rechts.pack(side="left", fill="both", expand=True)
        # Beim Start die aktuelle Woche (E11, AC-04.9). Schon hier und
        # nicht erst in starten(), damit das Fenster nie ohne Woche ist.
        self.woche_anzeigen(heute_liefern())

    def starten(self) -> None:
        """Zeigt das Fenster, bis die Lernende es schließt."""
        self._wurzel.mainloop()

    def woche_anzeigen(self, datum: date) -> None:
        """Zeigt die Woche, zu der datum gehört, in allen Ansichten.

        Wird beim Start, beim Wochenwechsel und nach jeder Änderung
        aufgerufen (E11, E23, AC-05.5, AC-07.1). Summen, Einträge und
        Zielvergleich berechnet der WochenuebersichtService.

        Parameter:
            datum: Ein beliebiger Tag der anzuzeigenden Woche.
        """
        montag = wochenbeginn_bestimmen(datum)
        self._angezeigter_montag = montag
        uebersicht = self._wochenuebersicht_service.berechnen(montag)
        self._woche_anzeige.configure(
            text=woche_text_erzeugen(
                uebersicht.kw_nummer, uebersicht.montag, uebersicht.sonntag
            )
        )
        self._uebersicht_ansicht.anzeigen(uebersicht)
        self._aktivitaet_ansicht.eintraege_anzeigen(uebersicht.eintraege)
        self._wochenziel_ansicht.anzeigen(montag, uebersicht.ziel_minuten)

    def module_geaendert(self) -> None:
        """Übernimmt neue und umbenannte Module in alle Ansichten.

        Wird von der ModulAnsicht nach jedem Anlegen und Umbenennen
        aufgerufen. Die Woche wird neu angezeigt, damit Liste und
        Summen den neuen Modulnamen zeigen (AC-01.1, AC-01.4).
        """
        self._aktivitaet_ansicht.module_aktualisieren()
        self.woche_anzeigen(self._angezeigter_montag)

    def _woche_wechseln_klicken(self, anzahl_wochen: int) -> None:
        """Wechselt zur vorherigen oder nächsten Woche (UC-03, E11)."""
        self.woche_anzeigen(
            woche_wechseln(self._angezeigter_montag, anzahl_wochen)
        )

    def _wochenleiste_aufbauen(self, eltern: ttk.Frame) -> None:
        """Leiste mit angezeigter Woche und Wochenwechsel (UC-03)."""
        leiste = ttk.Frame(
            eltern, style="Leiste.TFrame",
            padding=(gestaltung.ABSTAND_KARTEN, gestaltung.ABSTAND),
        )
        leiste.pack(fill="x")
        # Dünne Linie als Abgrenzung zu den Bereichen
        Frame(eltern, background=gestaltung.FARBE_RAHMEN, height=1).pack(
            fill="x"
        )
        leiste.columnconfigure(1, weight=1)
        ttk.Button(
            leiste, name="woche_zurueck_knopf", text="◀ Vorherige Woche",
            command=lambda: self._woche_wechseln_klicken(VORHERIGE_WOCHE),
        ).grid(row=0, column=0, rowspan=2)
        ttk.Label(
            leiste, text="Angezeigte Woche", style="KarteHinweis.TLabel",
            anchor="center",
        ).grid(row=0, column=1, sticky="ew")
        self._woche_anzeige = ttk.Label(
            leiste, name="woche_anzeige", style="Woche.TLabel",
            anchor="center",
        )
        self._woche_anzeige.grid(row=1, column=1, sticky="ew")
        ttk.Button(
            leiste, name="woche_vor_knopf", text="Nächste Woche ▶",
            command=lambda: self._woche_wechseln_klicken(NAECHSTE_WOCHE),
        ).grid(row=0, column=2, rowspan=2)
