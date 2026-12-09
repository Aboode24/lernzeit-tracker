"""Hauptfenster der Anwendung (Schicht Benutzeroberfläche).

Das Hauptfenster erzeugt und besitzt die vier Ansichten (Komposition,
ADR-004), merkt sich die angezeigte Woche und verbindet die Ansichten:
Nach jeder Änderung lässt es die Wochenübersicht neu berechnen und
gibt sie an alle Ansichten weiter (woche_anzeigen). Die Services
erhält es von main und gibt sie an die Ansichten weiter.
"""
from datetime import date
from tkinter import Tk, font, ttk
from typing import Callable

from ..logik.aktivitaeten import AktivitaetService
from ..logik.kalenderwoche import woche_wechseln, wochenbeginn_bestimmen
from ..logik.module import ModulService
from ..logik.wochenauswertung import WochenuebersichtService
from ..logik.wochenziele import WochenzielService
from .aktivitaet_ansicht import AktivitaetAnsicht
from .dialoge import FENSTERTITEL
from .formatierung import woche_text_erzeugen
from .modul_ansicht import ModulAnsicht
from .wochenuebersicht_ansicht import WochenuebersichtAnsicht
from .wochenziel_ansicht import WochenzielAnsicht

# Fenstergröße in Pixeln: Start und kleinste Größe, bei der alle
# Bedienelemente vollständig sichtbar bleiben
STARTGROESSE = "820x620"
MINDESTBREITE = 720
MINDESTHOEHE = 560

# Farben: dunkles Blau für die Kopfzeile, Grün für Erfolgsmeldungen,
# Grau für Hinweise
FARBE_KOPF = "#1f4e79"
FARBE_KOPF_TEXT = "#ffffff"
FARBE_KOPF_UNTERTITEL = "#d6e4f0"
FARBE_ERFOLG = "#1e7b34"
FARBE_HINWEIS = "#555555"

# Schriftgrößen in Punkt und Innenabstände in Pixeln
SCHRIFT_TITEL = 16
SCHRIFT_WOCHE = 12
SCHRIFT_UEBERSCHRIFT = 10
SCHRIFT_SPALTENKOPF = 9
RAND_KOPF = 12
RAND_BEREICHE = 6
RAND_REITER = (12, 4)

# Wochenwechsel: eine Woche zurück oder vor (UC-03)
VORHERIGE_WOCHE = -1
NAECHSTE_WOCHE = 1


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
        self._stile_einrichten()
        self._kopf_aufbauen()
        self._wochenleiste_aufbauen()
        bereiche = ttk.Notebook(
            wurzel, name="bereiche", padding=RAND_BEREICHE
        )
        bereiche.pack(fill="both", expand=True)
        aktivitaet_seite = ttk.Frame(bereiche)
        uebersicht_seite = ttk.Frame(bereiche, padding=2 * RAND_BEREICHE)
        modul_seite = ttk.Frame(bereiche)
        # underline: Alt+A, Alt+W und Alt+M wechseln den Bereich;
        # Strg+Tab wechselt ebenfalls (enable_traversal).
        bereiche.add(
            aktivitaet_seite, text="Aktivität eintragen", underline=0
        )
        bereiche.add(uebersicht_seite, text="Wochenübersicht", underline=0)
        bereiche.add(modul_seite, text="Module", underline=0)
        bereiche.enable_traversal()
        self._aktivitaet_ansicht = AktivitaetAnsicht(
            aktivitaet_seite, aktivitaet_service, modul_service,
            heute_liefern, self.woche_anzeigen,
        )
        self._wochenziel_ansicht = WochenzielAnsicht(
            uebersicht_seite, wochenziel_service, self.woche_anzeigen
        )
        self._uebersicht_ansicht = WochenuebersichtAnsicht(uebersicht_seite)
        self._modul_ansicht = ModulAnsicht(
            modul_seite, modul_service, self.module_geaendert
        )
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
            "Woche.TLabel", foreground=FARBE_KOPF,
            font=(familie, SCHRIFT_WOCHE, "bold"),
        )
        stil.configure(
            "Zielvergleich.TLabel",
            font=(familie, SCHRIFT_UEBERSCHRIFT, "bold"),
        )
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

    def _wochenleiste_aufbauen(self) -> None:
        """Leiste mit angezeigter Woche und Wochenwechsel (UC-03)."""
        leiste = ttk.Frame(self._wurzel, padding=(RAND_KOPF, RAND_BEREICHE))
        leiste.pack(fill="x")
        leiste.columnconfigure(1, weight=1)
        ttk.Button(
            leiste, name="woche_zurueck_knopf", text="◀ Vorherige Woche",
            command=lambda: self._woche_wechseln_klicken(VORHERIGE_WOCHE),
        ).grid(row=0, column=0)
        self._woche_anzeige = ttk.Label(
            leiste, name="woche_anzeige", style="Woche.TLabel",
            anchor="center",
        )
        self._woche_anzeige.grid(row=0, column=1, sticky="ew")
        ttk.Button(
            leiste, name="woche_vor_knopf", text="Nächste Woche ▶",
            command=lambda: self._woche_wechseln_klicken(NAECHSTE_WOCHE),
        ).grid(row=0, column=2)
