"""Startmodul: setzt die Schichten zusammen und startet die Anwendung.

main gehört zu keiner Schicht (NFR-05, ADR-004): Es öffnet die
Datenbank, erzeugt Repositories und Services, übergibt sie dem
Hauptfenster und schließt die Verbindung, wenn das Fenster
geschlossen wird (S-5, S-7). Start im Projektordner mit
py -3.9 -m src.main
"""
from datetime import date
from pathlib import Path
from tkinter import Tk

from .logik.aktivitaeten import AktivitaetService
from .logik.module import ModulService
from .oberflaeche.hauptfenster import Hauptfenster
from .speicherung.aktivitaet_repository import AktivitaetRepository
from .speicherung.datenbank import tabellen_anlegen, verbindung_oeffnen
from .speicherung.modul_repository import ModulRepository

# Name der Datenbankdatei im Projektordner (S-5)
DATENBANKDATEI = "lernzeit.db"

# Projektordner: der Ordner über src/
PROJEKTORDNER = Path(__file__).resolve().parent.parent


def main() -> None:
    """Startet den Lernzeit-Tracker.

    Fehlende Tabellen werden beim Start angelegt; vorhandene Daten
    bleiben erhalten (S-7, REQ-06).

    Ausnahmen:
        sqlite3.Error: Die Datenbankdatei kann nicht geöffnet oder
            angelegt werden.
    """
    verbindung = verbindung_oeffnen(str(PROJEKTORDNER / DATENBANKDATEI))
    try:
        tabellen_anlegen(verbindung)
        modul_repository = ModulRepository(verbindung)
        modul_service = ModulService(modul_repository)
        aktivitaet_service = AktivitaetService(
            AktivitaetRepository(verbindung), modul_repository
        )
        fenster = Hauptfenster(
            Tk(), modul_service, aktivitaet_service, date.today
        )
        fenster.starten()
    finally:
        # Auch nach einem Fehler wird die Datei wieder freigegeben.
        verbindung.close()


if __name__ == "__main__":
    main()
