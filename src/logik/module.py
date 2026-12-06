"""Modulverwaltung (Schicht Anwendungslogik).

Enthält die reine Prüffunktion modulname_pruefen und die Klasse
ModulService, die Module anlegt, umbenennt und lädt (REQ-01). Das
Speichern übernimmt das ModulRepository der Datenspeicherung
(ADR-004).
"""
from typing import List

from ..datenobjekte import Modul
from ..speicherung.modul_repository import ModulRepository

# Höchstlänge eines Modulnamens nach dem Bereinigen (E14)
MAX_MODULNAME_LAENGE = 50


def modulname_pruefen(name: str) -> str:
    """Prüft einen Modulnamen und gibt ihn bereinigt zurück.

    Entfernt Leerraum am Anfang und Ende des Namens (E19) und prüft
    danach die Länge von 1 bis 50 Zeichen (E14). Randleerzeichen
    zählen also nicht mit.

    Parameter:
        name: Eingegebener Modulname.

    Rückgabe:
        Der Name ohne Leerraum am Anfang und Ende.

    Ausnahmen:
        ValueError: Der Name ist leer, besteht nur aus Leerraum
            oder hat mehr als 50 Zeichen.
    """
    bereinigter_name = name.strip()
    if bereinigter_name == "":
        raise ValueError("Bitte gib einen Modulnamen ein.")
    if len(bereinigter_name) > MAX_MODULNAME_LAENGE:
        raise ValueError(
            "Der Modulname darf höchstens "
            f"{MAX_MODULNAME_LAENGE} Zeichen haben."
        )
    return bereinigter_name


class ModulService:
    """Prüft und verwaltet Module (REQ-01)."""

    def __init__(self, modul_repository: ModulRepository) -> None:
        self._modul_repository = modul_repository

    def anlegen(self, name: str) -> None:
        """Prüft einen Modulnamen und speichert das Modul.

        Parameter:
            name: Eingegebener Modulname.

        Ausnahmen:
            ValueError: Der Name ist leer, besteht nur aus Leerraum
                oder hat mehr als 50 Zeichen, oder es gibt schon ein
                Modul mit diesem Namen, unabhängig von Groß- und
                Kleinschreibung (E14). Dann wird nichts gespeichert.
        """
        self._modul_repository.speichern(modulname_pruefen(name))

    def umbenennen(self, modul_id: int, neuer_name: str) -> None:
        """Prüft einen neuen Modulnamen und benennt das Modul um.

        Parameter:
            modul_id: ID des Moduls, das umbenannt wird.
            neuer_name: Eingegebener neuer Modulname.

        Ausnahmen:
            ValueError: Der neue Name ist leer, besteht nur aus
                Leerraum oder hat mehr als 50 Zeichen, ein anderes
                Modul hat schon diesen Namen (E14) oder es gibt kein
                Modul mit dieser ID. Dann bleibt der Name unverändert.
        """
        self._modul_repository.umbenennen(
            modul_id, modulname_pruefen(neuer_name)
        )

    def alle_laden(self) -> List[Modul]:
        """Liefert alle Module in der Reihenfolge des Anlegens (E22).

        Rückgabe:
            Liste der Module, sortiert nach modul_id.
        """
        # Nur Weitergabe; trotzdem nötig, weil die Oberfläche nach
        # ADR-004 (Regel 1) kein Repository aufrufen darf.
        return self._modul_repository.alle_laden()
