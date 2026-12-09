"""Bereich zum Festlegen und Löschen des Wochenziels (Oberfläche).

Die Ansicht zeigt das Ziel der angezeigten Woche und nimmt ein neues
Ziel in ganzen Stunden entgegen. Prüfen, Speichern und Löschen
übernimmt der WochenzielService (REQ-04.1, REQ-04.2, ADR-004); vor
dem Löschen fragt die Ansicht nach (E17).
"""
from datetime import date
from tkinter import Widget, ttk
from typing import Callable, Optional

from ..logik.wochenziele import MINUTEN_JE_STUNDE, WochenzielService
from . import dialoge
from .formatierung import ziel_text_erzeugen

# Abstand zwischen Bedienelementen in Pixeln
ABSTAND = 6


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
        self._rahmen = ttk.Labelframe(
            eltern, text="Wochenziel", padding=ABSTAND
        )
        self._rahmen.pack(fill="x", pady=(0, ABSTAND))
        ttk.Label(
            self._rahmen, text="Ziel in ganzen Stunden (1 bis 168):"
        ).grid(row=0, column=0, sticky="w", padx=(0, ABSTAND))
        self._ziel_eingabe = ttk.Entry(
            self._rahmen, name="ziel_eingabe", width=8
        )
        self._ziel_eingabe.grid(row=0, column=1, sticky="w")
        self._ziel_eingabe.bind("<Return>", self._speichern_klicken)
        ttk.Button(
            self._rahmen, name="ziel_speichern_knopf", text="Ziel speichern",
            command=self._speichern_klicken,
        ).grid(row=0, column=2, padx=(ABSTAND, 0))
        self._loeschen_knopf = ttk.Button(
            self._rahmen, name="ziel_loeschen_knopf", text="Ziel löschen",
            command=self._loeschen_klicken,
        )
        self._loeschen_knopf.grid(row=0, column=3, padx=(ABSTAND, 0))
        self._ziel_anzeige = ttk.Label(self._rahmen, name="ziel_anzeige")
        self._ziel_anzeige.grid(
            row=1, column=0, columnspan=4, sticky="w", pady=(ABSTAND, 0)
        )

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
