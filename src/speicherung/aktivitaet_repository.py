"""Zugriff auf die Tabelle aktivitaet (Schicht Datenspeicherung).

Speichert und löscht Aktivitäten in SQLite (REQ-02, REQ-03, REQ-06,
REQ-07).
SQL steht nur im Paket speicherung (ADR-003, ADR-004). Fehler der
Datenbank (sqlite3.Error) fängt dieses Modul nicht ab.
"""
from datetime import date
from sqlite3 import Connection
from typing import Optional


class AktivitaetRepository:
    """Schreibt die Tabelle aktivitaet (REQ-02, REQ-06, REQ-07)."""

    def __init__(self, verbindung: Connection) -> None:
        self._verbindung = verbindung

    def speichern(
        self,
        datum: date,
        dauer_minuten: int,
        kategorie: str,
        modul_id: Optional[int],
    ) -> None:
        """Speichert eine geprüfte Aktivität.

        Das Datum wird als Text YYYY-MM-DD gespeichert (Datenmodell,
        Speicherformat des Datums).

        Parameter:
            datum: Tag der Aktivität.
            dauer_minuten: Dauer in ganzen Minuten.
            kategorie: Eine der vier Kategorien.
            modul_id: Modul bei „Lernen“, sonst None.

        Ausnahmen:
            ValueError: Das Modul existiert nicht (T-4). Dann wird
                nichts gespeichert.
        """
        # T-4: Ein nicht vorhandenes Modul wird vor dem Einfügen in
        # derselben Transaktion erkannt und als verständliche Meldung
        # gemeldet. So muss kein Fehlertext von SQLite ausgewertet
        # werden; der Fremdschlüssel bleibt als Absicherung.
        with self._verbindung:
            self._verbindung.execute("BEGIN IMMEDIATE")
            if modul_id is not None:
                self._modul_vorhanden_pruefen(modul_id)
            self._verbindung.execute(
                "INSERT INTO aktivitaet "
                "(datum, dauer_minuten, kategorie, modul_id) "
                "VALUES (?, ?, ?, ?)",
                (datum.isoformat(), dauer_minuten, kategorie, modul_id),
            )

    def loeschen(self, aktivitaet_id: int) -> None:
        """Löscht genau die Aktivität mit dieser ID (REQ-07).

        Module und andere Aktivitäten bleiben unverändert.

        Parameter:
            aktivitaet_id: ID der ausgewählten Aktivität.

        Ausnahmen:
            ValueError: Es gibt keine Aktivität mit dieser ID, z. B.
                weil sie schon gelöscht ist. Dann ändert sich nichts.
        """
        # Ein einzelnes DELETE braucht keine Vorabprüfung wie bei T-4:
        # rowcount zeigt, ob eine Zeile gelöscht wurde. Der with-Block
        # schreibt die Löschung sofort dauerhaft (REQ-06.1).
        with self._verbindung:
            ergebnis = self._verbindung.execute(
                "DELETE FROM aktivitaet WHERE aktivitaet_id = ?",
                (aktivitaet_id,),
            )
            if ergebnis.rowcount == 0:
                raise ValueError("Dieser Eintrag wurde nicht gefunden.")

    def _modul_vorhanden_pruefen(self, modul_id: int) -> None:
        """Prüft, ob es ein Modul mit dieser ID gibt (T-4).

        Ausnahmen:
            ValueError: Es gibt kein Modul mit dieser ID.
        """
        zeile = self._verbindung.execute(
            "SELECT 1 FROM modul WHERE modul_id = ?", (modul_id,)
        ).fetchone()
        if zeile is None:
            raise ValueError("Dieses Modul wurde nicht gefunden.")
