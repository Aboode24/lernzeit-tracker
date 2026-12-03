"""Datenspeicherung des Lernzeit-Trackers.

Speichert und lädt Daten in SQLite. Unterste der drei Schichten und
einzige Schicht mit SQL-Befehlen (ADR-002, ADR-003). Fehler der
Datenbank (sqlite3.Error) fängt dieses Modul nicht ab.
"""
from sqlite3 import Connection
from typing import List, Optional, Tuple


def modultabelle_anlegen(verbindung: Connection) -> None:
    """Legt die Tabelle modul an, falls sie noch nicht existiert.

    Eine vorhandene Tabelle bleibt unverändert.

    Parameter:
        verbindung: Geöffnete SQLite-Verbindung.

    Ausnahmen:
        sqlite3.Error: Die Tabelle kann nicht angelegt werden.
    """
    verbindung.execute("""
        CREATE TABLE IF NOT EXISTS modul (
            modul_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL
        )
    """)


def _modulname_verfuegbar_pruefen(
    verbindung: Connection, name: str, eigene_modul_id: Optional[int] = None
) -> None:
    """Prüft, ob ein Modulname noch frei ist (E14).

    Vergleicht mit casefold(), also unabhängig von Groß- und
    Kleinschreibung. Das Modul mit eigene_modul_id wird dabei nicht
    berücksichtigt, damit ein Modul beim Umbenennen seinen eigenen
    Namen behalten kann.

    Ausnahmen:
        ValueError: Ein anderes Modul hat schon diesen Namen.
    """
    for modul_id, vorhandener_name in verbindung.execute(
        "SELECT modul_id, name FROM modul"
    ):
        if (
            modul_id != eigene_modul_id
            and vorhandener_name.casefold() == name.casefold()
        ):
            raise ValueError("Dieses Modul gibt es bereits.")


def modul_speichern(verbindung: Connection, name: str) -> None:
    """Speichert ein neues Modul, wenn der Name noch frei ist.

    Prüfung und Einfügen laufen in einer gemeinsamen Transaktion
    (BEGIN IMMEDIATE). Der Name wird so gespeichert, wie er übergeben
    wird; das Bereinigen übernimmt die Anwendungslogik.

    Parameter:
        verbindung: Geöffnete SQLite-Verbindung mit der Tabelle modul.
        name: Modulname.

    Ausnahmen:
        ValueError: Es gibt schon ein Modul mit diesem Namen,
            unabhängig von Groß- und Kleinschreibung. Dann wird die
            Transaktion zurückgesetzt und nichts gespeichert.
    """
    with verbindung:
        verbindung.execute("BEGIN IMMEDIATE")
        _modulname_verfuegbar_pruefen(verbindung, name)
        verbindung.execute("INSERT INTO modul (name) VALUES (?)", (name,))


def modulname_aendern(
    verbindung: Connection, modul_id: int, neuer_name: str
) -> None:
    """Ändert den Namen eines Moduls, wenn der Name noch frei ist.

    Prüfung und Ändern laufen in einer gemeinsamen Transaktion
    (BEGIN IMMEDIATE).

    Parameter:
        verbindung: Geöffnete SQLite-Verbindung mit der Tabelle modul.
        modul_id: ID des Moduls, das umbenannt wird.
        neuer_name: Neuer Modulname.

    Ausnahmen:
        ValueError: Ein anderes Modul hat schon diesen Namen
            (unabhängig von Groß- und Kleinschreibung) oder es gibt
            kein Modul mit dieser ID. Dann wird die Transaktion
            zurückgesetzt und der Name bleibt unverändert.
    """
    with verbindung:
        verbindung.execute("BEGIN IMMEDIATE")
        _modulname_verfuegbar_pruefen(verbindung, neuer_name, modul_id)
        ergebnis = verbindung.execute(
            "UPDATE modul SET name = ? WHERE modul_id = ?",
            (neuer_name, modul_id),
        )
        if ergebnis.rowcount == 0:
            raise ValueError("Dieses Modul wurde nicht gefunden.")


def module_laden(verbindung: Connection) -> List[Tuple[int, str]]:
    """Lädt alle Module, sortiert nach modul_id.

    Parameter:
        verbindung: Geöffnete SQLite-Verbindung mit der Tabelle modul.

    Rückgabe:
        Liste von (modul_id, name).
    """
    return verbindung.execute(
        "SELECT modul_id, name FROM modul ORDER BY modul_id"
    ).fetchall()
