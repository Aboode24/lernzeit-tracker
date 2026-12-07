"""Wochenziele prüfen, festlegen und löschen (Anwendungslogik).

Enthält die reine Prüffunktion stunden_pruefen und die Klasse
WochenzielService, die das Ziel einer Kalenderwoche mit dem
WochenzielRepository festlegt, ändert oder löscht (REQ-04.1,
REQ-04.2). Den Vergleich mit der Lernzeit enthält dieses Modul
nicht (REQ-04.3, #52).
"""
import re
from datetime import date

from ..speicherung.wochenziel_repository import WochenzielRepository
from .kalenderwoche import wochenbeginn_bestimmen

# Erlaubter Bereich des Wochenziels in ganzen Stunden (E15)
MIN_ZIEL_STUNDEN = 1
MAX_ZIEL_STUNDEN = 168

# Gespeichert wird in Minuten (Datenmodell, ADR-003)
MINUTEN_JE_STUNDE = 60

# E19: nur die Ziffern 0 bis 9, wie bei der Dauer. Bewusst nicht
# int() allein, denn int() nimmt auch "+20" oder "1_000" an.
STUNDEN_MUSTER = r"[0-9]+"


def stunden_pruefen(eingabe: str) -> int:
    """Prüft ein eingegebenes Wochenziel und gibt die Stunden zurück.

    Entfernt Leerraum am Anfang und Ende (E19). Erlaubt sind nur
    die Ziffern 0 bis 9, führende Nullen zählen nicht ("020" = 20).
    Der Wert muss zwischen 1 und 168 Stunden liegen (E15).

    Parameter:
        eingabe: Eingegebenes Wochenziel in Stunden als Text.

    Rückgabe:
        Das Wochenziel in ganzen Stunden.

    Ausnahmen:
        ValueError: Die Eingabe ist leer, keine ganze Zahl aus
            Ziffern (z. B. Text, Dezimalzahl, Vorzeichen) oder
            kleiner als 1 oder größer als 168.
    """
    text = eingabe.strip()
    if text == "":
        raise ValueError("Bitte gib ein Wochenziel in Stunden ein.")
    if re.fullmatch(STUNDEN_MUSTER, text) is None:
        raise ValueError(
            "Das Wochenziel muss eine ganze Zahl in Stunden sein, "
            "z. B. 20."
        )
    stunden = int(text)
    if not MIN_ZIEL_STUNDEN <= stunden <= MAX_ZIEL_STUNDEN:
        raise ValueError(
            f"Das Wochenziel muss zwischen {MIN_ZIEL_STUNDEN} und "
            f"{MAX_ZIEL_STUNDEN} Stunden liegen."
        )
    return stunden


def _montag_pruefen(montag: date) -> None:
    """Prüft, dass das Datum ein Montag ist (E10, MON-U1).

    Eine Woche wird durch ihren Montag bezeichnet. Ein anderer Tag
    ist ein Programmierfehler der aufrufenden Ansicht.

    Ausnahmen:
        ValueError: Das Datum ist kein Montag.
    """
    # Wiederverwendung aus kalenderwoche statt einer eigenen Regel:
    # Nur ein Montag ist sein eigener Wochenbeginn.
    if wochenbeginn_bestimmen(montag) != montag:
        raise ValueError(
            "Eine Woche wird durch ihren Montag angegeben; "
            f"der {montag:%d.%m.%Y} ist kein Montag."
        )


class WochenzielService:
    """Legt Wochenziele fest, ändert und löscht sie (REQ-04)."""

    def __init__(self, wochenziel_repository: WochenzielRepository) -> None:
        self._wochenziel_repository = wochenziel_repository

    def festlegen(self, montag: date, stunden_eingabe: str) -> None:
        """Legt das Ziel einer Woche fest oder ändert es.

        Gilt für vergangene, aktuelle und künftige Wochen gleich
        (E11, E16). Andere Wochen bleiben unverändert (E9). Bei
        ungültiger Eingabe bleibt ein vorhandenes Ziel erhalten
        (AC-04.2), weil vor dem Speichern geprüft wird.

        Parameter:
            montag: Montag der angezeigten Woche.
            stunden_eingabe: Wochenziel in Stunden als Text.

        Ausnahmen:
            ValueError: Die Eingabe ist ungültig (E15, E19) oder
                montag ist kein Montag.
        """
        _montag_pruefen(montag)
        stunden = stunden_pruefen(stunden_eingabe)
        self._wochenziel_repository.speichern(
            montag, stunden * MINUTEN_JE_STUNDE
        )

    def loeschen(self, montag: date) -> None:
        """Löscht das Ziel einer Woche.

        Die Sicherheitsabfrage stellt die Oberfläche vorher
        (E17, #26); bei Abbruch ruft sie diese Methode nicht auf.
        Hat die Woche kein Ziel, ändert sich nichts.

        Parameter:
            montag: Montag der angezeigten Woche.

        Ausnahmen:
            ValueError: montag ist kein Montag.
        """
        _montag_pruefen(montag)
        self._wochenziel_repository.loeschen(montag)
