"""Prüfung von Aktivitäten (Schicht Anwendungslogik).

Enthält die reinen Prüffunktionen dauer_pruefen und datum_pruefen
für das Eintragen einer Aktivität (REQ-02). Sie brauchen keine
Datenbank und sind ohne Fenster testbar (ADR-004).
"""
import re
from datetime import date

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
