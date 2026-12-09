"""Zugriff auf die Tabelle aktivitaet (Schicht Datenspeicherung).

Speichert, löscht und lädt Aktivitäten in SQLite und summiert ihre
Dauer für die Wochenübersicht (REQ-02, REQ-03, REQ-05, REQ-06,
REQ-07).
SQL steht nur im Paket speicherung (ADR-003, ADR-004). Fehler der
Datenbank (sqlite3.Error) fängt dieses Modul nicht ab.
"""
from datetime import date
from sqlite3 import Connection
from typing import Dict, List, Optional, Tuple

from ..datenobjekte import Aktivitaet


class AktivitaetRepository:
    """Liest und schreibt die Tabelle aktivitaet (REQ-02 bis REQ-07)."""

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

    def im_zeitraum_laden(self, von: date, bis: date) -> List[Aktivitaet]:
        """Lädt die Aktivitäten eines Zeitraums (REQ-05.3, E21).

        Sortiert nach Datum, bei gleichem Datum in der Reihenfolge
        des Eintragens. Lernaktivitäten erhalten den aktuellen
        Modulnamen (AC-01.4).

        Parameter:
            von: Erster Tag des Zeitraums, z. B. der Montag.
            bis: Letzter Tag des Zeitraums, einschließlich.

        Rückgabe:
            Liste der Aktivitäten; leer, wenn es keine gibt.
        """
        # Text im Format YYYY-MM-DD sortiert wie das Datum, deshalb
        # genügt BETWEEN (Datenmodell). aktivitaet_id wächst mit jedem
        # Eintrag und gibt die Reihenfolge des Eintragens (E21). LEFT
        # JOIN, weil andere Kategorien kein Modul haben (E4).
        zeilen = self._verbindung.execute(
            "SELECT a.aktivitaet_id, a.datum, a.dauer_minuten, "
            "a.kategorie, a.modul_id, m.name "
            "FROM aktivitaet a "
            "LEFT JOIN modul m ON a.modul_id = m.modul_id "
            "WHERE a.datum BETWEEN ? AND ? "
            "ORDER BY a.datum, a.aktivitaet_id",
            (von.isoformat(), bis.isoformat()),
        ).fetchall()
        return [
            Aktivitaet(
                aktivitaet_id=aktivitaet_id,
                datum=date.fromisoformat(datum),
                dauer_minuten=dauer_minuten,
                kategorie=kategorie,
                modul_id=modul_id,
                modulname=modulname,
            )
            for (aktivitaet_id, datum, dauer_minuten, kategorie,
                 modul_id, modulname) in zeilen
        ]

    def lernzeit_je_modul(
        self, von: date, bis: date
    ) -> List[Tuple[str, int]]:
        """Summiert die Lernzeit je Modul in einem Zeitraum (REQ-05.2).

        Enthält nur Module mit Lernzeit im Zeitraum, in der
        Reihenfolge des Anlegens (E22).

        Parameter:
            von: Erster Tag des Zeitraums.
            bis: Letzter Tag des Zeitraums, einschließlich.

        Rückgabe:
            Liste der Paare (Modulname, Minuten).
        """
        # 'Lernen' steht wie in den CHECK-Bedingungen als Text im SQL,
        # weil die Speicherung die Anwendungslogik nicht importiert.
        return self._verbindung.execute(
            "SELECT m.name, SUM(a.dauer_minuten) "
            "FROM aktivitaet a "
            "JOIN modul m ON a.modul_id = m.modul_id "
            "WHERE a.kategorie = 'Lernen' AND a.datum BETWEEN ? AND ? "
            "GROUP BY m.modul_id "
            "ORDER BY m.modul_id",
            (von.isoformat(), bis.isoformat()),
        ).fetchall()

    def zeit_je_kategorie(self, von: date, bis: date) -> Dict[str, int]:
        """Summiert die Zeit je Kategorie in einem Zeitraum (REQ-05.2).

        Kategorien ohne Eintrag fehlen; die Anwendungslogik ergänzt
        sie mit 0 (Datenmodell, Abfragen für die Wochenübersicht).

        Parameter:
            von: Erster Tag des Zeitraums.
            bis: Letzter Tag des Zeitraums, einschließlich.

        Rückgabe:
            Wörterbuch Kategorie → Minuten.
        """
        zeilen = self._verbindung.execute(
            "SELECT kategorie, SUM(dauer_minuten) "
            "FROM aktivitaet "
            "WHERE datum BETWEEN ? AND ? "
            "GROUP BY kategorie",
            (von.isoformat(), bis.isoformat()),
        ).fetchall()
        return dict(zeilen)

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
