"""Bereich zum Festlegen und Löschen des Wochenziels (Oberfläche).

Die Ansicht zeigt das Ziel der angezeigten Woche und nimmt ein neues
Ziel in ganzen Stunden entgegen. Prüfen, Speichern und Löschen
übernimmt der WochenzielService (REQ-04.1, REQ-04.2, ADR-004); vor
dem Löschen fragt die Ansicht nach (E17). Seit #74 eine Zeile in der
Karte „Fortschritt zum Wochenziel“ der Wochenübersicht.
"""
from datetime import date
from tkinter import Widget, ttk
from typing import Callable, Optional

from ..logik.wochenziele import MINUTEN_JE_STUNDE, WochenzielService
from . import dialoge
from .bausteine import umbrechen
from .formatierung import ziel_text_erzeugen
from .gestaltung import ABSTAND, ABSTAND_KARTEN, ABSTAND_KLEIN

# Breite des Zielfelds in Zeichen; 168 hat drei Stellen
ZIEL_ZEICHEN = 8


class WochenzielAnsicht:
    """Legt das Wochenziel der angezeigten Woche fest (REQ-04)."""

    def __init__(
        self,
        eltern: Widget,
        wochenziel_service: WochenzielService,
        woche_anzeigen: Callable[[date], None],
    ) -> None:
        self._wochenziel_service = wochenziel_service
        self._woche_anzeigen = woche_anzeigen
        # Montag der angezeigten Woche; gesetzt mit anzeigen()
        self._montag: Optional[date] = None
        # Oben Beschriftung und gespeichertes Ziel nebeneinander, darunter
        # Feld und Knöpfe. Jede Zeile hat die ganze Breite; so passt
        # alles auch in die Mindestgröße (#74, TC-I-OBF-79).
        oben = ttk.Frame(eltern, style="Inhalt.TFrame")
        oben.pack(fill="x", pady=(0, ABSTAND_KLEIN))
        ttk.Label(
            oben, text="Ziel in ganzen Stunden (1 bis 168)",
            style="Feld.TLabel",
        ).pack(side="left", anchor="n")
        self._ziel_anzeige = ttk.Label(
            oben, name="ziel_anzeige", style="KarteHinweis.TLabel",
            anchor="e", justify="right",
        )
        self._ziel_anzeige.pack(
            side="left", fill="x", expand=True, padx=(ABSTAND_KARTEN, 0)
        )
        umbrechen(self._ziel_anzeige)
        unten = ttk.Frame(eltern, style="Inhalt.TFrame")
        unten.pack(fill="x")
        self._ziel_eingabe = ttk.Entry(
            unten, name="ziel_eingabe", width=ZIEL_ZEICHEN
        )
        self._ziel_eingabe.pack(side="left")
        self._ziel_eingabe.bind("<Return>", self._speichern_klicken)
        ttk.Button(
            unten, name="ziel_speichern_knopf", text="Ziel speichern",
            style="Primaer.TButton", command=self._speichern_klicken,
        ).pack(side="left", padx=(ABSTAND, 0))
        self._loeschen_knopf = ttk.Button(
            unten, name="ziel_loeschen_knopf", text="Ziel löschen",
            style="Gefahr.TButton", command=self._loeschen_klicken,
        )
        self._loeschen_knopf.pack(side="left", padx=(ABSTAND, 0))

    def anzeigen(self, montag: date, ziel_minuten: Optional[int]) -> None:
        """Zeigt das Ziel der angezeigten Woche (E9, AC-04.6).

        Ohne Ziel ist das Feld leer und Löschen nicht möglich.

        Parameter:
            montag: Montag der angezeigten Woche.
            ziel_minuten: Gespeichertes Ziel in Minuten oder None.
        """
        self._montag = montag
        self._ziel_eingabe.delete(0, "end")
        if ziel_minuten is None:
            self._ziel_anzeige.configure(
                text="Noch kein Wochenziel festgelegt."
            )
            self._loeschen_knopf.configure(state="disabled")
            return
        # Gespeichert wird in Minuten, eingegeben in ganzen Stunden;
        # der Service speichert nur Vielfache von 60 (E15).
        stunden = ziel_minuten // MINUTEN_JE_STUNDE
        self._ziel_eingabe.insert(0, str(stunden))
        self._ziel_anzeige.configure(
            text=f"Wochenziel dieser Woche: {ziel_text_erzeugen(stunden)}"
        )
        self._loeschen_knopf.configure(state="normal")

    def _speichern_klicken(self, _ereignis: object = None) -> None:
        """Lässt das Ziel prüfen und speichern (UC-06, E15, E16).

        Bei einer ungültigen Eingabe zeigt sie die Meldung der
        Anwendungslogik; das bisherige Ziel bleibt (AC-04.2).
        """
        try:
            self._wochenziel_service.festlegen(
                self._montag, self._ziel_eingabe.get()
            )
        except ValueError as fehler:
            dialoge.meldung_zeigen(str(fehler))
            return
        self._woche_anzeigen(self._montag)

    def _loeschen_klicken(self) -> None:
        """Löscht das Ziel nach bestätigter Abfrage (UC-07, E17)."""
        if not dialoge.loeschen_bestaetigen(
            "Soll das Wochenziel dieser Woche wirklich gelöscht werden?\n\n"
            "Die Einträge der Woche bleiben erhalten."
        ):
            return
        # Kein ValueError möglich: _montag kommt immer aus anzeigen()
        # und ist ein Montag (Hauptfenster.woche_anzeigen).
        self._wochenziel_service.loeschen(self._montag)
        self._woche_anzeigen(self._montag)
