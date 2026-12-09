"""Werte für die Anzeige formatieren (Schicht Benutzeroberfläche).

«utility»-Modul nach ADR-004: reine Funktionen ohne Zustand, ohne
Datenbank und ohne Fenster. Sie wandeln geprüfte Werte der
Anwendungslogik in Text für die Ansichten um.
"""
from datetime import date


def datum_text_erzeugen(datum: date) -> str:
    """Formatiert ein Datum als TT.MM.JJJJ (E18).

    Parameter:
        datum: Das anzuzeigende Datum.

    Rückgabe:
        Das Datum mit zweistelligem Tag und Monat, z. B.
        "01.02.2026".
    """
    return f"{datum.day:02d}.{datum.month:02d}.{datum.year:04d}"
