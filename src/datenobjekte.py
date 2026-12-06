"""Gemeinsame Datenobjekte für alle Schichten.

Neutrales Modul außerhalb der drei Schichten (ADR-004, Regel 5): Es
importiert nur die Standardbibliothek, damit die Datenspeicherung
Datenobjekte zurückgeben kann, ohne die Anwendungslogik zu kennen.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Modul:
    """Ein gespeichertes Modul (REQ-01).

    Attribute:
        modul_id: Schlüssel des Moduls.
        name: Modulname ohne Leerraum am Anfang und Ende (E14).
    """

    modul_id: int
    name: str
