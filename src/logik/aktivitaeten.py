"""Aktivitäten prüfen, eintragen und löschen (Anwendungslogik).

Enthält die Konstante KATEGORIEN, die reinen Prüffunktionen
dauer_pruefen und datum_pruefen sowie die Klasse AktivitaetService,
die eine Aktivität prüft und mit dem AktivitaetRepository speichert
oder löscht (REQ-02, REQ-03, REQ-07). Die Prüffunktionen brauchen
keine Datenbank und sind ohne Fenster testbar (ADR-004).
"""
import re
from datetime import date
from typing import Optional

from ..speicherung.aktivitaet_repository import AktivitaetRepository
from ..speicherung.modul_repository import ModulRepository

# Die einzige Kategorie, zu der ein Modul gehört (E4)
KATEGORIE_LERNEN = "Lernen"

# Die vier festen Kategorien in der Reihenfolge der Anzeige (E3)
KATEGORIEN = (KATEGORIE_LERNEN, "Arbeit", "Freizeit", "Sonstiges")

# Erlaubter Bereich der Dauer in ganzen Minuten (E12)
MIN_DAUER_MINUTEN = 1
MAX_DAUER_MINUTEN = 1440

# E19: nur die Ziffern 0 bis 9. Bewusst nicht int() allein und nicht
# \d oder isdigit(), denn diese nehmen auch "+45", "1_000" oder
# arabisch-indische Ziffern an.
DAUER_MUSTER = r"[0-9]+"

# E18: genau zwei Ziffern für Tag und Monat, vier für das Jahr.
# strptime allein nähme auch "1.2.2026" an.
DATUM_MUSTER = r"([0-9]{2})\.([0-9]{2})\.([0-9]{4})"


def dauer_pruefen(eingabe: str) -> int:
    """Prüft eine eingegebene Dauer und gibt sie in Minuten zurück.

    Entfernt Leerraum am Anfang und Ende (E19). Erlaubt sind nur
    die Ziffern 0 bis 9, führende Nullen zählen nicht ("045" = 45).
    Der Wert muss zwischen 1 und 1440 Minuten liegen (E12).

    Parameter:
        eingabe: Eingegebene Dauer als Text.

    Rückgabe:
        Die Dauer in ganzen Minuten.

    Ausnahmen:
        ValueError: Die Eingabe ist leer, keine ganze Zahl aus
            Ziffern (z. B. Text, Dezimalzahl, Vorzeichen) oder
            kleiner als 1 oder größer als 1440.
    """
    text = eingabe.strip()
    if text == "":
        raise ValueError("Bitte gib eine Dauer in Minuten ein.")
    if re.fullmatch(DAUER_MUSTER, text) is None:
        raise ValueError(
            "Die Dauer muss eine ganze Zahl in Minuten sein, "
            "z. B. 45."
        )
    minuten = int(text)
    if not MIN_DAUER_MINUTEN <= minuten <= MAX_DAUER_MINUTEN:
        raise ValueError(
            f"Die Dauer muss zwischen {MIN_DAUER_MINUTEN} und "
            f"{MAX_DAUER_MINUTEN} Minuten liegen."
        )
    return minuten


def datum_pruefen(eingabe: str, heute: date) -> date:
    """Prüft ein eingegebenes Datum und gibt es als date zurück.

    Entfernt Leerraum am Anfang und Ende (E19). Das Datum muss im
    Format TT.MM.JJJJ stehen und es muss den Tag geben (E18). Tage
    nach heute sind nicht erlaubt (E13).

    Parameter:
        eingabe: Eingegebenes Datum als Text.
        heute: Heutiges Datum; als Parameter, damit Tests ein
            festes Datum übergeben können (S-3).

    Rückgabe:
        Das geprüfte Datum.

    Ausnahmen:
        ValueError: Die Eingabe ist leer, nicht im Format
            TT.MM.JJJJ, der Tag existiert nicht oder liegt nach
            heute.
    """
    text = eingabe.strip()
    if text == "":
        raise ValueError(
            "Bitte gib ein Datum im Format TT.MM.JJJJ ein."
        )
    treffer = re.fullmatch(DATUM_MUSTER, text)
    if treffer is None:
        raise ValueError(
            "Das Datum muss im Format TT.MM.JJJJ stehen, "
            "z. B. 05.11.2026."
        )
    tag, monat, jahr = (int(teil) for teil in treffer.groups())
    try:
        datum = date(jahr, monat, tag)
    except ValueError:
        # Die englische Meldung von date() wird durch eine
        # verständliche deutsche ersetzt.
        raise ValueError(
            "Dieses Datum gibt es nicht. Bitte gib ein gültiges "
            "Datum im Format TT.MM.JJJJ ein."
        ) from None
    # E13: keine Aktivitäten für künftige Tage
    if datum > heute:
        raise ValueError(
            "Das Datum darf nicht in der Zukunft liegen. Erlaubt "
            "sind heute und vergangene Tage."
        )
    return datum


