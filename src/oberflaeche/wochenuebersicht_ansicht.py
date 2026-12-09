"""Bereich mit Zielvergleich und Summen (Schicht Benutzeroberfläche).

Die Ansicht zeigt eine fertig berechnete Wochenuebersicht an: den
Zielvergleich, die Lernzeit je Modul und die Zeit je Kategorie
(REQ-04.3, REQ-05.2). Sie rechnet selbst nichts aus; Summen und
offene Zeit kommen aus dem WochenuebersichtService (ADR-004).
"""
from tkinter import Widget, ttk
from typing import Tuple

from ..datenobjekte import Wochenuebersicht
from .formatierung import stunden_text_erzeugen

# Abstand zwischen Bedienelementen in Pixeln
ABSTAND = 6

# Sichtbare Zeilen der beiden Summenlisten; die Kategorien sind
# genau vier (E3)
ZEILEN_MODULE = 6
ZEILEN_KATEGORIEN = 4

# Spaltenbreiten der Summenlisten in Pixeln
BREITE_NAME = 160
BREITE_MINUTEN = 80


class WochenuebersichtAnsicht:
    """Zeigt Zielvergleich und Summen einer Woche (REQ-04, REQ-05)."""

    def __init__(self, eltern: Widget) -> None:
        self._rahmen = ttk.Frame(eltern)
        self._rahmen.pack(fill="both", expand=True)
        self._rahmen.columnconfigure(0, weight=1)
        self._rahmen.columnconfigure(1, weight=1)
        self._rahmen.rowconfigure(1, weight=1)
        vergleich = ttk.Labelframe(
            self._rahmen, text="Zielvergleich", padding=ABSTAND
        )
        vergleich.grid(row=0, column=0, columnspan=2, sticky="ew")
        self._zielvergleich = ttk.Label(
            vergleich, name="zielvergleich", style="Zielvergleich.TLabel"
        )
        self._zielvergleich.pack(anchor="w")
        self._modul_summen = self._liste_aufbauen(
            "Lernzeit je Modul", "modul_summen", "Modul", ZEILEN_MODULE, 0
        )
        self._kategorie_summen = self._liste_aufbauen(
            "Zeit je Kategorie", "kategorie_summen", "Kategorie",
            ZEILEN_KATEGORIEN, 1,
        )

    def anzeigen(self, uebersicht: Wochenuebersicht) -> None:
        """Zeigt Zielvergleich und Summen der Woche (AC-05.1 bis 05.4).

        Summen stehen in Minuten wie in AC-05.1 und AC-07.1, der
        Zielvergleich in Stunden und Minuten wie in AC-04.3.

        Parameter:
            uebersicht: Von WochenuebersichtService.berechnen.
        """
        self._zielvergleich.configure(text=self._zielvergleich_text(uebersicht))
        self._zeilen_setzen(self._modul_summen, uebersicht.lernzeit_je_modul)
        self._zeilen_setzen(
            self._kategorie_summen, uebersicht.zeit_je_kategorie
        )

    def _liste_aufbauen(
        self, titel: str, name: str, spalte: str, zeilen: int, position: int
    ) -> ttk.Treeview:
        bereich = ttk.Labelframe(self._rahmen, text=titel, padding=ABSTAND)
        # Kleiner Abstand zwischen den beiden Listen
        bereich.grid(
            row=1, column=position, sticky="nsew", pady=(ABSTAND, 0),
            padx=(0, ABSTAND // 2) if position == 0 else (ABSTAND // 2, 0),
        )
        bereich.columnconfigure(0, weight=1)
        bereich.rowconfigure(0, weight=1)
        liste = ttk.Treeview(
            bereich, name=name, columns=("name", "minuten"),
            show="headings", height=zeilen, selectmode="none",
        )
        liste.heading("name", text=spalte, anchor="w")
        liste.heading("minuten", text="Minuten", anchor="e")
        liste.column("name", width=BREITE_NAME, anchor="w")
        liste.column(
            "minuten", width=BREITE_MINUTEN, anchor="e", stretch=False
        )
        liste.grid(row=0, column=0, sticky="nsew")
        return liste

    @staticmethod
    def _zeilen_setzen(
        liste: ttk.Treeview, paare: Tuple[Tuple[str, int], ...]
    ) -> None:
        """Ersetzt den Inhalt einer Summenliste durch (Name, Minuten)."""
        liste.delete(*liste.get_children())
        for name, minuten in paare:
            liste.insert("", "end", values=(name, str(minuten)))

    @staticmethod
    def _zielvergleich_text(uebersicht: Wochenuebersicht) -> str:
        """Text des Zielvergleichs (AC-04.3, -04.4, -04.6, E20)."""
        if uebersicht.ziel_minuten is None:
            return "Für diese Woche ist kein Wochenziel festgelegt."
        gelernt = stunden_text_erzeugen(uebersicht.lernzeit_minuten)
        ziel = stunden_text_erzeugen(uebersicht.ziel_minuten)
        offen = stunden_text_erzeugen(uebersicht.fehlende_minuten)
        vergleich = (
            f"{gelernt} Stunden von {ziel} Stunden, "
            f"noch offen {offen} Stunden."
        )
        if uebersicht.ziel_erreicht:
            return f"Ziel erreicht: gelernt {vergleich}"
        return f"Gelernt {vergleich}"
