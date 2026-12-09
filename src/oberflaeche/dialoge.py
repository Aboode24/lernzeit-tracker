"""Meldungsfenster der Oberfläche (Schicht Benutzeroberfläche).

«utility»-Modul nach ADR-004. Die Ansichten zeigen hier die Meldung
an, mit der die Anwendungslogik eine Eingabe als ValueError ablehnt
(Coding-Standard, Abschnitt 8).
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