class AktivitaetService:
    """Prüft, speichert und löscht Aktivitäten (REQ-02, -03, -07)."""

    def __init__(
        self,
        aktivitaet_repository: AktivitaetRepository,
        modul_repository: ModulRepository,
    ) -> None:
        self._aktivitaet_repository = aktivitaet_repository
        self._modul_repository = modul_repository

    def eintragen(
        self,
        datum_eingabe: str,
        dauer_eingabe: str,
        kategorie: str,
        modul_id: Optional[int],
        heute: date,
    ) -> date:
        """Prüft und speichert eine Aktivität; gibt ihr Datum zurück.

        Geprüft wird nacheinander Datum, Dauer, Kategorie und Modul.
        Die erste fehlgeschlagene Prüfung bricht ab; dann wird nichts
        gespeichert (Ablauf UC-01).

        Parameter:
            datum_eingabe: Datum als Text im Format TT.MM.JJJJ.
            dauer_eingabe: Dauer in Minuten als Text.
            kategorie: Eine der vier Kategorien aus KATEGORIEN.
            modul_id: Modul bei „Lernen“, sonst None.
            heute: Heutiges Datum (S-3).

        Rückgabe:
            Das geprüfte Datum, damit die Oberfläche die Woche des
            Eintrags anzeigen kann (L-2, E23).

        Ausnahmen:
            ValueError: Datum, Dauer oder Kategorie ungültig, Modul
                fehlt oder ist nicht erlaubt, es gibt noch kein Modul
                oder das Modul existiert nicht (E3, E4, E12, E13,
                E18, E19; T-4).
        """
        datum = datum_pruefen(datum_eingabe, heute)
        dauer_minuten = dauer_pruefen(dauer_eingabe)
        # E3: Die Oberfläche bietet nur diese vier Werte an. Die Logik
        # prüft trotzdem, damit die Regel ohne Fenster testbar ist.
        if kategorie not in KATEGORIEN:
            raise ValueError(
                "Bitte wähle eine Kategorie: Lernen, Arbeit, Freizeit "
                "oder Sonstiges."
            )
        self._modul_pruefen(kategorie, modul_id)
        self._aktivitaet_repository.speichern(
            datum, dauer_minuten, kategorie, modul_id
        )
        return datum

    def loeschen(self, aktivitaet_id: int) -> None:
        """Löscht eine Aktivität (REQ-07).

        Einträge werden nicht bearbeitet; zum Korrigieren wird
        gelöscht und neu eingetragen (E6). Die Sicherheitsabfrage
        stellt die Oberfläche vorher (dialoge.loeschen_bestaetigen);
        bei Abbruch ruft sie diese Methode nicht auf (AC-07.2).

        Parameter:
            aktivitaet_id: ID des ausgewählten Eintrags.

        Ausnahmen:
            ValueError: Es gibt keinen Eintrag mit dieser ID.
        """
        self._aktivitaet_repository.loeschen(aktivitaet_id)

    def _modul_pruefen(
        self, kategorie: str, modul_id: Optional[int]
    ) -> None:
        """Prüft, ob Kategorie und Modul zusammenpassen (E4).

        Ob ein angegebenes Modul existiert, prüft erst das
        AktivitaetRepository beim Speichern (T-4).

        Ausnahmen:
            ValueError: Lernen ohne Modul oder eine andere Kategorie
                mit Modul.
        """
        if kategorie != KATEGORIE_LERNEN:
            if modul_id is not None:
                raise ValueError(
                    "Nur Lernaktivitäten können einem Modul zugeordnet "
                    "werden."
                )
            return
        if modul_id is None:
            # L-1: Die Meldung unterscheidet, ob die Lernende nur
            # kein Modul gewählt hat (AC-03.2) oder ob es noch gar
            # keins gibt (AC-03.3).
            if self._modul_repository.alle_laden():
                raise ValueError(
                    "Bitte wähle ein Modul für die Lernaktivität."
                )
            raise ValueError(
                "Bitte lege zuerst ein Modul an. Eine Lernaktivität "
                "braucht ein Modul."
            )
