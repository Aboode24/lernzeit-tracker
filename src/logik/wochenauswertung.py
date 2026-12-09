"""Wochenübersicht berechnen (Schicht Anwendungslogik).

Enthält die Klasse WochenuebersichtService, die für eine
Kalenderwoche die Lernzeit je Modul, die Zeit je Kategorie und die
Einträge zusammenstellt (REQ-05.2, REQ-05.3) und die Lernzeit mit
dem Wochenziel vergleicht (REQ-04.3), sowie die reine Funktion
fehlende_minuten_berechnen. Der Service liest nur und verändert
keine Daten.
"""
from datetime import date, timedelta

from ..datenobjekte import Wochenuebersicht
from ..speicherung.aktivitaet_repository import AktivitaetRepository
from ..speicherung.wochenziel_repository import WochenzielRepository
from .aktivitaeten import KATEGORIE_LERNEN, KATEGORIEN
from .kalenderwoche import kalenderwoche_bestimmen, wochenbeginn_bestimmen

# Eine Woche geht von Montag bis Sonntag, also sechs Tage weiter (E10)
TAGE_BIS_SONNTAG = 6


def fehlende_minuten_berechnen(lernzeit_minuten: int,
                               ziel_minuten: int) -> int:
    """Berechnet die noch fehlenden Minuten bis zum Wochenziel.

    Ist die Lernzeit mindestens so groß wie das Ziel, ist das Ziel
    erreicht und es fehlen 0 Minuten; der Wert ist nie negativ
    (E20, AC-04.4).

    Parameter:
        lernzeit_minuten: Lernzeit der Woche in Minuten.
        ziel_minuten: Wochenziel in Minuten.

    Rückgabe:
        Die fehlenden Minuten, mindestens 0.
    """
    return max(ziel_minuten - lernzeit_minuten, 0)


class WochenuebersichtService:
    """Stellt die Übersicht einer Woche zusammen (REQ-04, REQ-05)."""

    def __init__(self, aktivitaet_repository: AktivitaetRepository,
                 wochenziel_repository: WochenzielRepository) -> None:
        self._aktivitaet_repository = aktivitaet_repository
        self._wochenziel_repository = wochenziel_repository

    def berechnen(self, montag: date) -> Wochenuebersicht:
        """Berechnet Summen, Einträge und Zielvergleich einer Woche.

        Gezählt werden nur Einträge von Montag bis Sonntag dieser
        Woche (E10). Alle vier Kategorien erscheinen, auch mit 0
        Minuten (AC-05.2, AC-05.4); Lernzeit ist die Zeit der
        Kategorie „Lernen“ (AC-04.5). Verglichen wird nur mit dem
        Ziel dieser Woche (E9); ohne Ziel sind die drei Felder des
        Zielvergleichs None (AC-04.6).

        Parameter:
            montag: Montag der angezeigten Woche.

        Rückgabe:
            Die Wochenübersicht.

        Ausnahmen:
            ValueError: montag ist kein Montag (MON-U1).
        """
        # Wie in wochenziele, aber ohne deren private Funktion
        # (entschieden am 07.12.2026): Nur ein Montag ist sein eigener
        # Wochenbeginn.
        if wochenbeginn_bestimmen(montag) != montag:
            raise ValueError(
                "Eine Woche wird durch ihren Montag angegeben; "
                f"der {montag:%d.%m.%Y} ist kein Montag."
            )
        sonntag = montag + timedelta(days=TAGE_BIS_SONNTAG)
        kw_jahr, kw_nummer = kalenderwoche_bestimmen(montag)
        minuten_je_kategorie = self._aktivitaet_repository.zeit_je_kategorie(
            montag, sonntag
        )
        lernzeit_minuten = minuten_je_kategorie.get(KATEGORIE_LERNEN, 0)
        ziel_minuten = self._wochenziel_repository.laden(montag)
        if ziel_minuten is None:
            fehlende_minuten = None
            ziel_erreicht = None
        else:
            fehlende_minuten = fehlende_minuten_berechnen(
                lernzeit_minuten, ziel_minuten
            )
            # Erreicht, sobald nichts mehr fehlt (E20).
            ziel_erreicht = fehlende_minuten == 0
        return Wochenuebersicht(
            montag=montag,
            sonntag=sonntag,
            kw_jahr=kw_jahr,
            kw_nummer=kw_nummer,
            lernzeit_je_modul=tuple(
                self._aktivitaet_repository.lernzeit_je_modul(
                    montag, sonntag
                )
            ),
            # Das Repository liefert nur Kategorien mit Einträgen;
            # fehlende werden in der festen Reihenfolge mit 0 ergänzt.
            zeit_je_kategorie=tuple(
                (kategorie, minuten_je_kategorie.get(kategorie, 0))
                for kategorie in KATEGORIEN
            ),
            lernzeit_minuten=lernzeit_minuten,
            eintraege=tuple(
                self._aktivitaet_repository.im_zeitraum_laden(
                    montag, sonntag
                )
            ),
            ziel_minuten=ziel_minuten,
            fehlende_minuten=fehlende_minuten,
            ziel_erreicht=ziel_erreicht,
        )
