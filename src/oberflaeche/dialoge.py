"""Meldungsfenster der Oberfläche (Schicht Benutzeroberfläche).

«utility»-Modul nach ADR-004. Die Ansichten zeigen hier die Meldung
an, mit der die Anwendungslogik eine Eingabe als ValueError ablehnt
(Coding-Standard, Abschnitt 8), und stellen die Sicherheitsabfrage
vor dem Löschen (E17, REQ-07).
"""
from tkinter import messagebox

# Titel des Hauptfensters und aller Meldungsfenster
FENSTERTITEL = "Lernzeit-Tracker"


def meldung_zeigen(text: str) -> None:
    """Zeigt eine Fehler- oder Hinweismeldung in einem Fenster an.

    Das Fenster bleibt offen, bis die Lernende es mit „OK“ schließt;
    so wird die Meldung nicht übersehen.

    Parameter:
        text: Verständliche deutsche Meldung, z. B. der Text eines
            ValueError aus der Anwendungslogik.
    """
    messagebox.showerror(title=FENSTERTITEL, message=text)


def loeschen_bestaetigen(frage: str) -> bool:
    """Fragt vor dem Löschen mit einem Ja/Nein-Fenster nach (E17).

    „Nein“ ist vorgewählt, damit die Eingabetaste nicht
    versehentlich löscht.

    Parameter:
        frage: Frage, die nennt, was gelöscht werden soll.

    Rückgabe:
        True nur, wenn die Lernende „Ja“ wählt.
    """
    return messagebox.askyesno(
        title=FENSTERTITEL, message=frage, icon="warning", default="no"
    )
