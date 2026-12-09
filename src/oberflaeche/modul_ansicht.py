"""Bereich zum Anlegen und Umbenennen von Modulen (Benutzeroberfläche).

Die Ansicht zeigt die Module und nimmt Eingaben entgegen. Prüfen und
Speichern übernimmt der ModulService (REQ-01, ADR-004); lehnt er
eine Eingabe ab, zeigt die Ansicht seine Meldung mit dialoge an.
"""
from tkinter import Widget, ttk
from typing import Callable, Optional

from ..logik.module import ModulService
from . import dialoge

# Abstand zwischen Bedienelementen in Pixeln
ABSTAND = 6


class ModulAnsicht:
    """Zeigt Module an, legt sie an und benennt sie um (REQ-01)."""

    def __init__(
        self,
        eltern: Widget,
        modul_service: ModulService,
        bei_aenderung: Callable[[], None],
    ) -> None:
        self._modul_service = modul_service
        self._bei_aenderung = bei_aenderung
        self._rahmen = ttk.Frame(eltern, padding=2 * ABSTAND)
        self._rahmen.pack(fill="both", expand=True)
        self._rahmen.columnconfigure(0, weight=1)
        self._rahmen.rowconfigure(1, weight=1)
        self._anlegen_bereich_aufbauen()
        self._liste_aufbauen()
        self._umbenennen_bereich_aufbauen()
        self._status = ttk.Label(
            self._rahmen, name="modul_status", style="Erfolg.TLabel"
        )
        self._status.grid(row=3, column=0, sticky="w", pady=(ABSTAND, 0))
        self.aktualisieren()

    def aktualisieren(self) -> None:
        """Zeigt alle Module in der Reihenfolge des Anlegens (E22).

        Ein ausgewähltes Modul bleibt ausgewählt, auch wenn es
        inzwischen einen neuen Namen hat.
        """
        auswahl = self._ausgewaehlte_modul_id()
        self._liste.delete(*self._liste.get_children())
        for modul in self._modul_service.alle_laden():
            # Die Modul-ID dient als Zeilenkennung der Liste.
            self._liste.insert(
                "", "end", iid=str(modul.modul_id), values=(modul.name,)
            )
        # Module werden nicht gelöscht (E7); die Zeile des ausgewählten
        # Moduls gibt es deshalb nach dem Neuladen wieder.
        if auswahl is not None:
            self._liste.selection_set(str(auswahl))

    def _anlegen_bereich_aufbauen(self) -> None:
        bereich = ttk.Labelframe(
            self._rahmen, text="Neues Modul anlegen", padding=ABSTAND
        )
        bereich.grid(row=0, column=0, sticky="ew")
        bereich.columnconfigure(1, weight=1)
        ttk.Label(bereich, text="Modulname:").grid(
            row=0, column=0, sticky="w", padx=(0, ABSTAND)
        )
        self._name_eingabe = ttk.Entry(bereich, name="name_eingabe")
        self._name_eingabe.grid(row=0, column=1, sticky="ew")
        self._name_eingabe.bind("<Return>", self._anlegen_klicken)
        ttk.Button(
            bereich, name="anlegen_knopf", text="Anlegen",
            command=self._anlegen_klicken,
        ).grid(row=0, column=2, padx=(ABSTAND, 0))

    def _liste_aufbauen(self) -> None:
        bereich = ttk.Labelframe(
            self._rahmen, text="Vorhandene Module", padding=ABSTAND
        )
        bereich.grid(row=1, column=0, sticky="nsew", pady=ABSTAND)
        bereich.columnconfigure(0, weight=1)
        bereich.rowconfigure(0, weight=1)
        self._liste = ttk.Treeview(
            bereich, name="modul_liste", columns=("name",),
            show="headings", selectmode="browse", height=6,
        )
        self._liste.heading("name", text="Modulname", anchor="w")
        self._liste.grid(row=0, column=0, sticky="nsew")
        self._liste.bind("<<TreeviewSelect>>", self._auswahl_uebernehmen)
        leiste = ttk.Scrollbar(
            bereich, orient="vertical", command=self._liste.yview
        )
        leiste.grid(row=0, column=1, sticky="ns")
        self._liste.configure(yscrollcommand=leiste.set)

    def _umbenennen_bereich_aufbauen(self) -> None:
        bereich = ttk.Labelframe(
            self._rahmen, text="Ausgewähltes Modul umbenennen",
            padding=ABSTAND,
        )
        bereich.grid(row=2, column=0, sticky="ew")
        bereich.columnconfigure(1, weight=1)
        ttk.Label(bereich, text="Neuer Name:").grid(
            row=0, column=0, sticky="w", padx=(0, ABSTAND)
        )
        self._neuer_name_eingabe = ttk.Entry(
            bereich, name="neuer_name_eingabe"
        )
        self._neuer_name_eingabe.grid(row=0, column=1, sticky="ew")
        self._neuer_name_eingabe.bind(
            "<Return>", self._umbenennen_klicken
        )
        ttk.Button(
            bereich, name="umbenennen_knopf", text="Umbenennen",
            command=self._umbenennen_klicken,
        ).grid(row=0, column=2, padx=(ABSTAND, 0))

    def _anlegen_klicken(self, _ereignis: object = None) -> None:
        """Legt ein Modul mit dem eingegebenen Namen an (AC-01.1)."""
        try:
            self._modul_service.anlegen(self._name_eingabe.get())
        except ValueError as fehler:
            self._fehler_zeigen(str(fehler))
            return
        self._name_eingabe.delete(0, "end")
        self.aktualisieren()
        # Das neue Modul steht nach E22 am Ende der Liste; so zeigt
        # die Meldung den Namen, wie die Logik ihn gespeichert hat.
        neue_zeile = self._liste.get_children()[-1]
        self._liste.see(neue_zeile)
        self._status.configure(
            text=f"Modul „{self._liste.set(neue_zeile, 'name')}“ "
                 "angelegt."
        )
        self._bei_aenderung()

    def _umbenennen_klicken(self, _ereignis: object = None) -> None:
        """Benennt das ausgewählte Modul um (AC-01.4, AC-01.5)."""
        modul_id = self._ausgewaehlte_modul_id()
        if modul_id is None:
            # Ohne Auswahl gibt es keine Modul-ID für den Service.
            self._fehler_zeigen(
                "Bitte wähle zuerst in der Liste das Modul aus, das "
                "du umbenennen möchtest."
            )
            return
        try:
            self._modul_service.umbenennen(
                modul_id, self._neuer_name_eingabe.get()
            )
        except ValueError as fehler:
            self._fehler_zeigen(str(fehler))
            return
        self.aktualisieren()
        self._status.configure(
            text="Modul umbenannt in "
                 f"„{self._liste.set(str(modul_id), 'name')}“."
        )
        self._bei_aenderung()

    def _auswahl_uebernehmen(self, _ereignis: object = None) -> None:
        """Schreibt den Namen des ausgewählten Moduls ins Feld."""
        # selectmode="browse": höchstens eine Zeile ist ausgewählt.
        for zeile in self._liste.selection():
            self._neuer_name_eingabe.delete(0, "end")
            self._neuer_name_eingabe.insert(
                0, self._liste.set(zeile, "name")
            )

    def _ausgewaehlte_modul_id(self) -> Optional[int]:
        auswahl = self._liste.selection()
        if not auswahl:
            return None
        return int(auswahl[0])

    def _fehler_zeigen(self, text: str) -> None:
        """Löscht die Erfolgsmeldung und zeigt die Fehlermeldung."""
        self._status.configure(text="")
        dialoge.meldung_zeigen(text)
