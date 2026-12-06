"""Tabellen der SQLite-Datenbank anlegen (Schicht Datenspeicherung).

Technisches Funktionsmodul nach ADR-004. Bisher legt es nur die
Tabelle modul an, wie vor dem Umbau speicherung.modultabelle_anlegen.
Die Funktion verbindung_oeffnen, die Tabellen aktivitaet und
wochenziel und die Bedingungen aus dem Datenmodell folgen mit
Issue #23.
"""
from sqlite3 import Connection


def tabellen_anlegen(verbindung: Connection) -> None:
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
