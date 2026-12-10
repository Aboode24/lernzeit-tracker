"""Werte für die Anzeige formatieren (Schicht Benutzeroberfläche).

«utility»-Modul nach ADR-004: reine Funktionen ohne Zustand, ohne
Datenbank und ohne Fenster. Sie wandeln geprüfte Werte der
Anwendungslogik in Text für die Ansichten um.
"""
from datetime import date
from typing import Optional

from ..logik.wochenziele import MINUTEN_JE_STUNDE

# Anzeige ohne Wert, z. B. Wochenziel einer Woche ohne Ziel (#74)
KEIN_WERT = "–"

# Ganzes in Prozent
PROZENT = 100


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


def kennzahl_text_erzeugen(minuten: Optional[int]) -> str:
    """Formatiert eine Kennzahl des Dashboards (Issue #74).

    Parameter:
        minuten: Zeit in Minuten oder None, wenn es keinen Wert gibt
            (z. B. ohne Wochenziel, AC-04.6).

    Rückgabe:
        Zum Beispiel "1:35 h"; ohne Wert ein Strich "–".
    """
    if minuten is None:
        return KEIN_WERT
    return f"{stunden_text_erzeugen(minuten)} h"


def fortschritt_prozent_berechnen(
    lernzeit_minuten: int, ziel_minuten: int
) -> int:
    """Berechnet den Fortschritt zum Wochenziel in Prozent (#74).

    Nur ein abgeleiteter Wert für die Anzeige; ob das Ziel erreicht
    ist, entscheidet der WochenuebersichtService (E20). Kaufmännisch
    gerundet. Unter dem Ziel höchstens 99 %, damit die Anzeige nicht
    100 % zeigt, obwohl das Ziel noch nicht erreicht ist; mit
    Lernzeit mindestens 1 %. Ab dem Ziel der echte Wert, auch über
    100 %.

    Parameter:
        lernzeit_minuten: Lernzeit der Woche, mindestens 0.
        ziel_minuten: Wochenziel in Minuten, mindestens 60 (E15).

    Rückgabe:
        Fortschritt in ganzen Prozent, z. B. 95 von 180 → 53.
    """
    # Ganzzahlig statt mit round(): round() rundet 0,5 zur geraden
    # Zahl, kaufmännisch wird 0,5 aufgerundet.
    prozent = (
        (2 * PROZENT * lernzeit_minuten + ziel_minuten) // (2 * ziel_minuten)
    )
    if lernzeit_minuten >= ziel_minuten:
        return prozent
    if lernzeit_minuten == 0:
        return 0
    return min(max(prozent, 1), PROZENT - 1)
