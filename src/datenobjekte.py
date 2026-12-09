"""Gemeinsame Datenobjekte für alle Schichten.

Neutrales Modul außerhalb der drei Schichten (ADR-004, Regel 5): Es
importiert nur die Standardbibliothek, damit die Datenspeicherung
Datenobjekte zurückgeben kann, ohne die Anwendungslogik zu kennen.
"""
from dataclasses import dataclass
from datetime import date
from typing import Optional, Tuple


@dataclass(frozen=True)
class Modul:
    """Ein gespeichertes Modul (REQ-01).

    Attribute:
        modul_id: Schlüssel des Moduls.
        name: Modulname ohne Leerraum am Anfang und Ende (E14).
    """

    modul_id: int
    name: str


@dataclass(frozen=True)
class Aktivitaet:
    """Ein gespeicherter Eintrag (REQ-02, REQ-05.3, REQ-07).

    Attribute:
        aktivitaet_id: Schlüssel des Eintrags.
        datum: Tag der Aktivität.
        dauer_minuten: Dauer in ganzen Minuten (E12).
        kategorie: Eine der vier Kategorien (E3).
        modul_id: Modul bei „Lernen“, sonst None (E4).
        modulname: Aktueller Name dieses Moduls, sonst None
            (AC-01.4).
    """

    aktivitaet_id: int
    datum: date
    dauer_minuten: int
    kategorie: str
    modul_id: Optional[int]
    modulname: Optional[str]


@dataclass(frozen=True)
class Wochenuebersicht:
    """Summen, Einträge und Zielvergleich einer Kalenderwoche.

    Zu REQ-05.2, REQ-05.3 und REQ-04.3. Ohne Wochenziel sind
    ziel_minuten, fehlende_minuten und ziel_erreicht None (AC-04.6).

    Attribute:
        montag: Erster Tag der Woche (E10).
        sonntag: Letzter Tag der Woche.
        kw_jahr: Jahr der Kalenderwoche nach ISO 8601.
        kw_nummer: Nummer der Kalenderwoche nach ISO 8601.
        lernzeit_je_modul: Paare (Modulname, Minuten), nur Module
            mit Lernzeit in dieser Woche (E22).
        zeit_je_kategorie: Paare (Kategorie, Minuten) für alle vier
            Kategorien, auch mit 0 Minuten (AC-05.2, AC-05.4).
        lernzeit_minuten: Minuten der Kategorie „Lernen“.
        eintraege: Einträge der Woche, sortiert nach E21.
        ziel_minuten: Wochenziel in Minuten oder None ohne Ziel (E9).
        fehlende_minuten: Noch fehlende Minuten bis zum Ziel,
            mindestens 0 (AC-04.3, AC-04.4), oder None ohne Ziel.
        ziel_erreicht: True, wenn die Lernzeit mindestens so groß
            ist wie das Ziel (E20), oder None ohne Ziel.
    """

    montag: date
    sonntag: date
    kw_jahr: int
    kw_nummer: int
    lernzeit_je_modul: Tuple[Tuple[str, int], ...]
    zeit_je_kategorie: Tuple[Tuple[str, int], ...]
    lernzeit_minuten: int
    eintraege: Tuple[Aktivitaet, ...]
    ziel_minuten: Optional[int]
    fehlende_minuten: Optional[int]
    ziel_erreicht: Optional[bool]
