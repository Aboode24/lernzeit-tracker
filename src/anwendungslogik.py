"""Anwendungslogik des Lernzeit-Trackers.

Prüft Eingaben nach den fachlichen Regeln und ruft für das Speichern
und Laden die Datenspeicherung auf. Mittlere der drei Schichten
(ADR-002).
"""
from sqlite3 import Connection
from typing import List, Tuple

from .speicherung import modul_speichern, modulname_aendern
from .speicherung import module_laden as gespeicherte_module_laden


def modulname_pruefen(name: str) -> str:
    """Prüft einen Modulnamen und gibt ihn bereinigt zurück.

    Entfernt Leerraum am Anfang und Ende des Namens. Die Längengrenze
    von 50 Zeichen (E14) prüft die Funktion noch nicht.

    Parameter:
        name: Eingegebener Modulname.

    Rückgabe:
        Der Name ohne Leerraum am Anfang und Ende.

    Ausnahmen:
        ValueError: Der Name ist leer oder besteht nur aus Leerraum.
    """
    bereinigter_name = name.strip()
    if bereinigter_name == "":
        raise ValueError("Bitte gib einen Modulnamen ein.")
    return bereinigter_name


def modul_anlegen(verbindung: Connection, name: str) -> None:
    """Prüft einen Modulnamen und speichert das Modul (REQ-01).

    Parameter:
        verbindung: Geöffnete SQLite-Verbindung mit der Tabelle modul.
        name: Eingegebener Modulname.

    Ausnahmen:
        ValueError: Der Name ist leer oder besteht nur aus Leerraum,
            oder es gibt schon ein Modul mit diesem Namen, unabhängig
            von Groß- und Kleinschreibung. Dann wird nichts
            gespeichert.
    """
    bereinigter_name = modulname_pruefen(name)
    modul_speichern(verbindung, bereinigter_name)


def modul_umbenennen(
    verbindung: Connection, modul_id: int, neuer_name: str
) -> None:
    """Prüft einen neuen Modulnamen und benennt das Modul um (REQ-01).

    Parameter:
        verbindung: Geöffnete SQLite-Verbindung mit der Tabelle modul.
        modul_id: ID des Moduls, das umbenannt wird.
        neuer_name: Eingegebener neuer Modulname.

    Ausnahmen:
        ValueError: Der neue Name ist leer oder besteht nur aus
            Leerraum, ein anderes Modul hat schon diesen Namen
            (unabhängig von Groß- und Kleinschreibung) oder es gibt
            kein Modul mit dieser ID. Dann bleibt der Name unverändert.
    """
    bereinigter_name = modulname_pruefen(neuer_name)
    modulname_aendern(verbindung, modul_id, bereinigter_name)


def module_laden(verbindung: Connection) -> List[Tuple[int, str]]:
    """Liefert alle Module in der Reihenfolge des Anlegens (REQ-01).

    Parameter:
        verbindung: Geöffnete SQLite-Verbindung mit der Tabelle modul.

    Rückgabe:
        Liste von (modul_id, name), sortiert nach modul_id.
    """
    return gespeicherte_module_laden(verbindung)
