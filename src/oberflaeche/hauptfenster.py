"""Hauptfenster der Anwendung (Schicht Benutzeroberfläche).

Das Hauptfenster erzeugt und besitzt die Ansichten (Komposition,
ADR-004) und verbindet sie: Ändern sich die Module, aktualisiert es
die Modulauswahl beim Eintragen. Die Services erhält es von main und
gibt sie an die Ansichten weiter.
"""
from datetime import date
from tkinter import Tk, font, ttk
from typing import Callable

from ..logik.aktivitaeten import AktivitaetService
from ..logik.module import ModulService
from .aktivitaet_ansicht import AktivitaetAnsicht
from .dialoge import FENSTERTITEL
from .modul_ansicht import ModulAnsicht

# Fenstergröße in Pixeln: Start und kleinste Größe, bei der alle
# Bedienelemente vollständig sichtbar bleiben
STARTGROESSE = "760x540"
MINDESTBREITE = 620
MINDESTHOEHE = 460

# Farben: dunkles Blau für die Kopfzeile, Grün für Erfolgsmeldungen,
# Grau für Hinweise
FARBE_KOPF = "#1f4e79"
FARBE_KOPF_TEXT = "#ffffff"
FARBE_KOPF_UNTERTITEL = "#d6e4f0"
FARBE_ERFOLG = "#1e7b34"
FARBE_HINWEIS = "#555555"

# Schriftgrößen in Punkt und Innenabstände in Pixeln
SCHRIFT_TITEL = 16
SCHRIFT_UEBERSCHRIFT = 10
SCHRIFT_SPALTENKOPF = 9
RAND_KOPF = 12
RAND_BEREICHE = 6
RAND_REITER = (12, 4)


class Hauptfenster:
    """Fenster mit Eintragen und Modulverwaltung (REQ-01 bis -03)."""

    def __init__(
        self,
        wurzel: Tk,
        modul_service: ModulService,
        aktivitaet_service: AktivitaetService,
        heute_liefern: Callable[[], date],
    ) -> None:
        self._wurzel = wurzel
        wurzel.title(FENSTERTITEL)
        wurzel.geometry(STARTGROESSE)
        wurzel.minsize(MINDESTBREITE, MINDESTHOEHE)
        self._stile_einrichten()
        self._kopf_aufbauen()
        bereiche = ttk.Notebook(
            wurzel, name="bereiche", padding=RAND_BEREICHE
        )
        bereiche.pack(fill="both", expand=True)
        aktivitaet_seite = ttk.Frame(bereiche)
        modul_seite = ttk.Frame(bereiche)
        # underline: Alt+A und Alt+M wechseln den Bereich; Strg+Tab
        # wechselt ebenfalls (enable_traversal).
        bereiche.add(
            aktivitaet_seite, text="Aktivität eintragen", underline=0
        )
        bereiche.add(modul_seite, text="Module", underline=0)
        bereiche.enable_traversal()
        self._aktivitaet_ansicht = AktivitaetAnsicht(
            aktivitaet_seite, aktivitaet_service, modul_service,
            heute_liefern,
        )
        self._modul_ansicht = ModulAnsicht(
            modul_seite, modul_service, self.module_geaendert
        )

    def starten(self) -> None:
        """Zeigt das Fenster, bis die Lernende es schließt."""
        self._wurzel.mainloop()

    def module_geaendert(self) -> None:
        """Übernimmt neue und umbenannte Module in die Modulauswahl.

        Wird von der ModulAnsicht nach jedem Anlegen und Umbenennen
        aufgerufen (AC-01.1, AC-01.4).
        """
        self._aktivitaet_ansicht.module_aktualisieren()

    def _stile_einrichten(self) -> None:
        """Legt Schrift und Farben aller Bereiche einheitlich fest."""
        stil = ttk.Style(self._wurzel)
        familie = font.nametofont("TkDefaultFont").actual("family")
        stil.configure("Kopf.TFrame", background=FARBE_KOPF)
        stil.configure(
            "Kopftitel.TLabel", background=FARBE_KOPF,
            foreground=FARBE_KOPF_TEXT,
            font=(familie, SCHRIFT_TITEL, "bold"),
        )
        stil.configure(
            "Kopfuntertitel.TLabel", background=FARBE_KOPF,
            foreground=FARBE_KOPF_UNTERTITEL,
            font=(familie, SCHRIFT_UEBERSCHRIFT),
        )
        stil.configure("Erfolg.TLabel", foreground=FARBE_ERFOLG)
        stil.configure("Hinweis.TLabel", foreground=FARBE_HINWEIS)
        stil.configure(
            "TLabelframe.Label", font=(familie, SCHRIFT_UEBERSCHRIFT, "bold")
        )
        stil.configure(
            "Treeview.Heading", font=(familie, SCHRIFT_SPALTENKOPF, "bold")
        )
        stil.configure("TNotebook.Tab", padding=RAND_REITER)

    def _kopf_aufbauen(self) -> None:
        kopf = ttk.Frame(
            self._wurzel, style="Kopf.TFrame", padding=RAND_KOPF
        )
        kopf.pack(fill="x")
        ttk.Label(
            kopf, text=FENSTERTITEL, style="Kopftitel.TLabel"
        ).pack(anchor="w")
        ttk.Label(
            kopf, style="Kopfuntertitel.TLabel",
            text="Lernzeiten und andere Aktivitäten erfassen",
        ).pack(anchor="w")
