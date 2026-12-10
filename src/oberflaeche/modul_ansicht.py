"""Bereich zum Anlegen und Umbenennen von Modulen (Benutzeroberfläche).

Die Ansicht zeigt die Module und nimmt Eingaben entgegen. Prüfen und
Speichern übernimmt der ModulService (REQ-01, ADR-004); lehnt er
eine Eingabe ab, zeigt die Ansicht seine Meldung mit dialoge an.
Seit #74 mit Karten und Tabelle aus bausteine.
"""
from tkinter import Widget, ttk
from typing import Callable, Optional

from ..logik.module import ModulService
from . import dialoge
from .bausteine import Tabelle, karte_erzeugen, kopf_ergaenzen
from .gestaltung import ABSTAND, ABSTAND_KARTEN, ABSTAND_KLEIN

# Sichtbare Zeilen der Liste, wenn genug Platz ist
ZEILEN_MODULE = 6
# Spalte der Liste: Tk-Name, Überschrift, Breite, Ausrichtung
SPALTEN = (("name", "Modulname", 200, "w"),)
LEER_TEXT = "Noch keine Module angelegt."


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
        self._rahmen = ttk.Frame(eltern)
        self._rahmen.pack(fill="both", expand=True)
        self._anlegen_bereich_aufbauen()
        self._status = ttk.Label(
            self._rahmen, name="modul_status", style="Erfolg.TLabel"
        )
        self._status.pack(anchor="w", pady=ABSTAND)
        # Umbenennen vor der Liste packen: bei kleinem Fenster wird die
        # Liste kleiner, die Eingaben bleiben sichtbar.
        self._umbenennen_bereich_aufbauen()
        self._liste_aufbauen()
        self.aktualisieren()

    def aktualisieren(self) -> None:
        """Zeigt alle Module in der Reihenfolge des Anlegens (E22).

        Ein ausgewähltes Modul bleibt ausgewählt, auch wenn es
        inzwischen einen neuen Namen hat.
        """
        auswahl = self._ausgewaehlte_modul_id()
        module = self._modul_service.alle_laden()
        # Die Modul-ID dient als Zeilenkennung der Liste.
        self._tabelle.zeilen_setzen(
            [(str(modul.modul_id), (modul.name,)) for modul in module]
        )
        self._anzahl.configure(text=anzahl_text_erzeugen(len(module)))
        # Module werden nicht gelöscht (E7); die Zeile des ausgewählten
        # Moduls gibt es deshalb nach dem Neuladen wieder.
        if auswahl is not None:
            self._liste.selection_set(str(auswahl))

    def _anlegen_bereich_aufbauen(self) -> None:
        karte, bereich = karte_erzeugen(self._rahmen, "Neues Modul anlegen")
        karte.pack(fill="x")
        self._name_eingabe = self._eingabezeile_aufbauen(
            bereich, "Modulname", "name_eingabe", "anlegen_knopf",
            "Anlegen", self._anlegen_klicken,
        )

    def _liste_aufbauen(self) -> None:
        karte, bereich = karte_erzeugen(self._rahmen, "Vorhandene Module")
        karte.pack(fill="both", expand=True)
        # Die Anzahl steht rechts in der Titelzeile (TC-I-OBF-79)
        self._anzahl = ttk.Label(
            karte, name="modul_anzahl", style="KarteHinweis.TLabel"
        )
        kopf_ergaenzen(karte, self._anzahl)
        self._tabelle = Tabelle(
            bereich, "modul_liste", SPALTEN, ZEILEN_MODULE, LEER_TEXT,
            namensspalte="name",
        )
        self._liste = self._tabelle.liste()
        self._liste.bind(
            "<<TreeviewSelect>>", self._auswahl_uebernehmen, add="+"
        )

    def _umbenennen_bereich_aufbauen(self) -> None:
        karte, bereich = karte_erzeugen(
            self._rahmen, "Ausgewähltes Modul umbenennen"
        )
        karte.pack(side="bottom", fill="x", pady=(ABSTAND_KARTEN, 0))
        self._neuer_name_eingabe = self._eingabezeile_aufbauen(
            bereich, "Neuer Name", "neuer_name_eingabe",
            "umbenennen_knopf", "Umbenennen", self._umbenennen_klicken,
        )

    @staticmethod
    def _eingabezeile_aufbauen(
        bereich: ttk.Frame,
        beschriftung: str,
        eingabe_name: str,
        knopf_name: str,
        knopf_text: str,
        befehl: Callable[..., None],
    ) -> ttk.Entry:
        """Beschriftung über einem Feld mit Knopf daneben (DRY)."""
        bereich.columnconfigure(0, weight=1)
        ttk.Label(bereich, text=beschriftung, style="Feld.TLabel").grid(
            row=0, column=0, sticky="w", pady=(0, ABSTAND_KLEIN)
        )
        eingabe = ttk.Entry(bereich, name=eingabe_name)
        eingabe.grid(row=1, column=0, sticky="ew")
        eingabe.bind("<Return>", befehl)
        ttk.Button(
            bereich, name=knopf_name, text=knopf_text,
            style="Primaer.TButton", command=befehl,
        ).grid(row=1, column=1, padx=(ABSTAND, 0))
        return eingabe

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


def anzahl_text_erzeugen(anzahl: int) -> str:
    """Text für die Anzahl der Module, z. B. "1 Modul" (#74)."""
    if anzahl == 0:
        return "Noch keine Module"
    if anzahl == 1:
        return "1 Modul"
    return f"{anzahl} Module"
