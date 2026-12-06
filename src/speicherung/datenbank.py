"""Datenbank öffnen und Tabellen anlegen (Schicht Datenspeicherung).

Technisches Funktionsmodul nach ADR-004 (REQ-06). Die Tabellen und
ihre Bedingungen stehen wörtlich wie im Datenmodell
(docs/design/datenmodell.md, "Tabellendefinition"). Aufgerufen
werden beide Funktionen nur beim Programmstart (S-7).
"""
import sqlite3
from sqlite3 import Connection


def verbindung_oeffnen(dateipfad: str) -> Connection:
    """Öffnet die SQLite-Datei und schaltet Fremdschlüssel ein.

    Fehlt die Datei, legt SQLite sie an.

    Parameter:
        dateipfad: Pfad der Datenbankdatei oder ":memory:".

    Rückgabe:
        Die geöffnete Verbindung.

    Ausnahmen:
        sqlite3.Error: Die Datei kann nicht geöffnet werden.
    """
    verbindung = sqlite3.connect(dateipfad)
    # SQLite prüft Fremdschlüssel nur, wenn sie für jede Verbindung
    # eingeschaltet werden (Datenmodell).
    verbindung.execute("PRAGMA foreign_keys = ON")
    return verbindung


def tabellen_anlegen(verbindung: Connection) -> None:
    """Legt die Tabellen modul, aktivitaet und wochenziel an.

    Vorhandene Tabellen und ihre Daten bleiben unverändert
    (CREATE TABLE IF NOT EXISTS). Eine Tabelle modul aus der Zeit vor
    #23 erhält deshalb die CHECK-Bedingung für den Namen nicht
    nachträglich (Datenmodell, T-1).

    Parameter:
        verbindung: Geöffnete SQLite-Verbindung.

    Ausnahmen:
        sqlite3.Error: Eine Tabelle kann nicht angelegt werden.
    """
    with verbindung:
        verbindung.execute("""
            CREATE TABLE IF NOT EXISTS modul (
                modul_id INTEGER PRIMARY KEY,
                name TEXT NOT NULL CHECK (length(name) BETWEEN 1 AND 50)
            )
        """)
        verbindung.execute("""
            CREATE TABLE IF NOT EXISTS aktivitaet (
                aktivitaet_id INTEGER PRIMARY KEY,
                datum TEXT NOT NULL
                    CHECK (date(datum, '+0 days') IS datum
                           AND substr(datum, 1, 4) <> '0000'),
                dauer_minuten INTEGER NOT NULL
                    CHECK (typeof(dauer_minuten) = 'integer'
                           AND dauer_minuten BETWEEN 1 AND 1440),
                kategorie TEXT NOT NULL
                    CHECK (kategorie IN ('Lernen', 'Arbeit', 'Freizeit',
                                         'Sonstiges')),
                modul_id INTEGER REFERENCES modul (modul_id),
                CHECK ((kategorie = 'Lernen' AND modul_id IS NOT NULL)
                       OR (kategorie <> 'Lernen' AND modul_id IS NULL))
            )
        """)
        verbindung.execute("""
            CREATE TABLE IF NOT EXISTS wochenziel (
                montag TEXT NOT NULL PRIMARY KEY
                    CHECK (date(montag, '+0 days') IS montag
                           AND substr(montag, 1, 4) <> '0000'
                           AND strftime('%w', montag) = '1'),
                ziel_minuten INTEGER NOT NULL
                    CHECK (typeof(ziel_minuten) = 'integer'
                           AND ziel_minuten BETWEEN 60 AND 10080
                           AND ziel_minuten % 60 = 0)
            )
        """)
