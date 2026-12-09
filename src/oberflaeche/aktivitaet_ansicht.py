"""Bereich zum Eintragen und Löschen von Aktivitäten (Oberfläche).

Die Ansicht nimmt Datum, Dauer, Kategorie und Modul entgegen und zeigt
die Einträge der angezeigten Woche. Prüfen, Speichern und Löschen
übernimmt der AktivitaetService (REQ-02, REQ-03, REQ-07, ADR-004);
lehnt er eine Eingabe ab, zeigt die Ansicht seine Meldung mit dialoge
an. Nach jeder Änderung lässt sie das Hauptfenster die Woche neu
anzeigen (woche_anzeigen, E23).
"""
from datetime import date
from tkinter import StringVar, Widget, ttk
from typing import Callable, Dict, List, Optional, Tuple

from ..datenobjekte import Aktivitaet, Modul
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

# Sichtbare Zeilen der Liste der Einträge
ZEILEN_EINTRAEGE = 6

# Spalten der Liste: Tk-Name, Überschrift, Breite in Pixeln (E21)
SPALTEN = (
    ("datum", "Datum", 90),
    ("dauer", "Dauer (Minuten)", 110),
    ("kategorie", "Kategorie", 100),
    ("modul", "Modul", 200),
)


class AktivitaetAnsicht:
    """Trägt Aktivitäten ein, listet und löscht sie (REQ-02, -07)."""

    def __init__(
        self,
        eltern: Widget,
        aktivitaet_service: AktivitaetService,
        modul_service: ModulService,
        heute_liefern: Callable[[], date],
        woche_anzeigen: Callable[[date], None],
    ) -> None:
        self._aktivitaet_service = aktivitaet_service
        self._modul_service = modul_service
        self._heute_liefern = heute_liefern
        self._woche_anzeigen = woche_anzeigen
        self._module: List[Modul] = []
        # Angezeigte Einträge, Schlüssel ist die Zeile der Liste
        # (Text der aktivitaet_id)
        self._eintraege: Dict[str, Aktivitaet] = {}
        self._rahmen = ttk.Frame(eltern, padding=2 * ABSTAND)
        self._rahmen.pack(fill="both", expand=True)
        self._rahmen.columnconfigure(0, weight=1)
        self._rahmen.rowconfigure(2, weight=1)
        self._eingabe_aufbauen()
        self._status = ttk.Label(
            self._rahmen, name="aktivitaet_status", style="Erfolg.TLabel"
        )
        self._status.grid(row=1, column=0, sticky="w", pady=(ABSTAND, 0))
        self._liste_aufbauen()
        ttk.Label(
            self._rahmen, style="Hinweis.TLabel",
            text="Module legst du im Bereich „Module“ an.",
        ).grid(row=3, column=0, sticky="w", pady=(ABSTAND, 0))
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

    def eintraege_anzeigen(self, eintraege: Tuple[Aktivitaet, ...]) -> None:
        """Zeigt die Einträge der angezeigten Woche (AC-02.1, E21).

        Die Reihenfolge kommt sortiert aus der Anwendungslogik.

        Parameter:
            eintraege: Einträge aus der Wochenuebersicht.
        """
        self._liste.delete(*self._liste.get_children())
        self._eintraege = {}
        for eintrag in eintraege:
            zeile = str(eintrag.aktivitaet_id)
            self._eintraege[zeile] = eintrag
            self._liste.insert(
                "", "end", iid=zeile,
                values=(
                    datum_text_erzeugen(eintrag.datum),
                    str(eintrag.dauer_minuten),
                    eintrag.kategorie,
                    eintrag.modulname or "",
                ),
            )

    def _eingabe_aufbauen(self) -> None:
        bereich = ttk.Labelframe(
            self._rahmen, text="Neue Aktivität", padding=ABSTAND
        )
        bereich.grid(row=0, column=0, sticky="ew")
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
            textvariable=self._kategorie, state="readonly", width=12,
        )
        self._modul_auswahl = ttk.Combobox(
            bereich, name="modul_auswahl", state="readonly", width=30
        )
        # Zwei Felder je Zeile, damit unter der Eingabe Platz für die
        # Liste der Einträge bleibt
        felder = (
            ("Datum (TT.MM.JJJJ):", self._datum_eingabe, 0, 0),
            ("Dauer in Minuten:", self._dauer_eingabe, 0, 2),
            ("Kategorie:", kategorie_auswahl, 1, 0),
            ("Modul (nur bei Lernen):", self._modul_auswahl, 1, 2),
        )
        for text, eingabe, zeile, spalte in felder:
            ttk.Label(bereich, text=text).grid(
                row=zeile, column=spalte, sticky="w",
                padx=(ABSTAND * 2 if spalte else 0, ABSTAND),
                pady=ABSTAND // 2,
            )
            eingabe.grid(
                row=zeile, column=spalte + 1, sticky="w", pady=ABSTAND // 2
            )
            eingabe.bind("<Return>", self._speichern_klicken)
        ttk.Button(
            bereich, name="speichern_knopf", text="Speichern",
            command=self._speichern_klicken,
        ).grid(row=2, column=1, sticky="w", pady=(ABSTAND, 0))
        self._kategorie.trace_add("write", self._kategorie_geaendert)

    def _liste_aufbauen(self) -> None:
        bereich = ttk.Labelframe(
            self._rahmen, text="Einträge der angezeigten Woche",
            padding=ABSTAND,
        )
        bereich.grid(row=2, column=0, sticky="nsew", pady=(ABSTAND, 0))
        bereich.columnconfigure(0, weight=1)
        bereich.rowconfigure(0, weight=1)
        self._liste = ttk.Treeview(
            bereich, name="eintrag_liste",
            columns=[name for name, _, _ in SPALTEN], show="headings",
            selectmode="browse", height=ZEILEN_EINTRAEGE,
        )
        for name, ueberschrift, breite in SPALTEN:
            self._liste.heading(name, text=ueberschrift, anchor="w")
            self._liste.column(name, width=breite, anchor="w")
        self._liste.grid(row=0, column=0, sticky="nsew")
        leiste = ttk.Scrollbar(
            bereich, orient="vertical", command=self._liste.yview
        )
        leiste.grid(row=0, column=1, sticky="ns")
        self._liste.configure(yscrollcommand=leiste.set)
        ttk.Button(
            bereich, name="loeschen_knopf",
            text="Ausgewählten Eintrag löschen",
            command=self._loeschen_klicken,
        ).grid(row=1, column=0, sticky="w", pady=(ABSTAND, 0))

    def _kategorie_geaendert(self, *_argumente: object) -> None:
        """Sperrt die Modulauswahl außer bei Lernen (AC-03.4, E4)."""
        if self._kategorie.get() == KATEGORIE_LERNEN:
            self._modul_auswahl.configure(state="readonly")
        else:
            self._modul_auswahl.set("")
            self._modul_auswahl.configure(state="disabled")

    def _speichern_klicken(self, _ereignis: object = None) -> None:
        """Lässt die Aktivität prüfen und speichern (UC-01).

        Danach zeigt das Hauptfenster die Woche des Eintrags (L-2,
        E23, AC-02.12). Bei einer ungültigen Eingabe zeigt sie die
        Meldung der Anwendungslogik; dann ist nichts gespeichert, die
        angezeigte Woche bleibt, und die Eingaben bleiben zum
        Korrigieren stehen.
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
        self._woche_anzeigen(datum)

    def _loeschen_klicken(self) -> None:
        """Löscht den ausgewählten Eintrag nach Bestätigung (UC-08).

        Ohne Auswahl erscheint ein Hinweis. Bricht die Lernende die
        Abfrage ab, ändert sich nichts (AC-07.2). Danach zeigt das
        Hauptfenster die Woche des Eintrags neu: Liste, Summen und
        Zielvergleich sind aktuell (AC-07.1).
        """
        auswahl = self._liste.selection()
        if not auswahl:
            # Keine fachliche Prüfung: Ohne Auswahl gibt es keine
            # aktivitaet_id für AktivitaetService.loeschen.
            dialoge.meldung_zeigen(
                "Bitte wähle zuerst in der Liste den Eintrag aus, "
                "den du löschen möchtest."
            )
            return
        eintrag = self._eintraege[auswahl[0]]
        if not dialoge.loeschen_bestaetigen(self._loeschfrage(eintrag)):
            return
        try:
            self._aktivitaet_service.loeschen(eintrag.aktivitaet_id)
        except ValueError as fehler:
            # Der Eintrag ist nicht mehr gespeichert; die Liste wird
            # unten trotzdem neu angezeigt.
            self._status.configure(text="")
            dialoge.meldung_zeigen(str(fehler))
        else:
            self._status.configure(
                text=f"Gelöscht: {eintrag.kategorie} am "
                f"{datum_text_erzeugen(eintrag.datum)}."
            )
        self._woche_anzeigen(eintrag.datum)

    @staticmethod
    def _loeschfrage(eintrag: Aktivitaet) -> str:
        """Frage vor dem Löschen, die den Eintrag genau nennt."""
        teile = [datum_text_erzeugen(eintrag.datum), eintrag.kategorie]
        if eintrag.modulname is not None:
            teile.append(eintrag.modulname)
        teile.append(f"{eintrag.dauer_minuten} Minuten")
        return (
            "Soll dieser Eintrag wirklich gelöscht werden?\n\n"
            + " · ".join(teile)
        )

    def _gewaehlte_modul_id(self) -> Optional[int]:
        """Liefert die ID des gewählten Moduls oder None."""
        index = self._modul_auswahl.current()
        if index < 0:
            return None
        return self._module[index].modul_id
