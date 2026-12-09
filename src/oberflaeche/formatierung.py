"""Werte für die Anzeige formatieren (Schicht Benutzeroberfläche).

«utility»-Modul nach ADR-004: reine Funktionen ohne Zustand, ohne
Datenbank und ohne Fenster. Sie wandeln geprüfte Werte der
Anwendungslogik in Text für die Ansichten um.
"""
from datetime import date

from ..logik.wochenziele import MINUTEN_JE_STUNDE


def datum_text_erzeugen(datum: date) -> str:
    """Formatiert ein Datum als TT.MM.JJJJ (E18).

    Parameter:
        datum: Das anzuzeigende Datum.

    Rückgabe:
        Das Datum mit zweistelligem Tag und Monat, z. B.
        "01.02.2026".
    """
    return f"{datum.day:02d}.{datum.month:02d}.{datum.year:04d}"


def stunden_text_erzeugen(minuten: int) -> str:
    """Formatiert Minuten als Stunden und Minuten (AC-04.3).

    Parameter:
        minuten: Zeit in Minuten, mindestens 0.

    Rückgabe:
        Stunden und zweistellige Minuten, z. B. 75 → "1:15".
    """
    stunden, rest = divmod(minuten, MINUTEN_JE_STUNDE)
    return f"{stunden}:{rest:02d}"


def ziel_text_erzeugen(stunden: int) -> str:
    """Formatiert ein Wochenziel in ganzen Stunden (AC-04.1, AC-04.16).

    Parameter:
        stunden: Wochenziel in ganzen Stunden (1 bis 168, E15).

    Rückgabe:
        Zum Beispiel "1 Stunde" oder "20 Stunden".
    """
    if stunden == 1:
        return "1 Stunde"
    return f"{stunden} Stunden"


def woche_text_erzeugen(kw_nummer: int, montag: date, sonntag: date) -> str:
    """Formatiert Kalenderwoche und Datumsbereich (E10, E11).

    Parameter:
        kw_nummer: Nummer der Kalenderwoche nach ISO 8601.
        montag: Erster Tag der Woche.
        sonntag: Letzter Tag der Woche.

    Rückgabe:
        Zum Beispiel "KW 53: 28.12.2026 – 03.01.2027".
    """
    return (
        f"KW {kw_nummer}: {datum_text_erzeugen(montag)} – "
        f"{datum_text_erzeugen(sonntag)}"
    )
