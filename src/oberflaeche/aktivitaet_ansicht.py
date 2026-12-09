"""Bereich zum Eintragen von Aktivitäten (Schicht Benutzeroberfläche).

Die Ansicht nimmt Datum, Dauer, Kategorie und Modul entgegen. Prüfen
und Speichern übernimmt der AktivitaetService (REQ-02, REQ-03,
ADR-004); lehnt er die Eingabe ab, zeigt die Ansicht seine Meldung
mit dialoge an.
"""
from datetime import date
from tkinter import StringVar, Widget, ttk
from typing import Callable, List, Optional

from ..datenobjekte import Modul
from ..logik.aktivitaeten import (
    KATEGORIE_LERNEN,
    KATEGORIEN,
    AktivitaetService,
)
from ..logik.module import ModulService
from . import dialoge
from .formatierung import datum_text_erzeugen

# Abstand zwischen Bedienelementen in Pixeln
ABSTAND = 6


class AktivitaetAnsicht:
    """Nimmt Aktivitäten entgegen und lässt sie speichern (REQ-02)."""

    def __init__(
        self,
        eltern: Widget,
        aktivitaet_service: AktivitaetService,
        modul_service: ModulService,
        heute_liefern: Callable[[], date],
    ) -> None:
        self._aktivitaet_service = aktivitaet_service
        self._modul_service = modul_service
        self._heute_liefern = heute_liefern
        self._module: List[Modul] = []
        self._rahmen = ttk.Frame(eltern, padding=2 * ABSTAND)
        self._rahmen.pack(fill="both", expand=True)
        self._rahmen.columnconfigure(0, weight=1)
        self._eingabe_aufbauen()
        self._status = ttk.Label(
            self._rahmen, name="aktivitaet_status", style="Erfolg.TLabel"
        )
        self._status.grid(row=1, column=0, sticky="w", pady=(ABSTAND, 0))
        ttk.Label(
            self._rahmen, style="Hinweis.TLabel",
            text="Module legst du im Bereich „Module“ an.",
        ).grid(row=2, column=0, sticky="w", pady=(ABSTAND, 0))
        self.module_aktualisieren()
        self._dauer_eingabe.focus_set()

    def module_aktualisieren(self) -> None:
        """Füllt die Modulauswahl mit allen Modulen (REQ-03, E22).

        Ein gewähltes Modul bleibt gewählt, auch wenn es inzwischen
        einen neuen Namen hat.
        """
        gewaehlte_id = self._gewaehlte_modul_id()
        self._module = self._modul_service.alle_laden()
        self._modul_auswahl.configure(
            values=[modul.name for modul in self._module]
        )
        self._modul_auswahl.set("")
        for modul in self._module:
            if modul.modul_id == gewaehlte_id:
                self._modul_auswahl.set(modul.name)

    def _eingabe_aufbauen(self) -> None:
        bereich = ttk.Labelframe(
            self._rahmen, text="Neue Aktivität", padding=ABSTAND
        )
        bereich.grid(row=0, column=0, sticky="ew")
        bereich.columnconfigure(1, weight=1)
        self._datum_eingabe = ttk.Entry(
            bereich, name="datum_eingabe", width=12
        )
        # Vorbelegt mit heute; die meisten Einträge betreffen den
        # aktuellen Tag (NFR-01).
        self._datum_eingabe.insert(
            0, datum_text_erzeugen(self._heute_liefern())
        )
        self._dauer_eingabe = ttk.Entry(
            bereich, name="dauer_eingabe", width=12
        )
        self._kategorie = StringVar(bereich, value=KATEGORIE_LERNEN)
        kategorie_auswahl = ttk.Combobox(
            bereich, name="kategorie_auswahl", values=KATEGORIEN,
            textvariable=self._kategorie, state="readonly", width=20,
        )
        self._modul_auswahl = ttk.Combobox(
            bereich, name="modul_auswahl", state="readonly", width=40
        )
        zeilen = (
            ("Datum (TT.MM.JJJJ):", self._datum_eingabe),
            ("Dauer in Minuten:", self._dauer_eingabe),
            ("Kategorie:", kategorie_auswahl),
            ("Modul (nur bei Lernen):", self._modul_auswahl),
        )
        for zeile, (text, eingabe) in enumerate(zeilen):
            ttk.Label(bereich, text=text).grid(
                row=zeile, column=0, sticky="w",
                padx=(0, ABSTAND), pady=ABSTAND // 2,
            )
            eingabe.grid(row=zeile, column=1, sticky="w", pady=ABSTAND // 2)
            eingabe.bind("<Return>", self._speichern_klicken)
        ttk.Button(
            bereich, name="speichern_knopf", text="Speichern",
            command=self._speichern_klicken,
        ).grid(row=len(zeilen), column=1, sticky="w", pady=(ABSTAND, 0))
        self._kategorie.trace_add("write", self._kategorie_geaendert)

    def _kategorie_geaendert(self, *_argumente: object) -> None:
        """Sperrt die Modulauswahl außer bei Lernen (AC-03.4, E4)."""
        if self._kategorie.get() == KATEGORIE_LERNEN:
            self._modul_auswahl.configure(state="readonly")
        else:
            self._modul_auswahl.set("")
            self._modul_auswahl.configure(state="disabled")

    def _speichern_klicken(self, _ereignis: object = None) -> None:
        """Lässt die Aktivität prüfen und speichern (UC-01).

        Bei einer ungültigen Eingabe zeigt sie die Meldung der
        Anwendungslogik; dann ist nichts gespeichert, und die
        Eingaben bleiben zum Korrigieren stehen.
        """
        kategorie = self._kategorie.get()
        modul_id = self._gewaehlte_modul_id()
        try:
            datum = self._aktivitaet_service.eintragen(
                self._datum_eingabe.get(),
                self._dauer_eingabe.get(),
                kategorie,
                modul_id,
                self._heute_liefern(),
            )
        except ValueError as fehler:
            self._status.configure(text="")
            dialoge.meldung_zeigen(str(fehler))
            return
        meldung = f"Gespeichert: {kategorie} am {datum_text_erzeugen(datum)}"
        if modul_id is not None:
            meldung += f", Modul „{self._modul_auswahl.get()}“"
        self._status.configure(text=meldung + ".")
        # Dauer leeren, damit derselbe Eintrag nicht versehentlich
        # ein zweites Mal gespeichert wird.
        self._dauer_eingabe.delete(0, "end")
        self._dauer_eingabe.focus_set()

    def _gewaehlte_modul_id(self) -> Optional[int]:
        """Liefert die ID des gewählten Moduls oder None."""
        index = self._modul_auswahl.current()
        if index < 0:
            return None
        return self._module[index].modul_id
