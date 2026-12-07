"""Zugriff auf die Tabelle wochenziel (Datenspeicherung).

Speichert, lädt und löscht das Wochenziel einer Kalenderwoche in
SQLite (REQ-04, REQ-06). Schlüssel ist das Datum des Montags, als
Text YYYY-MM-DD (Datenmodell). SQL steht nur im Paket speicherung
(ADR-003, ADR-004). Fehler der Datenbank (sqlite3.Error) fängt
dieses Modul nicht ab.
"""
from datetime import date
from sqlite3 import Connection
from typing import Optional


class WochenzielRepository:
    """Schreibt und liest die Tabelle wochenziel (REQ-04, REQ-06)."""

    def __init__(self, verbindung: Connection) -> None:
        self._verbindung = verbindung

    def speichern(self, montag: date, ziel_minuten: int) -> None:
        """Legt das Ziel einer Woche an oder ersetzt es (E9, E16).

        Ziele anderer Wochen bleiben unverändert.

        Parameter:
            montag: Montag der Kalenderwoche.
            ziel_minuten: Wochenziel in Minuten.
        """
        # Der Primärschlüssel montag lässt je Woche nur eine Zeile
        # zu (E9). OR REPLACE ersetzt deshalb genau das Ziel dieser
        # Woche; der with-Block speichert sofort dauerhaft (REQ-06.1).
        with self._verbindung:
            self._verbindung.execute(
                "INSERT OR REPLACE INTO wochenziel (montag, ziel_minuten) "
                "VALUES (?, ?)",
                (montag.isoformat(), ziel_minuten),
            )

    def laden(self, montag: date) -> Optional[int]:
        """Lädt das Ziel einer Woche.

        Parameter:
            montag: Montag der Kalenderwoche.

        Rückgabe:
            Das Ziel in Minuten oder None, wenn die Woche kein Ziel
            hat (AC-04.6).
        """
        zeile = self._verbindung.execute(
            "SELECT ziel_minuten FROM wochenziel WHERE montag = ?",
            (montag.isoformat(),),
        ).fetchone()
        if zeile is None:
            return None
        return zeile[0]

    def loeschen(self, montag: date) -> None:
        """Löscht das Ziel einer Woche (E9).

        Hat die Woche kein Ziel, ändert sich nichts
        (Schnittstellenentwurf). Andere Wochen und alle Einträge
        bleiben unverändert.

        Parameter:
            montag: Montag der Kalenderwoche.
        """
        with self._verbindung:
            self._verbindung.execute(
                "DELETE FROM wochenziel WHERE montag = ?",
                (montag.isoformat(),),
            )
