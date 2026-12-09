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
from src.speicherung.aktivitaet_repository import AktivitaetRepository
from src.speicherung.datenbank import tabellen_anlegen, verbindung_oeffnen
from src.speicherung.modul_repository import ModulRepository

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


def _schliessen(wurzel):
    # Zuerst die wartenden Leerlauf-Aufgaben von Tk ausführen (z. B.
    # ttk::ThemeChanged nach einer Stiländerung). Sonst laufen sie
    # erst im nächsten Test und melden „application has been
    # destroyed“.
    wurzel.update_idletasks()
    wurzel.destroy()


def dienste_aufbauen(testfall):
    """Baut Datenbank im Arbeitsspeicher und beide Services auf."""
    testfall.verbindung = verbindung_oeffnen(":memory:")
    testfall.addCleanup(testfall.verbindung.close)
    tabellen_anlegen(testfall.verbindung)
    modul_repository = ModulRepository(testfall.verbindung)
    testfall.modul_service = ModulService(modul_repository)
    testfall.aktivitaet_service = AktivitaetService(
        AktivitaetRepository(testfall.verbindung), modul_repository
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
