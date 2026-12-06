"""Zugriff auf die Tabelle modul (Schicht Datenspeicherung).

Speichert, benennt um und lädt Module in SQLite (REQ-01, REQ-06).
SQL steht nur im Paket speicherung (ADR-003, ADR-004). Fehler der
Datenbank (sqlite3.Error) fängt dieses Modul nicht ab.
"""
from sqlite3 import Connection
from typing import List, Optional

from ..datenobjekte import Modul


class ModulRepository:
    """Liest und schreibt die Tabelle modul (REQ-01, REQ-06)."""

    def __init__(self, verbindung: Connection) -> None:
        self._verbindung = verbindung

    def speichern(self, name: str) -> None:
        """Speichert ein neues Modul, wenn der Name noch frei ist.

        Der Name wird so gespeichert, wie er übergeben wird; das
        Bereinigen übernimmt die Anwendungslogik.

        Parameter:
            name: Modulname.

        Ausnahmen:
            ValueError: Es gibt schon ein Modul mit diesem Namen,
                unabhängig von Groß- und Kleinschreibung (E14). Dann
                wird nichts gespeichert.
        """
        # Prüfen und Einfügen in einer Transaktion: Zwischen beiden
        # Schritten kann keine andere Verbindung schreiben. Bei einem
        # Fehler setzt "with" die Transaktion zurück.
        with self._verbindung:
            self._verbindung.execute("BEGIN IMMEDIATE")
            self._name_verfuegbar_pruefen(name)
            self._verbindung.execute(
                "INSERT INTO modul (name) VALUES (?)", (name,)
            )

    def umbenennen(self, modul_id: int, neuer_name: str) -> None:
        """Ändert den Namen eines Moduls, wenn der Name noch frei ist.

        Prüfung und Ändern laufen wie beim Speichern in einer
        gemeinsamen Transaktion (BEGIN IMMEDIATE).

        Parameter:
            modul_id: ID des Moduls, das umbenannt wird.
            neuer_name: Neuer Modulname.

        Ausnahmen:
            ValueError: Ein anderes Modul hat schon diesen Namen
                (unabhängig von Groß- und Kleinschreibung) oder es
                gibt kein Modul mit dieser ID. Dann bleibt der Name
                unverändert.
        """
        with self._verbindung:
            self._verbindung.execute("BEGIN IMMEDIATE")
            self._name_verfuegbar_pruefen(neuer_name, modul_id)
            ergebnis = self._verbindung.execute(
                "UPDATE modul SET name = ? WHERE modul_id = ?",
                (neuer_name, modul_id),
            )
            if ergebnis.rowcount == 0:
                raise ValueError("Dieses Modul wurde nicht gefunden.")

    def alle_laden(self) -> List[Modul]:
        """Lädt alle Module in der Reihenfolge des Anlegens (E22).

        Rückgabe:
            Liste der Module, sortiert nach modul_id.
        """
        zeilen = self._verbindung.execute(
            "SELECT modul_id, name FROM modul ORDER BY modul_id"
        ).fetchall()
        return [Modul(modul_id=modul_id, name=name)
                for modul_id, name in zeilen]

    def _name_verfuegbar_pruefen(
        self, name: str, eigene_modul_id: Optional[int] = None
    ) -> None:
        """Prüft, ob ein Modulname noch frei ist (E14).

        Vergleicht mit casefold(), also unabhängig von Groß- und
        Kleinschreibung. Das Modul mit eigene_modul_id zählt nicht
        mit, damit ein Modul beim Umbenennen seinen eigenen Namen
        anders schreiben kann (AC-01.12).

        Ausnahmen:
            ValueError: Ein anderes Modul hat schon diesen Namen.
        """
        for modul_id, vorhandener_name in self._verbindung.execute(
            "SELECT modul_id, name FROM modul"
        ):
            if (
                modul_id != eigene_modul_id
                and vorhandener_name.casefold() == name.casefold()
            ):
                raise ValueError("Dieses Modul gibt es bereits.")
