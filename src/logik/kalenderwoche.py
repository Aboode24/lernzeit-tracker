"""Kalenderwochen nach ISO 8601 (Schicht Anwendungslogik).

Enthält reine Funktionen, die den Montag einer Woche bestimmen,
zwischen Wochen wechseln und die KW-Nummer liefern (REQ-05.1).
Sie brauchen weder Datenbank noch Fenster (ADR-004).
"""
from datetime import date, timedelta
from typing import Tuple


def wochenbeginn_bestimmen(datum: date) -> date:
    """Bestimmt den Montag der Kalenderwoche eines Datums.

    Eine Woche beginnt am Montag und endet am Sonntag (E10). Der
    Montag kann im Vormonat oder im Vorjahr liegen, z. B. gehört
    der 03.01.2027 zur Woche ab dem 28.12.2026.

    Parameter:
        datum: Beliebiger Tag der gesuchten Woche.

    Rückgabe:
        Der Montag dieser Woche.
    """
    # weekday() zählt Montag als 0 und Sonntag als 6, also liegt der
    # Montag genau so viele Tage vor dem Datum.
    return datum - timedelta(days=datum.weekday())


def woche_wechseln(montag: date, anzahl_wochen: int) -> date:
    """Wechselt von einer Woche um einige Wochen vor oder zurück.

    Parameter:
        montag: Montag der Ausgangswoche.
        anzahl_wochen: Anzahl der Wochen; negativ für frühere,
            positiv für spätere Wochen (E11).

    Rückgabe:
        Der Montag der Zielwoche.
    """
    # Gerechnet wird in Tagen, deshalb sind Monats- und Jahreswechsel
    # und Schaltjahre ohne Sonderfall richtig.
    return montag + timedelta(weeks=anzahl_wochen)


def kalenderwoche_bestimmen(montag: date) -> Tuple[int, int]:
    """Bestimmt Jahr und Nummer der Kalenderwoche nach ISO 8601.

    Das KW-Jahr kann vom Kalenderjahr abweichen: Die Woche ab dem
    28.12.2026 ist KW 53 des Jahres 2026, die Woche ab dem
    30.12.2024 ist KW 1 des Jahres 2025 (E10).

    Parameter:
        montag: Montag der Woche.

    Rückgabe:
        Das Paar (kw_jahr, kw_nummer).
    """
    kw_jahr, kw_nummer, _ = montag.isocalendar()
    return kw_jahr, kw_nummer
