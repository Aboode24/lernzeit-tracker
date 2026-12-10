"""Gemeinsame Hilfen für die Oberflächentests (TC-I-OBF).

Die Tests bedienen die Ansichten wie die Lernende: Sie schreiben in
Eingabefelder, wählen Einträge aus und lösen Schaltflächen mit
invoke() aus. Die Widgets finden sie über ihren Tk-Namen, nicht über
interne Attribute der Ansichten (Information Hiding).
"""
import tkinter
import unittest
from datetime import date
from unittest import mock

from src.logik.aktivitaeten import AktivitaetService
from src.logik.module import ModulService
from src.logik.wochenauswertung import WochenuebersichtService
from src.logik.wochenziele import WochenzielService
from src.oberflaeche.hauptfenster import Hauptfenster
from src.speicherung.aktivitaet_repository import AktivitaetRepository
from src.speicherung.datenbank import tabellen_anlegen, verbindung_oeffnen
from src.speicherung.modul_repository import ModulRepository
from src.speicherung.wochenziel_repository import WochenzielRepository

# Festes Datum statt date.today() (S-3); entspricht „heute“ in
# AC-02.5 und AC-02.9.
HEUTE = date(2026, 11, 13)

# Abfrage des gespeicherten Zustands, nur für die Prüfung in Tests
# (Coding-Standard, Abschnitt 9)
ZEILEN_SQL = (
    "SELECT datum, dauer_minuten, kategorie, modul_id "
    "FROM aktivitaet ORDER BY aktivitaet_id"
)


def wurzel_erzeugen(testfall):
    """Erzeugt ein unsichtbares Tk-Hauptfenster für einen Test.

    Kann Tk kein Fenster öffnen (z. B. ohne Bildschirm), wird der
    Test übersprungen und nicht als Fehlschlag gezählt; der Grund
    steht dann in der Ausgabe des Testlaufs.
    """
    try:
        wurzel = tkinter.Tk()
    except tkinter.TclError as fehler:
        raise unittest.SkipTest(f"Tk nicht verfügbar: {fehler}")
    wurzel.withdraw()
    testfall.addCleanup(_schliessen, wurzel)
    return wurzel


def fenster_darstellen(wurzel, groesse="720x560"):
    """Stellt das Fenster durchsichtig, aber wirklich dargestellt dar.

    Seit #74: Scrollleisten, Fokus (Strg+Tab) und Positionen der
    Bedienelemente berechnet Tk erst für ein dargestelltes Fenster.
    Mit Deckkraft 0 erscheint dabei nichts auf dem Bildschirm.
    """
    wurzel.attributes("-alpha", 0.0)
    wurzel.geometry(groesse)
    wurzel.deiconify()
    wurzel.update()


def _schliessen(wurzel):
    # Zuerst die wartenden Leerlauf-Aufgaben von Tk ausführen (z. B.
    # ttk::ThemeChanged nach einer Stiländerung). Sonst laufen sie
    # erst im nächsten Test und melden „application has been
    # destroyed“.
    wurzel.update_idletasks()
    wurzel.destroy()


def dienste_aufbauen(testfall, dateipfad=":memory:"):
    """Baut die Datenbank und alle vier Services auf.

    Ohne dateipfad liegt die Datenbank im Arbeitsspeicher. Seit #26
    gibt es auch WochenzielService und WochenuebersichtService.
    """
    testfall.verbindung = verbindung_oeffnen(dateipfad)
    testfall.addCleanup(testfall.verbindung.close)
    tabellen_anlegen(testfall.verbindung)
    modul_repository = ModulRepository(testfall.verbindung)
    aktivitaet_repository = AktivitaetRepository(testfall.verbindung)
    wochenziel_repository = WochenzielRepository(testfall.verbindung)
    testfall.modul_service = ModulService(modul_repository)
    testfall.aktivitaet_service = AktivitaetService(
        aktivitaet_repository, modul_repository
    )
    testfall.wochenziel_service = WochenzielService(wochenziel_repository)
    testfall.wochenuebersicht_service = WochenuebersichtService(
        aktivitaet_repository, wochenziel_repository
    )


def meldung_abfangen(testfall):
    """Ersetzt dialoge.meldung_zeigen für die Dauer des Tests.

    So öffnet sich kein Meldungsfenster, und der Test kann prüfen,
    welcher Text angezeigt worden wäre.
    """
    patcher = mock.patch("src.oberflaeche.dialoge.meldung_zeigen")
    meldung = patcher.start()
    testfall.addCleanup(patcher.stop)
    return meldung


def bestaetigung_abfangen(testfall, antwort):
    """Ersetzt dialoge.loeschen_bestaetigen für die Dauer des Tests.

    Statt eines Ja/Nein-Fensters liefert der Ersatz sofort antwort
    (True = „Ja“, False = „Nein“, #26).
    """
    patcher = mock.patch(
        "src.oberflaeche.dialoge.loeschen_bestaetigen",
        return_value=antwort,
    )
    bestaetigung = patcher.start()
    testfall.addCleanup(patcher.stop)
    return bestaetigung


def zeilen_lesen(liste):
    """Liefert die angezeigten Zeilen einer Treeview-Liste als Tupel."""
    return [
        tuple(str(wert) for wert in liste.item(zeile, "values"))
        for zeile in liste.get_children()
    ]


def widget_finden(eltern, name):
    """Sucht unterhalb von eltern das Widget mit dem Tk-Namen name."""
    for kind in eltern.winfo_children():
        if kind.winfo_name() == name:
            return kind
        gefunden = _widget_suchen(kind, name)
        if gefunden is not None:
            return gefunden
    raise AssertionError(f"Widget {name!r} nicht gefunden")


def _widget_suchen(eltern, name):
    try:
        return widget_finden(eltern, name)
    except AssertionError:
        return None


def eingeben(eingabefeld, text):
    """Ersetzt den Inhalt eines Eingabefelds durch text."""
    eingabefeld.delete(0, "end")
    eingabefeld.insert(0, text)


def fenster_erzeugen(testfall, heute=HEUTE):
    """Erzeugt das Hauptfenster mit allen Services (seit #26).

    heute ersetzt date.today (S-3); die Woche dieses Tages wird beim
    Aufbau angezeigt.
    """
    return Hauptfenster(
        testfall.wurzel,
        testfall.modul_service,
        testfall.aktivitaet_service,
        testfall.wochenziel_service,
        testfall.wochenuebersicht_service,
        lambda: heute,
    )
